from __future__ import annotations

import base64
from functools import lru_cache
from pathlib import Path

import streamlit as st

_BG_DIR = Path(__file__).resolve().parents[1] / "assets" / "bg"


@lru_cache(maxsize=8)
def _bg_uri(name: str) -> str:
    p = _BG_DIR / name
    if not p.exists():
        return ""
    return "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode("ascii")


OUTLINE = "-1.5px -1.5px 0 #151824, 1.5px -1.5px 0 #151824, -1.5px 1.5px 0 #151824, 1.5px 1.5px 0 #151824, 0 2px 5px rgba(0,0,0,0.85)"

BASE_CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Do+Hyeon&family=Jua&family=Silkscreen:wght@400;700&display=swap');
@font-face {{
  font-family: 'DungGeunMo';
  src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_six@1.2/DungGeunMo.woff') format('woff');
  font-weight: normal; font-style: normal;
}}

html, body, [class*="css"], .stApp {{
  font-family: 'Jua', 'Do Hyeon', 'DungGeunMo', sans-serif;
  color:#FFFFFF;
}}
.stApp {{ background: #21242e; }}
[data-testid="stHeader"] {{ background: transparent; }}
[data-testid="stToolbar"] {{ background:rgba(33,36,46,0.85); border-radius:6px; padding:2px 8px; border:1px solid #3d4f97; }}
[data-testid="stToolbar"] button, [data-testid="stToolbar"] svg {{ color:#ecab37 !important; fill:#ecab37 !important; }}

/* Headings & Widget Labels: High-contrast White/Gold + Game Text Outline */
h1, h2, h3, .stSubheader, [data-testid="stHeadingWithActionElements"] * {{
  font-family: 'Do Hyeon', 'DungGeunMo', sans-serif !important;
  color:#FFE484 !important;
  text-shadow: {OUTLINE} !important;
  letter-spacing: 0.02em;
}}
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] span,
[data-testid="stCheckbox"] label p, [data-testid="stCheckbox"] span,
[data-testid="stRadio"] label p, [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
.stTabs [data-baseweb="tab-panel"] > div p {{
  color:#FFFFFF !important;
  text-shadow: {OUTLINE} !important;
  font-size: 14.5px !important;
}}
[data-testid="stThumbValue"], [data-testid="stTickBar"] * {{
  color:#FFE484 !important;
  text-shadow: {OUTLINE} !important;
  font-weight: 700 !important;
}}

.block-container {{ max-width: 1240px; padding-top: 2.6rem; padding-bottom: 2.5rem; }}

/* Sidebar: Console Rail */
[data-testid="stSidebar"] {{
  background: linear-gradient(180deg, #354275 0%, #242b47 100%);
  border-right:3px solid #ecab37;
}}
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h2 *, [data-testid="stSidebar"] h3 * {{
  font-family: 'DungGeunMo', 'Do Hyeon', sans-serif !important;
  font-size:15px !important; color:#21242e !important; text-shadow:none !important;
  background:#ecab37; padding:7px 10px; border-top:2px solid #fff3b0; border-left:2px solid #fff3b0;
  border-right:2px solid #21242e; border-bottom:2px solid #21242e; border-radius:3px;
}}
[data-testid="stSidebar"] h2 *, [data-testid="stSidebar"] h3 * {{ padding:0; border:none; background:transparent; }}
[data-testid="stSidebarCollapseButton"] svg, [data-testid="collapsedControl"] svg {{ color:#FFE484 !important; fill:#FFE484 !important; }}

/* Nintendo 2001 Carbon Halftone Console Bar */
.n2k-bar {{
  background: radial-gradient(#2c3140 1px, transparent 1px) 0 0/4px 4px, #21242e;
  border-top:2px solid #9fbee7; border-left:2px solid #9fbee7;
  border-right:3px solid #15171e; border-bottom:2px solid #3d4f97;
  padding:10px 16px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;
}}
.n2k-brand {{ display:flex; align-items:center; gap:12px; flex-wrap:wrap; }}
.n2k-pill {{
  background:#ffffff; color:#e60012; font-family:'Silkscreen', 'DungGeunMo', sans-serif;
  font-weight:700; font-size:13px; padding:4px 14px; border-radius:9999px; border:2px solid #e60012;
  text-shadow:none !important;
}}
.n2k-title {{
  font-family:'Do Hyeon', 'DungGeunMo', sans-serif;
  color:#FFE484; font-size:18px; letter-spacing:.04em; text-shadow:{OUTLINE};
}}
.n2k-chip {{
  background:#ecab37; color:#21242e; font-family:'Silkscreen', 'DungGeunMo', monospace;
  font-size:11px; font-weight:700; padding:4px 9px; border-radius:2px; text-shadow:none !important;
}}
.n2k-substrip {{
  background:#9fbee7; border-left:2px solid #ffffff; border-right:3px solid #3d4f97;
  border-bottom:3px solid #3d4f97; padding:6px 14px; margin-bottom:14px; color:#21242e;
  display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px;
}}
.stepper {{ display:flex; align-items:center; gap:6px; flex-wrap:wrap; }}
.step-pill {{
  font-family:'DungGeunMo', 'Silkscreen', sans-serif; font-size:11px; padding:4px 10px; border-radius:2px;
  background:#dedede; color:#21242e; border-top:1px solid #ffffff; border-left:1px solid #ffffff;
  border-right:2px solid #3d4f97; border-bottom:2px solid #3d4f97; text-shadow:none !important;
}}
.step-pill.done {{
  background:#f68d1f; color:#ffffff; border-top-color:#ffb76b; border-left-color:#ffb76b;
  text-shadow:-1px -1px 0 #21242e, 1px 1px 0 #21242e !important;
}}

/* Chapter Key-Art Banner + Animated Motion Overlay */
.chapter-hero {{
  position:relative; border-radius:4px; overflow:hidden; padding:18px 22px; margin-bottom:16px; min-height:148px;
  display:flex; flex-direction:column; justify-content:flex-end;
  border-top:2px solid #ffffff; border-left:2px solid #ffffff;
  border-right:3px solid #3d4f97; border-bottom:3px solid #3d4f97;
  background-size:cover; background-position:center;
}}
.chapter-fx {{ position:absolute; inset:0; pointer-events:none; overflow:hidden; }}
.fx-star {{ position:absolute; width:80px; height:2px; background:linear-gradient(90deg,transparent,#fff3b0);
  transform:rotate(28deg); opacity:0; animation:shoot 3.4s linear infinite; }}
.fx-rain {{ position:absolute; width:1.5px; height:36px; background:linear-gradient(180deg,transparent,rgba(159,190,231,.85));
  transform:rotate(14deg); animation:rain 1.1s linear infinite; }}
.fx-petal {{ position:absolute; width:10px; height:7px; border-radius:8px 0 8px 0; background:#ffb7d5;
  opacity:.85; animation:petal 4.5s linear infinite; }}
.fx-draw {{ position:absolute; inset:10px; border:2px dashed rgba(236,171,55,.7); border-radius:4px;
  clip-path:inset(0 100% 0 0); animation:drawbox 4s ease-in-out infinite alternate; }}
@keyframes shoot {{ 0%{{transform:translate(-60px,-40px) rotate(28deg);opacity:0}} 15%{{opacity:.95}} 75%{{opacity:.8}} 100%{{transform:translate(520px,220px) rotate(28deg);opacity:0}} }}
@keyframes rain {{ 0%{{transform:translateY(-50px) rotate(14deg);opacity:0}} 20%{{opacity:.9}} 100%{{transform:translate(-30px,190px) rotate(14deg);opacity:0}} }}
@keyframes petal {{ 0%{{transform:translate(0,-20px) rotate(0deg);opacity:0}} 15%{{opacity:.9}} 100%{{transform:translate(160px,175px) rotate(260deg);opacity:0}} }}
@keyframes drawbox {{ 0%{{clip-path:inset(0 100% 100% 0)}} 50%{{clip-path:inset(0 0 100% 0)}} 100%{{clip-path:inset(0 0 0 0)}} }}
.chapter-tag {{
  display:inline-block; align-self:flex-start; font-family:'Silkscreen','DungGeunMo',monospace; font-size:10px; font-weight:700;
  color:#21242e; padding:3px 9px; border-radius:2px; margin-bottom:6px; text-shadow:none !important;
}}
.chapter-title {{
  font-family:'Do Hyeon', 'DungGeunMo', sans-serif; font-size:26px; color:#ffffff; margin:0 0 4px;
  text-shadow:{OUTLINE};
}}
.chapter-sub {{ font-size:13.5px; color:#f4f4ff; text-shadow:{OUTLINE}; margin:0; }}

/* Console Tabs: Crisp White/Gold Outlined Text */
.stTabs [data-baseweb="tab-list"] {{
  gap:8px; background:#21242e; padding:8px; border-radius:4px;
  border-top:2px solid #9fbee7; border-left:2px solid #9fbee7;
  border-right:2px solid #15171e; border-bottom:2px solid #15171e;
}}
.stTabs button[data-baseweb="tab"] {{
  border-radius:3px; padding:8px 16px; background:#35447c !important;
  border-top:2px solid #8ba1d4 !important; border-left:2px solid #8ba1d4 !important;
  border-right:2px solid #15171e !important; border-bottom:2px solid #15171e !important;
}}
.stTabs button[data-baseweb="tab"] *, .stTabs button[data-baseweb="tab"] p {{
  font-family:'Do Hyeon', 'DungGeunMo', sans-serif !important; font-size:14px !important;
  color:#FFFFFF !important; text-shadow:{OUTLINE} !important;
}}
.stTabs button[data-baseweb="tab"][aria-selected="true"] {{
  background:#ecab37 !important;
  border-top:2px solid #fff3b0 !important; border-left:2px solid #fff3b0 !important;
  border-right:2px solid #21242e !important; border-bottom:2px solid #21242e !important;
}}
.stTabs button[data-baseweb="tab"][aria-selected="true"] *,
.stTabs button[data-baseweb="tab"][aria-selected="true"] p {{
  color:#21242e !important; text-shadow:none !important;
}}
.stTabs [data-baseweb="tab-panel"] {{
  background:rgba(24, 28, 44, 0.82); padding:20px; border-radius:4px; margin-top:8px;
  border-top:2px solid #9fbee7; border-left:2px solid #9fbee7;
  border-right:3px solid #15171e; border-bottom:3px solid #15171e;
}}

/* White Input Surfaces & Expanders: Dark Ink, NO Outline */
textarea, input, [data-baseweb="select"] > div {{
  background:#ffffff !important; color:#21242e !important; border-radius:3px !important;
  border:2px solid #3d4f97 !important; text-shadow:none !important;
}}
[data-baseweb="select"] span, [data-baseweb="select"] div {{
  color:#21242e !important; text-shadow:none !important;
}}
[data-testid="stExpander"] {{
  background:#f2f4ff !important; border-radius:4px;
  border-top:2px solid #ffffff; border-left:2px solid #ffffff;
  border-right:3px solid #3d4f97; border-bottom:3px solid #3d4f97;
}}
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary *,
[data-testid="stExpander"] [data-testid="stWidgetLabel"] p,
[data-testid="stExpander"] [data-testid="stCheckbox"] label p,
[data-testid="stExpander"] [data-testid="stThumbValue"] {{
  color:#21242e !important; text-shadow:none !important;
}}
[data-testid="stFileUploaderDropzone"] {{
  background:#eef2ff !important; color:#21242e !important; border:2px dashed #3d4f97 !important;
}}
[data-testid="stFileUploaderDropzone"] * {{ color:#21242e !important; text-shadow:none !important; }}
[data-testid="stAlert"] {{
  background:rgba(28,32,48,0.92) !important; border:2px solid #ecab37 !important; border-radius:4px !important;
}}
[data-testid="stAlert"] p {{ color:#FFFFFF !important; text-shadow:none !important; }}

/* Beveled Buttons */
div.stButton > button, div.stDownloadButton > button {{
  font-family:'Do Hyeon', 'DungGeunMo', sans-serif !important;
  border-radius:3px; font-size:14px; letter-spacing:.03em;
  background:#ecab37; color:#21242e !important; padding:.5rem 1.1rem;
  border-top:2px solid #ffe08a; border-left:2px solid #ffe08a;
  border-right:2px solid #21242e; border-bottom:3px solid #21242e;
  text-shadow:none !important;
}}
div.stButton > button *, div.stDownloadButton > button * {{ color:#21242e !important; text-shadow:none !important; }}
div.stButton > button:hover, div.stDownloadButton > button:hover {{ background:#f6b945; transform:translateY(1px); }}
div.stButton > button[kind="primary"] {{
  background:#f68d1f; color:#ffffff !important;
  border-top:2px solid #ffc078; border-left:2px solid #ffc078;
  border-right:2px solid #21242e; border-bottom:3px solid #21242e;
}}
div.stButton > button[kind="primary"] * {{ color:#ffffff !important; text-shadow:{OUTLINE} !important; }}
div.stButton > button[kind="primary"]:hover {{ background:#e60012; }}

/* Clip Studio Paint Dark Workspace Chrome */
.csp-bar {{
  background:#2B2B2E; color:#E4E4E8; border:1px solid #4A90E2; border-radius:4px;
  padding:8px 14px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:10px;
}}
.csp-badge {{ background:#4A90E2; color:#fff; font-family:'Silkscreen',monospace; font-size:10px; font-weight:700; padding:3px 8px; border-radius:2px; }}
.csp-panel {{
  background:#2B2B2E; color:#E6E6EB; border:1px solid #4E4E58; border-radius:4px; padding:10px 14px; margin-bottom:8px;
}}
.csp-panel-title {{ font-family:'DungGeunMo','Do Hyeon',sans-serif; font-size:13px; color:#A8C7FA; letter-spacing:.04em; }}
</style>
"""

LANDING_CSS = """
<style>
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] { display:none !important; }
.block-container { max-width:1180px; padding-top:2.4rem; padding-bottom:1.2rem; }
div.stButton { display:flex; justify-content:center; margin-top:4px; }
div.stButton > button[kind="primary"] {
  font-family: 'Silkscreen', 'DungGeunMo', sans-serif !important;
  font-size:1.05rem; padding:.85rem 2.8rem; border-radius:4px;
  box-shadow: 0 8px 24px rgba(15, 18, 30, 0.45);
}
[data-testid="stCaptionContainer"] { display:flex; justify-content:center; margin-top:6px; }
[data-testid="stCaptionContainer"] p {
  font-family:'DungGeunMo', 'Jua', sans-serif !important;
  background:rgba(33,36,46,0.94); color:#ecab37 !important; text-shadow:none !important;
  font-size:13px !important; padding:6px 16px; border-radius:4px; border:1px solid #3d4f97; display:inline-block;
}
</style>
"""


def _outer_bg_css() -> str:
    uri = _bg_uri("outer_bg.jpg")
    if not uri:
        return ""
    return (
        "<style>\n"
        f'.stApp {{ background: linear-gradient(rgba(22,25,38,0.28), rgba(16,19,32,0.48)), url("{uri}") center/cover fixed no-repeat !important; }}\n'
        "</style>"
    )


def _chapter_panel_css() -> str:
    bgs = [
        (1, "ch1_cute.jpg", "rgba(22, 26, 42, 0.72)"),
        (2, "ch2_noir.jpg", "rgba(18, 20, 32, 0.76)"),
        (3, "ch3_romance.jpg", "rgba(32, 22, 38, 0.72)"),
        (4, "ch4_action.jpg", "rgba(20, 22, 34, 0.76)"),
    ]
    rules = []
    for idx, fname, tint in bgs:
        uri = _bg_uri(fname)
        if uri:
            rules.append(
                f'.stTabs [data-baseweb="tab-panel"]:nth-of-type({idx}) {{ '
                f'background: linear-gradient({tint}, {tint}), url("{uri}") center/cover no-repeat !important; }}'
            )
    return "<style>\n" + "\n".join(rules) + "\n</style>"


def inject(landing: bool = False) -> None:
    css = BASE_CSS + _outer_bg_css() + (LANDING_CSS if landing else _chapter_panel_css())
    st.markdown(css, unsafe_allow_html=True)


def render_chapter_banner(
    bg_file: str, stage_tag: str, title: str, subtitle: str, badge_color: str = "#ecab37", fx: str = "stars"
) -> None:
    uri = _bg_uri(bg_file)
    bg_css = f"linear-gradient(90deg, rgba(22,25,38,.86) 0%, rgba(22,25,38,.45) 65%, rgba(22,25,38,.25) 100%), url('{uri}')" if uri else "#3d4f97"
    fx_html = ""
    if fx == "cute":
        fx_html = '<div class="fx-draw"></div>' + "".join(
            f'<div class="fx-star" style="left:{10 + i * 22}%;top:{15 + (i % 3) * 20}%;animation-delay:{i * 0.7}s;"></div>'
            for i in range(4)
        )
    elif fx == "noir":
        fx_html = "".join(
            f'<div class="fx-rain" style="left:{6 + i * 9}%;top:-20px;animation-delay:{(i % 5) * 0.22}s;"></div>'
            for i in range(11)
        )
    elif fx == "romance":
        fx_html = "".join(
            f'<div class="fx-petal" style="left:{8 + i * 11}%;top:-12px;animation-delay:{i * 0.55}s;"></div>'
            for i in range(8)
        )
    else:
        fx_html = '<div class="fx-draw"></div>' + "".join(
            f'<div class="fx-star" style="left:{5 + i * 20}%;top:{10 + (i % 3) * 25}%;animation-delay:{i * 0.6}s;"></div>'
            for i in range(5)
        )
    st.markdown(
        f"""
        <div class="chapter-hero" style="background-image:{bg_css};">
          <div class="chapter-fx">{fx_html}</div>
          <span class="chapter-tag" style="background:{badge_color};position:relative;z-index:2;">{stage_tag}</span>
          <div class="chapter-title" style="position:relative;z-index:2;">{title}</div>
          <p class="chapter-sub" style="position:relative;z-index:2;">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_studio_header(has_bible: bool, has_ep: bool, has_cuts: bool, has_manuscript: bool, model_label: str) -> None:
    steps = [
        ("01 CUTE·PLAN", True),
        ("02 NOIR·NOVEL", has_ep),
        ("03 ROMANCE·CUTS", has_cuts),
        ("04 ACTION·1000×10000", has_manuscript),
    ]
    pills = "".join(
        f'<span class="step-pill {"done" if ok else ""}">{"▶ " if ok else ""}{label}</span>'
        for label, ok in steps
    )
    st.markdown(
        f"""
        <div class="n2k-bar">
          <div class="n2k-brand">
            <span class="n2k-pill">WEBTOON · OS</span>
            <span class="n2k-title">AI 웹툰-웹소설 콘솔 스튜디오</span>
          </div>
          <div><span class="n2k-chip">MODEL: {model_label}</span></div>
        </div>
        <div class="n2k-substrip">
          <span style="font-family:'DungGeunMo',monospace;font-size:11px;font-weight:700;letter-spacing:.04em;">BYOK CONSOLE MODE · NO SERVER KEY</span>
          <div class="stepper">{pills}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
