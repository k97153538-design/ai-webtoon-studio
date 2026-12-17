"""사용자 API 키 단일 관문 (BYOK).

- 개발자 키를 읽는 코드 경로는 존재하지 않는다 (환경변수/secrets 사용 금지).
- 모든 생성 함수는 @require_user_key 를 거치며, 요청마다 사용자 키로 클라이언트를 만든다.
- google-genai 는 api_key 가 비어 있으면 환경변수를 자동으로 읽으므로,
  빈 키는 반드시 여기서 차단한다.
"""
from __future__ import annotations

import functools
from typing import Callable, TypeVar

from google import genai

F = TypeVar("F", bound=Callable)


class MissingUserKeyError(RuntimeError):
    """사용자가 직접 입력한 API 키가 없을 때 발생."""


class InvalidUserKeyError(RuntimeError):
    """키 검증 실패 (키 값은 메시지에 포함하지 않는다)."""


class AppError(RuntimeError):
    """앱이 의도적으로 던지는 오류(키가 포함되지 않음). 데코레이터가 그대로 통과시킨다."""


def mask_secret(text: object, key: str | None) -> str:
    """문자열에서 키 값을 제거한다."""
    s = str(text)
    if key:
        s = s.replace(key, "***")
    return s


def _check_key(key: object) -> str:
    if not isinstance(key, str) or len(key.strip()) < 20:
        raise MissingUserKeyError("API 키를 먼저 입력해야 사용할 수 있습니다.")
    return key.strip()


def get_client(api_key: str) -> "genai.Client":
    """요청마다 사용자 키로 새 클라이언트를 만든다 (전역/싱글턴 금지)."""
    return genai.Client(api_key=_check_key(api_key))


def require_user_key(func: F) -> F:
    """첫 번째 인자(또는 api_key 키워드)가 유효한 사용자 키가 아니면 실행 거부."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = kwargs.get("api_key", args[0] if args else None)
        _check_key(key)
        try:
            return func(*args, **kwargs)
        except (MissingUserKeyError, InvalidUserKeyError, AppError):
            raise
        except Exception as e:  # 예외 메시지에서 키 마스킹
            raise RuntimeError(mask_secret(e, key if isinstance(key, str) else None)) from None

    return wrapper  # type: ignore[return-value]


def validate_key(api_key: str) -> bool:
    """과금 없는 모델 목록 조회로 키를 검증한다."""
    key = _check_key(api_key)
    try:
        with genai.Client(api_key=key) as client:
            next(iter(client.models.list()), None)
        return True
    except Exception as e:
        raise InvalidUserKeyError(
            "API 키 검증에 실패했습니다: " + mask_secret(type(e).__name__ + " " + str(e)[:150], key)
        ) from None


@require_user_key
def list_available_models(api_key: str) -> list[str]:
    """사용자 키로 generateContent 호출이 가능한 모델명 목록을 반환한다."""
    with get_client(api_key) as client:
        names: list[str] = []
        for m in client.models.list():
            actions = getattr(m, "supported_actions", None) or []
            if actions and "generateContent" not in actions:
                continue
            name = getattr(m, "name", "") or ""
            if name.startswith("models/"):
                name = name[len("models/") :]
            if name:
                names.append(name)
        return names
