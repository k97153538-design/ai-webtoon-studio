"""웹툰 컷 이미지 생성. 사용자 확인(confirmed) 없이는 호출 불가."""
from __future__ import annotations

from google.genai import types

import config
from core.key_guard import AppError, get_client, require_user_key


class CostNotConfirmedError(AppError):
    pass


@require_user_key
def generate_cut_image(
    api_key: str,
    image_prompt: str,
    character_sheet: str,
    style: str,
    *,
    confirmed: bool = False,
    model: str | None = None,
) -> bytes:
    if not confirmed:
        raise CostNotConfirmedError("본인 API 키로 과금될 수 있음을 확인해야 이미지를 생성할 수 있습니다.")
    prompt = (
        f"Webtoon panel, style: {style}. Keep characters consistent with this sheet:\n"
        f"{character_sheet[:1500]}\nScene: {image_prompt}"
    )
    with get_client(api_key) as client:
        resp = client.models.generate_content(
            model=model or config.IMAGE_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(response_modalities=["IMAGE", "TEXT"]),
        )
    for cand in resp.candidates or []:
        for part in cand.content.parts or []:
            if getattr(part, "inline_data", None) and part.inline_data.data:
                return part.inline_data.data
    raise RuntimeError("이미지가 반환되지 않았습니다(안전 정책 등). 프롬프트를 수정해 보세요.")
