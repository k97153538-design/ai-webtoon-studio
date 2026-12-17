"""커밋 전 실행: 저장소에 Google API 키 패턴이 있는지 검사. python scripts/check_secrets.py"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAT = re.compile(r"AIza[0-9A-Za-z_\-]{35}")
SKIP = {".git", "__pycache__", ".venv", "venv", ".pytest_cache"}
bad = []
for p in ROOT.rglob("*"):
    if p.is_file() and not (set(p.parts) & SKIP) and p.suffix not in {".png", ".jpg", ".zip"}:
        try:
            if PAT.search(p.read_text(encoding="utf-8", errors="ignore")):
                bad.append(p)
        except OSError:
            pass
if bad:
    print("키 패턴 발견:", *bad, sep="\n  ")
    sys.exit(1)
print("OK: 키 패턴 없음")
