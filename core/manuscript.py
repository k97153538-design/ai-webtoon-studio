"""1000x10000 웹툰 원고 조판, 레이어 분리, 원고 테두리, PSD(.psd) 내보내기 및 레퍼런스 생성."""
from __future__ import annotations

import io
import json
import textwrap
from pathlib import Path

import numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageFont
from pytoshop import PsdFile, enums
from pytoshop.layers import ChannelImageData, LayerRecord

import config

FONT_CANDIDATES_BOLD = [
    r"C:\Windows\Fonts\malgunbd.ttf",
    r"C:\Windows\Fonts\NanumGothicBold.ttf",
    "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf",
]
FONT_CANDIDATES_REG = [
    r"C:\Windows\Fonts\malgun.ttf",
    r"C:\Windows\Fonts\NanumGothic.ttf",
    "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
]


def _load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for p in (FONT_CANDIDATES_BOLD if bold else FONT_CANDIDATES_REG):
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                pass
    return ImageFont.load_default()


def _wrap_korean(text: str, max_chars: int = 16) -> list[str]:
    lines: list[str] = []
    for para in (text or "").splitlines():
        lines.extend(textwrap.wrap(para, width=max_chars) or [""])
    return lines[:5]


def _rgba_layer_record(name: str, rgba: Image.Image, top: int = 0, left: int = 0, opacity: int = 255, visible: bool = True) -> LayerRecord:
    arr = np.asarray(rgba.convert("RGBA"), dtype=np.uint8)
    h, w = arr.shape[:2]
    channels = {
        0: ChannelImageData(image=arr[:, :, 0], compression=enums.Compression.raw),
        1: ChannelImageData(image=arr[:, :, 1], compression=enums.Compression.raw),
        2: ChannelImageData(image=arr[:, :, 2], compression=enums.Compression.raw),
        -1: ChannelImageData(image=arr[:, :, 3], compression=enums.Compression.raw),
    }
    return LayerRecord(
        top=int(top),
        left=int(left),
        bottom=int(top + h),
        right=int(left + w),
        name=name[:31],
        channels=channels,
        opacity=max(0, min(255, int(opacity))),
        visible=bool(visible),
    )


def render_cut_layers(
    img_bytes: bytes,
    cut: dict,
    panel_width: int | None = None,
    show_bubble: bool = True,
    show_sfx: bool = True,
) -> tuple[dict[str, Image.Image], dict]:
    """단일 컷을 [artwork, border, bubble, sfx] 4개의 RGBA 레이어로 분리해 생성한다."""
    pw = int(panel_width or cut.get("width") or 920)
    im = Image.open(io.BytesIO(img_bytes)).convert("RGBA")
    ratio = pw / max(1, im.width)
    ph = max(1, int(im.height * ratio))
    artwork = im.resize((pw, ph), Image.Resampling.LANCZOS)

    # 1) 원고 테두리(Frame Border) 레이어
    bw_px = int(cut.get("border_width", 6))
    b_col = cut.get("border_color", "#1E1B2E")
    border_layer = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    if bw_px > 0:
        bdraw = ImageDraw.Draw(border_layer)
        rgba_col = ImageColor.getrgb(b_col) + (255,)
        bdraw.rectangle([0, 0, pw - 1, ph - 1], outline=rgba_col, width=bw_px)

    # 2) 대사 칸(말풍선) 레이어
    bubble_layer = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    dialogue = (cut.get("dialogue") or "").strip()
    b_pos = cut.get("bubble_pos", "top")
    bubble_box = None
    if show_bubble and dialogue:
        bdraw = ImageDraw.Draw(bubble_layer)
        font = _load_font(26, bold=False)
        lines = _wrap_korean(dialogue, 16)
        line_h = 34
        pad_x, pad_y = 26, 18
        max_tw = max(bdraw.textlength(ln, font=font) for ln in lines)
        bw = min(pw - 48, int(max_tw + pad_x * 2))
        bh = int(len(lines) * line_h + pad_y * 2)
        bx = 28 if b_pos != "bottom" else max(20, pw - bw - 28)
        by = 24 if b_pos == "top" else (ph // 2 - bh // 2 if b_pos == "middle" else max(24, ph - bh - 24))
        bdraw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=24, fill=(255, 255, 255, 245), outline=(30, 27, 46, 255), width=4)
        for idx, ln in enumerate(lines):
            bdraw.text((bx + pad_x, by + pad_y + idx * line_h), ln, font=font, fill=(24, 24, 38, 255))
        bubble_box = [bx, by, bw, bh]

    # 3) 효과음(SFX) 레이어
    sfx_layer = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    sfx = (cut.get("sfx") or "").strip()
    s_pos = cut.get("sfx_pos", "bottom_right")
    sfx_anchor = None
    if show_sfx and sfx:
        sdraw = ImageDraw.Draw(sfx_layer)
        sfont = _load_font(44, bold=True)
        sw = int(sdraw.textlength(sfx, font=sfont))
        sx = max(24, pw - sw - 36) if "right" in s_pos else 36
        sy = max(24, ph - 76) if "bottom" in s_pos else 28
        sdraw.text((sx, sy), sfx, font=sfont, fill=(255, 92, 138, 255), stroke_width=5, stroke_fill=(255, 255, 255, 255))
        sfx_anchor = [sx, sy]

    meta = {
        "cut": cut.get("cut"),
        "panel_size": [pw, ph],
        "dialogue": dialogue,
        "bubble_pos": b_pos,
        "bubble_box": bubble_box,
        "sfx": sfx,
        "sfx_pos": s_pos,
        "sfx_anchor": sfx_anchor,
        "border_width": bw_px,
        "border_color": b_col,
    }
    return {"artwork": artwork, "border": border_layer, "bubble": bubble_layer, "sfx": sfx_layer}, meta


