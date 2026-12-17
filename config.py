"""앱 설정. API 키는 절대 여기(또는 환경변수)에 두지 않는다."""

TEXT_MODEL = "gemini-3.5-flash-lite"
IMAGE_MODEL = "gemini-3.1-flash-image-preview"  # 키 검증 시 사용 가능한 모델로 자동 선택 가능

MAX_EPISODES = 5
MAX_CUTS_PER_EPISODE = 8  # 과금 폭주 방지 상한
MAX_INPUT_CHARS = 4000

MANUSCRIPT_WIDTH = 1000
MANUSCRIPT_HEIGHT = 10000
