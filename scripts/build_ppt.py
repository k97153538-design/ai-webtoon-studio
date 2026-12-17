"""제출용 PPTX 자동 생성 스크립트: docs/AI_웹툰_웹소설_스튜디오_발표자료.pptx"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "assets" / "bg"
OUT = ROOT / "docs" / "AI_웹툰_웹소설_스튜디오_발표자료.pptx"

SHOT_LANDING = Path(
    r"C:\Users\User\.gemini\antigravity\brain\2c78f478-0070-413b-8212-832480141526\browser_sandbox\screenshots\step_82_shot_1.png"
)
SHOT_STUDIO = Path(
    r"C:\Users\User\.gemini\antigravity\brain\2c78f478-0070-413b-8212-832480141526\browser_sandbox\screenshots\step_84_shot_1.png"
)

C_CARBON = RGBColor(0x21, 0x24, 0x2E)
C_PERI = RGBColor(0x7A, 0x8A, 0xBA)
C_INDIGO = RGBColor(0x3D, 0x4F, 0x97)
C_SKY = RGBColor(0x9F, 0xBE, 0xE7)
C_AMBER = RGBColor(0xEC, 0xAB, 0x37)
C_ORANGE = RGBColor(0xF6, 0x8D, 0x1F)
C_RED = RGBColor(0xE6, 0x00, 0x12)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_DARK = RGBColor(0x18, 0x1B, 0x28)
FONT = "Malgun Gothic"


def set_bg(slide, color: RGBColor):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, tag: str, title: str):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_CARBON
    bar.line.color.rgb = C_INDIGO

    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.45), Inches(0.22), Inches(2.1), Inches(0.5))
    pill.fill.solid()
    pill.fill.fore_color.rgb = C_AMBER
    pill.line.fill.background()
    tf = pill.text_frame
    tf.paragraphs[0].text = tag
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    tf.paragraphs[0].font.name = FONT
    tf.paragraphs[0].font.size = Pt(13)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = C_CARBON

    tb = slide.shapes.add_textbox(Inches(2.75), Inches(0.18), Inches(10.1), Inches(0.6))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.name = FONT
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = C_WHITE


def add_card(slide, left, top, width, height, title: str, bullets: list[str], fill_rgb=C_WHITE, title_rgb=C_INDIGO, body_rgb=C_CARBON):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = fill_rgb
    card.line.color.rgb = C_INDIGO
    card.line.width = Pt(2)

    tb = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.18), Inches(width - 0.5), Inches(height - 0.36))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.name = FONT
    p0.font.size = Pt(18)
    p0.font.bold = True
    p0.font.color.rgb = title_rgb
    p0.space_after = Pt(8)

    for b in bullets:
        p = tf.add_paragraph()
        p.text = "• " + b
        p.font.name = FONT
        p.font.size = Pt(14)
        p.font.color.rgb = body_rgb
        p.space_after = Pt(6)


def add_img_frame(slide, path: Path, left, top, width, height, caption: str = ""):
    if not path.exists():
        return
    frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left - 0.05), Inches(top - 0.05), Inches(width + 0.1), Inches(height + 0.1))
    frame.fill.solid()
    frame.fill.fore_color.rgb = C_CARBON
    frame.line.color.rgb = C_AMBER
    frame.line.width = Pt(2)
    slide.shapes.add_picture(str(path), Inches(left), Inches(top), Inches(width), Inches(height))
    if caption:
        cb = slide.shapes.add_textbox(Inches(left), Inches(top + height + 0.08), Inches(width), Inches(0.35))
        p = cb.text_frame.paragraphs[0]
        p.text = caption
        p.alignment = PP_ALIGN.CENTER
        p.font.name = FONT
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = C_WHITE


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # 1. 제목 슬라이드
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, C_CARBON)
    if (BG / "hero_world.jpg").exists():
        s1.shapes.add_picture(str(BG / "hero_world.jpg"), Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    overlay = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.7), Inches(1.2), Inches(11.9), Inches(5.1))
    overlay.fill.solid()
    overlay.fill.fore_color.rgb = C_CARBON
    overlay.fill.transparency = 0.22
    overlay.line.color.rgb = C_AMBER
    overlay.line.width = Pt(3)

    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.15), Inches(1.6), Inches(3.2), Inches(0.5))
    badge.fill.solid()
    badge.fill.fore_color.rgb = C_RED
    badge.line.fill.background()
    bp = badge.text_frame.paragraphs[0]
    bp.text = "WEBTOON · OS  |  BYOK AGENT"
    bp.alignment = PP_ALIGN.CENTER
    bp.font.name = FONT
    bp.font.size = Pt(14)
    bp.font.bold = True
    bp.font.color.rgb = C_WHITE

    tb = s1.shapes.add_textbox(Inches(1.15), Inches(2.35), Inches(11.0), Inches(2.6))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "AI 웹툰-웹소설 콘솔 스튜디오"
    p.font.name = FONT
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p2 = tf.add_paragraph()
    p2.text = "기획만 입력하면 설정집 · 웹소설 · 컷 이미지 · 1000×10000 원고 · PSD까지"
    p2.font.name = FONT
    p2.font.size = Pt(22)
    p2.font.bold = True
    p2.font.color.rgb = C_AMBER
    p2.space_before = Pt(14)

    p3 = tf.add_paragraph()
    p3.text = "발표자: [이름 입력]   |   Python · Streamlit · Google Gemini API (BYOK) · Pillow · Pytoshop"
    p3.font.name = FONT
    p3.font.size = Pt(15)
    p3.font.color.rgb = C_SKY
    p3.space_before = Pt(26)

    # 2. 프로젝트 개요
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, C_PERI)
    add_header(s2, "01 · OVERVIEW", "프로젝트 개요 — 왜 만들었는가?")
    add_card(
        s2, 0.5, 1.25, 6.2, 5.8,
        "1인 창작 파이프라인 & BYOK 핵심 원칙",
        [
            "문제 정의: 웹소설 집필과 웹툰 콘티·작화·식자·원고 조판을 1인이 병행하기 어려움",
            "목표: 작품 기획만 입력하면 설정집 → 소설 → 컷 이미지 → 1000×10000 원고까지 자동화",
            "BYOK (Bring Your Own Key): 배포 후에도 개발자 API 키 비용 0원 구조",
            "사용자 본인 키 입력 전까지 모든 생성 기능 완전 잠금",
            "생성된 컷은 클립스튜디오 스타일 레이어 편집 및 포토샵(.psd) 저장 지원",
        ],
    )
    add_img_frame(s2, SHOT_LANDING if SHOT_LANDING.exists() else (BG / "ch1_cute.jpg"), 7.0, 1.3, 5.8, 3.6, "등축 2.5D 콘솔 랜딩 & 멀티버스 배경")
    add_img_frame(s2, BG / "ch1_cute.jpg", 7.0, 5.25, 5.8, 1.75, "챕터 1 배경: 아기자기한 기획 · 설정집 공방")

    # 3. 구현 내용 1: 아키텍처 & BYOK 보안
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, C_PERI)
    add_header(s3, "02 · ARCHITECTURE", "구현 내용 1 — BYOK 키 보호 & 아키텍처")
    add_card(
        s3, 0.5, 1.25, 6.8, 5.8,
        "개발자 키 과금 0원 아키텍처 (core/key_guard.py)",
        [
            "단일 관문 데코레이터(@require_user_key)로 모든 생성 함수 통제",
            "os.environ / st.secrets / .env 키 읽기 경로 전면 금지 (테스트로 검증)",
            "키는 브라우저 st.session_state 에만 보관 (디스크·로그·외부 전송 0)",
            "요청마다 with get_client(api_key) 로 새 클라이언트 생성 및 즉시 종료",
            "validate_key(): 무과금 models.list() 조회로 키 검증 + 사용 가능 모델 자동 로드",
            "이미지 생성 전 본인 키 과금 안내 및 동의(confirmed=True) 체크박스 필수",
            "pytest 7개 자동 테스트 & check_secrets.py 통과",
        ],
    )
    add_img_frame(s3, SHOT_STUDIO if SHOT_STUDIO.exists() else (BG / "ch2_noir.jpg"), 7.6, 1.3, 5.2, 3.25, "API 키 입력 전 스튜디오 잠금 화면")
    add_img_frame(s3, BG / "ch2_noir.jpg", 7.6, 4.95, 5.2, 2.05, "챕터 2 배경: 느와르 웹소설 집필실")

    # 4. 구현 내용 2: 4단계 에이전트 파이프라인
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, C_PERI)
    add_header(s4, "03 · PIPELINE", "구현 내용 2 — 4단계 AI 창작 파이프라인")
    add_card(
        s4, 0.5, 1.25, 3.85, 5.8,
        "1~2단계: 설정집 & 웹소설",
        [
            "기획 입력 → 세계관 · 고정 외형 캐릭터 시트 · 회차 플롯 생성",
            "캐릭터 시트를 매 컷 이미지 프롬프트에 재사용해 화풍·외형 일관성 유지",
            "회차별 한국어 웹소설 본문 생성 및 직접 수정 / .txt 다운로드",
        ],
    )
    add_card(
        s4, 4.6, 1.25, 4.1, 5.8,
        "3단계: 컷 & 대사/효과음 연출",
        [
            "본문 → JSON 기반 컷 스크립트 자동 분해",
            "컷별 대사 칸(top / middle / bottom) 위치 지정",
            "컷별 효과음(SFX) 및 배치 위치(4모서리) 편집",
            "영문 이미지 프롬프트 직접 다듬기 지원",
        ],
    )
    add_img_frame(s4, BG / "ch3_romance.jpg", 9.0, 1.3, 3.85, 2.6, "챕터 3 배경: 순정 로맨스 컷 연출")
    add_img_frame(s4, BG / "ch4_action.jpg", 9.0, 4.35, 3.85, 2.6, "챕터 4 배경: 액션 만화 스튜디오")

    # 5. 구현 내용 3: 클립스튜디오 레이어 · 1000x10000 · PSD
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, C_PERI)
    add_header(s5, "04 · STUDIO & PSD", "구현 내용 3 — 클립스튜디오 레이어 · 1000×10000 · PSD")
    add_card(
        s5, 0.5, 1.25, 6.4, 5.8,
        "원고 조판 및 포토샵(.psd) 레이어 분리 저장",
        [
            "실제 연재 규격 1000px × 10000px 세로 원고 캔버스 조판",
            "컷별 레이어 팔레트: 표시(👁️), X/Y 자유 배치, 폭(320~960px), 투명도 조절",
            "원고 테두리(Frame Border): 굵기(0~20px) 및 색상 커스터마이징",
            "클립스튜디오 드로잉 패드: 펜 · 사각 테두리 · 지우개로 직접 스케치 및 합성",
            "포토샵(.psd) 저장: Background / Artwork / FrameBorder / Bubble / SFX 5개 레이어 분리",
            "레퍼런스 출력: 좌표·말풍선·효과음 정보가 담긴 JSON & Markdown 가이드",
        ],
    )
    add_img_frame(s5, BG / "outer_bg.jpg", 7.2, 1.3, 5.6, 3.15, "게임·웹툰 포탈 바깥 배경 + 별똥별·드로잉 모션")
    add_card(
        s5, 7.2, 4.75, 5.6, 2.3,
        "UI/UX & 모션 그래픽 특징",
        [
            "Nintendo 2001 콘솔 크롬 + 클립스튜디오 다크 작업창 조화",
            "한글 게임 폰트(Do Hyeon · Jua · 둥근모꼴) + 4방향 텍스트 외곽선",
            "챕터별 4종 맞춤 모션(별똥별 · 빗줄기 · 벚꽃 · 스케치 선)",
        ],
        fill_rgb=C_CARBON, title_rgb=C_AMBER, body_rgb=C_WHITE,
    )

    # 6. 동영상 시연
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, C_PERI)
    add_header(s6, "05 · DEMO VIDEO", "구현 및 시연 동영상")
    add_card(
        s6, 0.7, 1.4, 11.9, 1.6,
        "YouTube 시연 영상 URL (공개 / 일부 공개)",
        [
            "YouTube 링크: https://youtu.be/5SByOmDLVSU (공개 설정 완료)",
            "제출 파일: 원본 MP4 (5~15분) / LMS 용량 초과 시 720p 이하 인코딩본 동봉",
        ],
        fill_rgb=C_CARBON, title_rgb=C_AMBER, body_rgb=C_WHITE,
    )
    add_card(
        s6, 0.7, 3.3, 11.9, 3.6,
        "시연 영상 주요 흐름",
        [
            "1) 등축 2.5D 모션 그래픽 랜딩 → 키 없이 진입 불가 확인 → 본인 Gemini API 키 입력 및 모델 자동 로드",
            "2) 작품 기획 입력 → 설정집(캐릭터 시트) 생성 → 1회차 웹소설 본문 생성",
            "3) 컷 스크립트 분해 → 컷별 대사 칸 · 효과음 위치 편집",
            "4) 과금 동의 후 컷 이미지 생성 → 레이어 자유 배치 · 원고 테두리 · 드로잉 패드 시연",
            "5) 1000×10000 원고 PNG, 레퍼런스 JSON/MD, 레이어 분리 포토샵(.psd) 다운로드 확인",
        ],
    )

    # 7. 회고 / Future Work + GitHub
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, C_PERI)
    add_header(s7, "06 · RETROSPECTIVE", "회고 / Future Work & 소스 코드")
    add_card(
        s7, 0.5, 1.3, 6.0, 4.1,
        "회고 (트러블슈팅 & 배운 점)",
        [
            "클라이언트 조기 종료 오류 → with get_client() 컨텍스트 관리로 해결",
            "구형 모델 404 오류 → models.list() 기반 동적 모델 선택으로 해결",
            "어두운 배경 위 텍스트 가독성 저하 → 게임 폰트 + 외곽선으로 해결",
            "PSD RLE 압축 오류 → Raw 채널 인코딩 + 단위 테스트로 검증 완료",
        ],
    )
    add_card(
        s7, 6.8, 1.3, 6.0, 4.1,
        "Future Work",
        [
            "참조 이미지(Image-to-Image) 기반 다회차 캐릭터 외형 일관성 강화",
            "말풍선 꼬리 방향 자동 추론 및 컷 간 세로 스크롤 인터랙티브 편집기 고도화",
            "다국어(영/일) 웹툰 자동 식자 번역 파이프라인 확장",
            "Streamlit Cloud 공개 배포 및 사용자 피드백 반영",
        ],
    )
    add_card(
        s7, 0.5, 5.65, 12.3, 1.4,
        "GitHub Public 저장소 (소스 코드 다운로드)",
        [
            "GitHub URL: https://github.com/k97153538-design/ai-webtoon-studio  (Public · 소스 코드 다운로드 가능)",
        ],
        fill_rgb=C_CARBON, title_rgb=C_AMBER, body_rgb=C_WHITE,
    )

    prs.save(OUT)
    print("Saved:", OUT, OUT.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