def render_cut_panel(
    img_bytes: bytes,
    cut: dict,
    panel_width: int = 920,
    show_bubble: bool = True,
    show_sfx: bool = True,
) -> tuple[Image.Image, dict]:
    """단일 컷의 분리된 레이어를 하나로 합성해 반환한다."""
    layers, meta = render_cut_layers(img_bytes, cut, panel_width=panel_width, show_bubble=show_bubble, show_sfx=show_sfx)
    comp = Image.new("RGBA", layers["artwork"].size, (255, 255, 255, 255))
    for key in ("artwork", "border", "bubble", "sfx"):
        comp = Image.alpha_composite(comp, layers[key])
    return comp.convert("RGB"), meta


def export_cut_psd(
    img_bytes: bytes,
    cut: dict,
    panel_width: int | None = None,
    show_bubble: bool = True,
    show_sfx: bool = True,
) -> bytes:
    """단일 컷을 Background / Artwork / Border / Bubble / SFX 레이어가 분리된 PSD 파일로 내보낸다."""
    layers, meta = render_cut_layers(img_bytes, cut, panel_width=panel_width, show_bubble=show_bubble, show_sfx=show_sfx)
    pw, ph = meta["panel_size"]
    cid = cut.get("cut", 1)
    psd = PsdFile(num_channels=4, height=ph, width=pw, color_mode=enums.ColorMode.rgb)
    bg = Image.new("RGBA", (pw, ph), (255, 255, 255, 255))
    recs = psd.layer_and_mask_info.layer_info.layer_records
    recs.append(_rgba_layer_record("Background", bg))
    recs.append(_rgba_layer_record(f"Cut_{cid}_Artwork", layers["artwork"], opacity=cut.get("opacity", 255)))
    recs.append(_rgba_layer_record(f"Cut_{cid}_FrameBorder", layers["border"]))
    recs.append(_rgba_layer_record(f"Cut_{cid}_Bubble", layers["bubble"], visible=show_bubble))
    recs.append(_rgba_layer_record(f"Cut_{cid}_SFX", layers["sfx"], visible=show_sfx))
    buf = io.BytesIO()
    psd.write(buf)
    return buf.getvalue()


