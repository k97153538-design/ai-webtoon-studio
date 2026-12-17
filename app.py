import io
import zipfile

import streamlit as st

import config
from core import image_gen, manuscript, novel, webtoon
from core.key_guard import (
    InvalidUserKeyError,
    MissingUserKeyError,
    list_available_models,
    mask_secret,
    validate_key,
)
from ui import theme
from ui.csp_canvas import render_csp_canvas
from ui.landing import render_hero

st.set_page_config(page_title="AI 웹툰-웹소설 스튜디오", page_icon="🎨", layout="wide")
S = st.session_state
S.setdefault("api_key", "")
S.setdefault("key_ok", False)
S.setdefault("started", False)
S.setdefault("models", [])

SAMPLE_PLAN = (
    "장르: 현대 로맨스 판타지 코미디\n"
    "주인공: 서지우(24세, 마감에 쫓기는 웹툰 작가 지망생), 카엘(택배 상자에 잘못 배송된 하급 신)\n"
    "줄거리: 어느 날 지우의 자취방에 '신계 반송 불가' 택배로 신이 배송된다. "
    "지우는 신의 능력을 빌려 조회수 1위 웹툰을 만들려 하고, 카엘은 신계로 돌아가기 위해 얼떨결에 어시스턴트가 된다."
)


def _pick_model(models: list[str], preferred: list[str], keyword: str, fallback: str) -> tuple[list[str], int]:
    opts = models[:] if models else [fallback]
    for p in preferred:
        if p in opts:
            return opts, opts.index(p)
    for i, m in enumerate(opts):
        if keyword in m.lower():
            return opts, i
    if fallback not in opts:
        opts.insert(0, fallback)
    return opts, 0


# ---------- 랜딩 화면 (등축 모션 그래픽) ----------
if not S.started:
    theme.inject(landing=True)
    render_hero()
    if st.button("▶ PRESS START · 스튜디오 시작하기", type="primary"):
        S.started = True
        st.rerun()
    st.caption("시작 후 본인의 Google API 키를 입력해야 생성 기능이 활성화됩니다.")
    st.stop()

theme.inject()

# ---------- 키 게이트: 키가 검증되기 전에는 아래 기능에 진입 불가 ----------
with st.sidebar:
    st.header("🔑 내 Google API 키")
    st.caption("키는 세션 메모리에만 보관되며 저장·전송·로그되지 않습니다. 탭을 닫으면 사라집니다.")
    typed = st.text_input("Gemini API 키", type="password", placeholder="AIza...")
    c1, c2 = st.columns(2)
    if c1.button("확인", use_container_width=True):
        try:
            validate_key(typed)
            S.api_key, S.key_ok = typed.strip(), True
            try:
                S.models = list_available_models(S.api_key)
            except Exception:
                S.models = []
            st.success("키 확인 완료")
        except (MissingUserKeyError, InvalidUserKeyError) as e:
            S.api_key, S.key_ok, S.models = "", False, []
            st.error(mask_secret(e, typed))
    if c2.button("키 삭제", use_container_width=True):
        S.api_key, S.key_ok, S.models = "", False, []
        st.rerun()

    if S.key_ok:
        st.divider()
        st.subheader("⚙️ 모델 설정")
        t_opts, t_idx = _pick_model(
            S.models,
            [config.TEXT_MODEL, "gemini-3.5-flash", "gemini-3-flash", "gemini-2.5-flash"],
            "flash",
            config.TEXT_MODEL,
        )
        i_opts, i_idx = _pick_model(
            S.models,
            [config.IMAGE_MODEL, "gemini-nano-banana-3", "gemini-3.1-flash-image", "gemini-3-pro-image-preview"],
            "image",
            config.IMAGE_MODEL,
        )
        S.text_model = st.selectbox("텍스트 모델", t_opts, index=t_idx)
        S.image_model = st.selectbox("이미지 모델", i_opts, index=i_idx)

    st.divider()
    st.warning("이미지 생성은 **본인 키로 과금**될 수 있습니다. (개발자 키 미사용)")
    if st.button("← 처음 화면으로", use_container_width=True):
        S.started = False
        st.rerun()

