"""웹소설 본문 → 웹툰 컷 스크립트(JSON)."""
from __future__ import annotations

import json

from google.genai import types

import config
from core.key_guard import get_client, require_user_key


@require_user_key
def make_cut_script(api_key: str, bible: str, episode_text: str, n_cuts: int, model: str | None = None) -> list[dict]:
    n = max(1, min(int(n_cuts), config.MAX_CUTS_PER_EPISODE))
    prompt = (
        f"<bible>{bible[:config.MAX_INPUT_CHARS]}</bible>\n<episode>{episode_text[:config.MAX_INPUT_CHARS]}</episode>\n"
        f"이 회차를 정확히 {n}컷 웹툰으로 분해하라. JSON 배열로만 응답: "
        '[{"cut":1,"composition":"구도","dialogue":"대사","sfx":"효과음","image_prompt":"영문 이미지 프롬프트"}]'
    )
    with get_client(api_key) as client:
        resp = client.models.generate_content(
            model=model or config.TEXT_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json"),
        )
    cuts = json.loads(resp.text or "[]")
    return cuts[:n]