def compose_manuscript(
    cuts: list[dict],
    images: dict[int, bytes],
    *,
    width: int = config.MANUSCRIPT_WIDTH,
    height: int = config.MANUSCRIPT_HEIGHT,
    gap: int = 140,
    bg_color: str = "#FFFFFF",
    show_bubble: bool = True,
    show_sfx: bool = True,
    fixed_canvas: bool = True,
    sketch_overlay: bytes | None = None,
) -> tuple[bytes, dict]:
    """여러 컷을 자유 배치(x, y, 폭, 투명도, 테두리) 설정에 따라 1000x10000 원고에 합성한다."""
    ordered = sorted(cuts, key=lambda c: int(c.get("z_index", c.get("cut", 0))))
    rendered: list[tuple[dict, Image.Image, dict]] = []
    auto_y = 80
    for c in ordered:
        if not c.get("visible", True):
            continue
        cid = c.get("cut")
        raw = images.get(cid)
        if not raw:
            continue
        pw = int(c.get("width") or (width - 80))
        im, meta = render_cut_panel(raw, c, panel_width=pw, show_bubble=show_bubble, show_sfx=show_sfx)
        cx = int(c["x"]) if c.get("x") is not None else max(0, (width - im.width) // 2)
        cy = int(c["y"]) if c.get("y") is not None else auto_y
        auto_y = max(auto_y, cy + im.height + gap)
        meta["canvas_x"] = cx
        meta["canvas_y"] = cy
        rendered.append((c, im, meta))

    canvas_h = height if fixed_canvas else max(1000, auto_y)
    canvas = Image.new("RGBA", (width, canvas_h), ImageColor.getrgb(bg_color) + (255,))
    placements: list[dict] = []
    for c, im, meta in rendered:
        cx, cy = meta["canvas_x"], meta["canvas_y"]
        if cy >= canvas_h - 20:
            meta["clipped"] = True
            continue
        alpha = int(c.get("opacity", 255))
        layer = im.convert("RGBA")
        if alpha < 255:
            a_band = layer.getchannel("A").point(lambda v: int(v * alpha / 255))
            layer.putalpha(a_band)
        canvas.alpha_composite(layer, (max(0, cx), max(0, cy)))
        placements.append(meta)

    if sketch_overlay:
        sk = Image.open(io.BytesIO(sketch_overlay)).convert("RGBA")
        if sk.size != (width, canvas_h):
            sk = sk.resize((width, min(canvas_h, int(sk.height * width / max(1, sk.width)))), Image.Resampling.LANCZOS)
        canvas.alpha_composite(sk, (0, 0))

    buf = io.BytesIO()
    canvas.convert("RGB").save(buf, format="PNG", optimize=True)
    layout_meta = {
        "canvas_width": width,
        "canvas_height": canvas_h,
        "used_height": min(auto_y, canvas_h),
        "panel_width": width - 80,
        "gap": gap,
        "cuts": placements,
    }
    return buf.getvalue(), layout_meta


def build_reference_files(cuts: list[dict], layout_meta: dict, title: str = "웹툰 원고 레퍼런스") -> tuple[str, str]:
    """컷별 대사 칸·효과음 좌표 및 식자 가이드 레퍼런스(JSON, Markdown)를 생성한다."""
    placed_map = {p.get("cut"): p for p in layout_meta.get("cuts", [])}
    records = []
    md_lines = [
        f"# {title}",
        "",
        f"- **원고 규격**: `{layout_meta.get('canvas_width', 1000)}px × {layout_meta.get('canvas_height', 10000)}px`",
        f"- **컷 폭 / 간격**: `{layout_meta.get('panel_width', 920)}px` / `{layout_meta.get('gap', 140)}px`",
        "",
        "## 컷별 대사 · 효과음 · 테두리 배치표",
        "",
        "| 컷 | 좌표(X,Y) | 테두리 | 대사 (말풍선 위치) | 효과음 (위치) |",
        "|---:|---|---|---|---|",
    ]
    for c in cuts:
        cid = c.get("cut")
        p = placed_map.get(cid, {})
        records.append({
            "cut": cid,
            "canvas_xy": [p.get("canvas_x", 40), p.get("canvas_y", 0)],
            "panel_size": p.get("panel_size", [920, 920]),
            "border_width": p.get("border_width", c.get("border_width", 6)),
            "border_color": p.get("border_color", c.get("border_color", "#1E1B2E")),
            "composition": c.get("composition", ""),
            "dialogue": c.get("dialogue", ""),
            "bubble_pos": c.get("bubble_pos", "top"),
            "bubble_box": p.get("bubble_box"),
            "sfx": c.get("sfx", ""),
            "sfx_pos": c.get("sfx_pos", "bottom_right"),
            "sfx_anchor": p.get("sfx_anchor"),
            "image_prompt": c.get("image_prompt", ""),
        })
        md_lines.append(
            f"| {cid} | ({p.get('canvas_x', 40)}, {p.get('canvas_y', '-')}) | "
            f"{c.get('border_width', 6)}px {c.get('border_color', '#1E1B2E')} | "
            f"{c.get('dialogue', '')} (`{c.get('bubble_pos', 'top')}`) | "
            f"{c.get('sfx', '')} (`{c.get('sfx_pos', 'bottom_right')}`) |"
        )
    ref_json = json.dumps(
        {
            "title": title,
            "canvas": {
                "width_px": layout_meta.get("canvas_width", 1000),
                "height_px": layout_meta.get("canvas_height", 10000),
                "gap_px": layout_meta.get("gap", 140),
            },
            "cuts": records,
        },
        ensure_ascii=False,
        indent=2,
    )
    return ref_json, "\n".join(md_lines)