if not S.key_ok:
    theme.render_chapter_banner(
        "hero_world.jpg",
        "GATE LOCKED · BYOK CONSOLE",
        "🎨 AI 웹툰-웹소설 스튜디오",
        "왼쪽 사이드바에 본인의 Google API 키를 입력하고 '확인'을 눌러야 4개 챕터가 열립니다.",
        badge_color="#f68d1f",
    )
    st.info("👈 왼쪽 사이드바에 본인의 Google API 키를 입력하고 **확인**을 눌러야 스튜디오가 열립니다.")
    st.stop()

KEY = S.api_key
theme.render_studio_header(
    bool(S.get("bible")),
    bool(S.get("episode")),
    bool(S.get("cuts")),
    bool(S.get("manuscript_png")),
    S.get("text_model", config.TEXT_MODEL),
)


def run(fn, *a, **kw):
    try:
        return fn(*a, **kw)
    except Exception as e:
        st.error(mask_secret(e, KEY))
        return None


tab_plan, tab_novel, tab_cuts, tab_studio = st.tabs(
    ["1️⃣ 기획 · 설정집", "2️⃣ 웹소설 집필", "3️⃣ 컷 · 대사/효과음", "4️⃣ 원고 조판 (1000×10000)"]
)

# ---------- 1. 기획 & 설정집 (아기자기한 컨셉) ----------
with tab_plan:
    theme.render_chapter_banner(
        "ch1_cute.jpg",
        "CHAPTER 01 · COZY & CUTE WORLD",
        "아기자기한 기획 · 설정집 공방",
        "작품의 세계관과 캐릭터 외형 시트를 아기자기하게 설계하세요.",
        badge_color="#ecab37",
        fx="cute",
    )
    col_l, col_r = st.columns([1, 1.15], gap="large")
    with col_l:
        st.subheader("작품 기획 입력")
        if st.button("예시 기획 불러오기"):
            S.plan_input = SAMPLE_PLAN
        plan = st.text_area(
            "장르·세계관·등장인물·줄거리·분위기",
            key="plan_input",
            height=220,
            max_chars=config.MAX_INPUT_CHARS,
            placeholder="기획 내용을 입력하세요...",
        )
        style = st.selectbox("웹툰 그림체", ["한국 웹툰 컬러", "로맨스 판타지풍", "흑백 만화", "수채화풍"])
        if st.button("✨ 설정집 생성", type="primary", disabled=not (plan or "").strip()):
            with st.spinner("세계관·캐릭터 시트 작성 중..."):
                S.bible = run(novel.build_bible, KEY, plan, model=S.get("text_model"))
    with col_r:
        st.subheader("설정집 · 캐릭터 시트 (수정 가능)")
        if S.get("bible"):
            S.bible = st.text_area("생성된 설정집", S.bible, height=340, label_visibility="collapsed")
            st.download_button("설정집 다운로드 (.md)", S.bible, file_name="bible.md")
        else:
            st.info("왼쪽에서 기획을 입력하고 **설정집 생성**을 누르면 캐릭터 외형 시트가 만들어집니다.")

