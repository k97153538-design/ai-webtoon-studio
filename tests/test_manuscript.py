import io
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core import manuscript  # noqa: E402


def _dummy_png(w: int = 512, h: int = 512, color: tuple[int, int, int] = (200, 220, 255)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (w, h), color).save(buf, format="PNG")
    return buf.getvalue()


def test_compose_1000x10000_manuscript_and_reference():
    cuts = [
        {"cut": 1, "composition": "전신", "dialogue": "안녕!", "bubble_pos": "top", "sfx": "두근", "sfx_pos": "bottom_right"},
        {"cut": 2, "composition": "클로즈업", "dialogue": "누구세요?", "bubble_pos": "bottom", "sfx": "번쩍", "sfx_pos": "top_left"},
    ]
    imgs = {1: _dummy_png(), 2: _dummy_png(color=(255, 210, 220))}

    png_bytes, meta = manuscript.compose_manuscript(cuts, imgs)
    im = Image.open(io.BytesIO(png_bytes))
    assert im.size == (1000, 10000)
    assert len(meta["cuts"]) == 2
    assert meta["cuts"][0]["bubble_box"] is not None
    assert meta["cuts"][0]["sfx_anchor"] is not None

    ref_json, ref_md = manuscript.build_reference_files(cuts, meta)
    parsed = json.loads(ref_json)
    assert parsed["canvas"]["width_px"] == 1000
    assert parsed["canvas"]["height_px"] == 10000
    assert len(parsed["cuts"]) == 2
    assert "두근" in ref_md


def test_export_cut_psd_has_separated_layers():
    import pytoshop

    cut = {
        "cut": 1,
        "dialogue": "레이어 테스트",
        "bubble_pos": "top",
        "sfx": "쾅!",
        "sfx_pos": "bottom_right",
        "border_width": 8,
        "border_color": "#e60012",
    }
    psd_bytes = manuscript.export_cut_psd(_dummy_png(), cut, panel_width=500)
    assert psd_bytes[:4] == b"8BPS"
    parsed = pytoshop.read(io.BytesIO(psd_bytes))
    names = [r.name for r in parsed.layer_and_mask_info.layer_info.layer_records]
    assert names == ["Background", "Cut_1_Artwork", "Cut_1_FrameBorder", "Cut_1_Bubble", "Cut_1_SFX"]
