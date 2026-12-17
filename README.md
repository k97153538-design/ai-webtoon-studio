# 🎨 AI 웹툰-웹소설 스튜디오 (BYOK)

기획 내용만 입력하면 **설정집(캐릭터 시트) → 웹소설 본문 → 웹툰 컷 스크립트(대사/효과음) → 컷 이미지 → 1000×10000 실제 원고 조판 & 레퍼런스**까지 한 번에 생성하는 Streamlit 기반 AI 에이전트입니다.

## ✨ 주요 기능
- **등축(Isometric) 2.5D 모션 그래픽 랜딩**: Canvas 2D 기반 인트로 애니메이션
- **4단계 AI 스튜디오 파이프라인**:
  1. **기획 · 설정집**: 세계관, 고정 외형 캐릭터 시트, 회차 플롯 생성 및 편집
  2. **웹소설 집필**: 설정집 기반 회차별 본문 작성 및 `.txt` 내보내기
  3. **컷 · 대사/효과음**: 장면 분해 후 컷별 대사 칸(`top`/`middle`/`bottom`), 효과음(`SFX`), 이미지 프롬프트 개별 수정
  4. **원고 조판 (`1000×10000 px`)**: 실제 웹툰 연재 규격 세로 캔버스에 컷 배치, 말풍선·효과음 합성, PNG/ZIP 및 **식자용 레퍼런스(`reference_script.json`, `reference_guide.md`)** 다운로드

## 🔐 BYOK 보안 설계 (개발자 키 비용 0원)
- 사용자가 **본인의 Google(Gemini) API 키**를 입력하고 검증(`models.list()`)한 뒤에만 모든 생성 기능이 열립니다.
- 키는 `st.session_state`(세션 메모리)에만 보관되며 디스크·DB·로그·외부 서버로 저장·전송되지 않습니다.
- 코드베이스 어디에도 `os.environ`, `st.secrets`, `.env`, 하드코딩된 키가 없습니다. (`tests/test_key_guard.py`로 자동 검증)
- 이미지 생성 전 **본인 키 과금 안내 및 동의 체크박스**를 거쳐야 호출됩니다.
- 배포 시(Streamlit Cloud 등) Secrets/환경변수에 API 키를 절대 넣지 마세요.

## 🚀 실행 방법
```bash
git clone <YOUR_GITHUB_REPO_URL>
cd webtoon-agent
pip install -r requirements.txt
streamlit run app.py
```

## 🧪 테스트 및 키 유출 검사
```bash
pytest -q
python scripts/check_secrets.py
```

## 📁 폴더 구조
```text
app.py                  # 스튜디오 UI 및 4단계 워크플로우
config.py               # 기본 모델명, 원고 규격(1000x10000), 상한 설정
core/
  key_guard.py          # BYOK 단일 관문(@require_user_key), 모델 조회, 마스킹
  novel.py              # 설정집 및 웹소설 생성
  webtoon.py            # 웹툰 컷 스크립트 JSON 분해
  image_gen.py          # 컷 이미지 생성(과금 동의 필수)
  manuscript.py         # 1000x10000 원고 조판, 말풍선/효과음 합성, 레퍼런스 생성
ui/
  landing.py            # 등축 2.5D 모션 그래픽 랜딩
  theme.py              # 스튜디오 테마 및 스테퍼 헤더
docs/
  reference_example.json # 컷별 대사/효과음 레퍼런스 샘플
  submission.md         # PPT 목차 및 시연 영상 대본
tests/
  test_key_guard.py     # 키 보호/차단/마스킹 검증 테스트
  test_manuscript.py    # 1000x10000 원고 조판 및 레퍼런스 테스트
scripts/
  check_secrets.py      # 커밋 전 API 키 패턴 검사
```

## 📎 제출 링크 (작성용)
- **GitHub (Public)**: https://github.com/k97153538-design/ai-webtoon-studio
- **YouTube 시연 영상 (공개/일부 공개)**: https://youtu.be/5SByOmDLVSU