# ---------- 2. 웹소설 (느와르 컨셉) ----------
with tab_novel:
    theme.render_chapter_banner(
        "ch2_noir.jpg",
        "CHAPTER 02 · NOIR STORYTELLING",
        "느와르 · 서사 웹소설 집필실",
        "설정집을 바탕으로 몰입감 있는 회차별 웹소설 본문을 집필합니다.",
        badge_color="#f68d1f",
        fx="noir",
    )
    if not S.get("bible"):
        st.info("먼저 **1️⃣ 기획 · 설정집** 탭에서 설정집을 생성해 주세요.")
    else:
        c_ep, c_note, c_btn = st.columns([0.8, 2.2, 1])
        ep = c_ep.number_input("회차", 1, config.MAX_EPISODES, 1)
        note = c_note.text_input("이번 회차 연출 요청(선택)", placeholder="예: 코믹한 첫 만남 강조")
        c_btn.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
        if c_btn.button("✍️ 본문 생성", type="primary", use_container_width=True):
            with st.spinner("웹소설 집필 중..."):
                S.episode = run(novel.write_episode, KEY, S.bible, int(ep), note, model=S.get("text_model"))
        if S.get("episode"):
            S.episode = st.text_area("웹소설 본문 (직접 수정 가능)", S.episode, height=380)
            st.download_button("소설 다운로드 (.txt)", S.episode, file_name=f"episode_{ep}.txt")

# ---------- 3. 컷 스크립트 & 대사·효과음 편집 (순정 로맨스 컨셉) ----------
with tab_cuts:
    theme.render_chapter_banner(
        "ch3_romance.jpg",
        "CHAPTER 03 · PURE ROMANCE SCRIPT",
        "순정 로맨스 · 컷 & 대사/효과음 연출",
        "장면을 웹툰 컷으로 분해하고 말풍선과 효과음(SFX) 위치를 섬세하게 다듬습니다.",
        badge_color="#ecab37",
        fx="romance",
    )
    if not S.get("episode"):
        st.info("먼저 **2️⃣ 웹소설 집필** 탭에서 본문을 생성해 주세요.")
    else:
        c_sl, c_go = st.columns([2, 1])
        n_cuts = c_sl.slider("생성할 웹툰 컷 수", 1, config.MAX_CUTS_PER_EPISODE, 4)
        c_go.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
        if c_go.button("🎬 컷 스크립트 분해", type="primary", use_container_width=True):
            with st.spinner("장면 분해 및 대사·효과음 추출 중..."):
                S.cuts = run(webtoon.make_cut_script, KEY, S.bible, S.episode, n_cuts, model=S.get("text_model"))
                S.images = {}
                S.manuscript_png = None

        if S.get("cuts"):
            st.caption("각 컷의 대사 칸(말풍선), 효과음(SFX), 배치 위치를 직접 다듬을 수 있습니다.")
            for i, c in enumerate(S.cuts):
                with st.expander(f"컷 {c.get('cut', i + 1)} · {c.get('composition', '')}", expanded=(i < 2)):
                    a, b = st.columns(2)
                    c["dialogue"] = a.text_input("대사 칸", value=c.get("dialogue", ""), key=f"dlg_{i}")
                    c["bubble_pos"] = a.selectbox(
                        "말풍선 위치", ["top", "middle", "bottom"],
                        index=["top", "middle", "bottom"].index(c.get("bubble_pos", "top")),
                        key=f"bpos_{i}",
                    )
                    c["sfx"] = b.text_input("효과음 (SFX)", value=c.get("sfx", ""), key=f"sfx_{i}")
                    c["sfx_pos"] = b.selectbox(
                        "효과음 위치", ["bottom_right", "top_right", "bottom_left", "top_left"],
                        index=["bottom_right", "top_right", "bottom_left", "top_left"].index(c.get("sfx_pos", "bottom_right")),
                        key=f"spos_{i}",
                    )
                    c["image_prompt"] = st.text_area("영문 이미지 프롬프트", value=c.get("image_prompt", ""), height=70, key=f"ip_{i}")

# ---------- 4. 이미지 생성 & 클립스튜디오 스타일 레이어/원고 조판 (액션 만화 컨셉) ----------
with tab_studio:
    theme.render_chapter_banner(
        "ch4_action.jpg",
        "CHAPTER 04 · CLIP STUDIO & ACTION",
        "클립스튜디오 레이어 · 1000×10000 원고 & PSD",
        "컷별 레이어(위치·테두리·대사·효과음)를 자유 배치하고 직접 그린 뒤 포토샵(.psd)으로 저장합니다.",
        badge_color="#f68d1f",
        fx="action",
    )
    if not S.get("cuts"):
        st.info("먼저 **3️⃣ 컷 · 대사/효과음** 탭에서 컷 스크립트를 만들어 주세요.")
    else:
        st.markdown(
            f"""
            <div class="csp-bar">
              <div><span class="csp-badge">CLIP STUDIO WORKSPACE</span> &nbsp; <b>1000 × 10000 px</b> · 레이어 분리 · PSD 내보내기</div>
              <div style="font-size:11px;color:#A8C7FA;">생성된 컷: {len(S.get('images') or {})} / {len(S.cuts)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        n = len(S.cuts)
        st.warning(f"총 **{n}컷**의 이미지를 **당신의 API 키**로 생성합니다. 요금이 청구될 수 있습니다.")
        ok = st.checkbox("본인 API 키로 과금될 수 있음을 이해하고 동의합니다")

        col_ctrl, col_view = st.columns([1.05, 1.35], gap="large")
        with col_ctrl:
            if st.button("🎨 컷 이미지 일괄 생성", type="primary", disabled=not ok, use_container_width=True):
                S.images = {}
                for c in S.cuts:
                    with st.spinner(f"컷 {c.get('cut')} 이미지 생성 중..."):
                        img = run(
                            image_gen.generate_cut_image,
                            KEY,
                            c.get("image_prompt", ""),
                            S.bible,
                            style,
                            confirmed=ok,
                            model=S.get("image_model"),
                        )
                        if img:
                            S.images[c.get("cut")] = img

            st.markdown('<div class="csp-panel"><div class="csp-panel-title">📑 레이어 팔레트 (자유 배치 · 원고 테두리)</div></div>', unsafe_allow_html=True)
            for idx, c in enumerate(S.cuts):
                cid = c.get("cut", idx + 1)
                with st.expander(f"🗂️ Layer: 컷 {cid} (테두리·좌표·투명도 · PSD)", expanded=(idx == 0)):
                    c["visible"] = st.checkbox("레이어 표시 (👁️)", value=c.get("visible", True), key=f"vis_{idx}")
                    l1, l2 = st.columns(2)
                    c["x"] = l1.number_input("X 좌표 (px)", 0, 900, int(c.get("x") if c.get("x") is not None else 40), step=10, key=f"lx_{idx}")
                    use_auto_y = l2.checkbox("Y 자동 정렬", value=(c.get("y") is None), key=f"ay_{idx}")
                    if use_auto_y:
                        c["y"] = None
                    else:
                        c["y"] = l2.number_input("Y 좌표 (px)", 0, 9800, int(c.get("y") or (80 + idx * 1060)), step=20, key=f"ly_{idx}")
                    c["width"] = l1.slider("컷 폭 (px)", 320, 960, int(c.get("width") or 920), step=20, key=f"lw_{idx}")
                    c["opacity"] = l2.slider("투명도", 30, 255, int(c.get("opacity", 255)), key=f"lop_{idx}")
                    c["border_width"] = l1.slider("원고 테두리 굵기 (px)", 0, 20, int(c.get("border_width", 6)), key=f"lbw_{idx}")
                    c["border_color"] = l2.color_picker("테두리 색", c.get("border_color", "#1E1B2E"), key=f"lbc_{idx}")
                    if (S.get("images") or {}).get(cid):
                        psd_bytes = manuscript.export_cut_psd(
                            S["images"][cid], c, panel_width=c["width"], show_bubble=True, show_sfx=True
                        )
                        st.download_button(
                            f"💾 컷 {cid} 포토샵(.psd) 저장",
                            psd_bytes,
                            file_name=f"cut_{cid}.psd",
                            use_container_width=True,
                            key=f"psd_{idx}",
                        )

            st.markdown('<div class="csp-panel"><div class="csp-panel-title">📐 원고 조판 & 직접 그리기(CSP 캔버스)</div></div>', unsafe_allow_html=True)
            fixed_10k = st.checkbox("1000px × 10000px 실제 원고 캔버스 고정", value=True)
            gap_px = st.slider("자동 정렬 컷 간격 (px)", 40, 320, 140, step=20)
            show_bubble = st.checkbox("대사 칸(말풍선) 레이어 합성", value=True)
            show_sfx = st.checkbox("효과음(SFX) 레이어 합성", value=True)
            bg_col = st.color_picker("Background 레이어 색", "#FFFFFF")
            sketch_up = st.file_uploader("그린 스케치 PNG 레이어 올리기(선택)", type=["png"])

            if S.get("images"):
                if st.button("🧩 레이어 합성 · 1000×10000 원고 & 레퍼런스 생성", use_container_width=True):
                    png_bytes, meta = manuscript.compose_manuscript(
                        S.cuts,
                        S.images,
                        width=config.MANUSCRIPT_WIDTH,
                        height=config.MANUSCRIPT_HEIGHT,
                        gap=gap_px,
                        bg_color=bg_col,
                        show_bubble=show_bubble,
                        show_sfx=show_sfx,
                        fixed_canvas=fixed_10k,
                        sketch_overlay=sketch_up.getvalue() if sketch_up else None,
                    )
                    ref_json, ref_md = manuscript.build_reference_files(S.cuts, meta, title="웹툰 원고 컷 레퍼런스")
                    S.manuscript_png = png_bytes
                    S.layout_meta = meta
                    S.ref_json = ref_json
                    S.ref_md = ref_md

            if S.get("manuscript_png"):
                meta = S.layout_meta
                st.success(f"원고 완성: {meta['canvas_width']}×{meta['canvas_height']}px (사용 높이 {meta['used_height']}px)")
                st.download_button("원고 PNG 다운로드 (1000×10000)", S.manuscript_png, file_name="webtoon_manuscript_1000x10000.png", use_container_width=True)
                st.download_button("레퍼런스 JSON 다운로드", S.ref_json, file_name="reference_script.json", use_container_width=True)
                st.download_button("대사·효과음 가이드 (.md)", S.ref_md, file_name="reference_guide.md", use_container_width=True)

                buf = io.BytesIO()
                with zipfile.ZipFile(buf, "w") as z:
                    z.writestr("webtoon_manuscript.png", S.manuscript_png)
                    z.writestr("reference_script.json", S.ref_json)
                    z.writestr("reference_guide.md", S.ref_md)
                    for c in S.cuts:
                        cid = c.get("cut")
                        b = S.images.get(cid)
                        if b:
                            z.writestr(f"cuts/cut_{cid}.png", b)
                            z.writestr(
                                f"psd/cut_{cid}.psd",
                                manuscript.export_cut_psd(b, c, panel_width=c.get("width"), show_bubble=show_bubble, show_sfx=show_sfx),
                            )
                st.download_button("전체 패키지 ZIP (원고+컷+PSD+레퍼런스)", buf.getvalue(), file_name="webtoon_package.zip", use_container_width=True)

        with col_view:
            st.markdown('<div class="csp-panel"><div class="csp-panel-title">🖌️ 클립스튜디오 드로잉 & 원고 테두리 패드</div></div>', unsafe_allow_html=True)
            render_csp_canvas()
            if S.get("manuscript_png"):
                st.subheader("원고 미리보기 (세로 스크롤)")
                st.image(S.manuscript_png, caption="1000px 폭 웹툰 원고 미리보기", use_container_width=True)
            elif S.get("images"):
                st.subheader("생성된 개별 컷")
                for k in sorted(S.images):
                    st.image(S.images[k], caption=f"컷 {k}", width=460)
            else:
                st.info("위 드로잉 패드에서 직접 스케치·테두리를 그리거나, 컷 이미지를 생성한 뒤 레이어를 조판해 보세요.")
