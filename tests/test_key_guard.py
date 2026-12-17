import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core import image_gen, key_guard, novel, webtoon  # noqa: E402

FAKE = "AIza" + "x" * 35


def test_generation_blocked_without_key():
    for fn, args in [
        (novel.build_bible, ("", "plan")),
        (novel.write_episode, ("", "bible", 1)),
        (webtoon.make_cut_script, ("", "b", "e", 3)),
        (image_gen.generate_cut_image, ("", "p", "c", "s")),
    ]:
        with pytest.raises(key_guard.MissingUserKeyError):
            fn(*args)
    with pytest.raises(key_guard.MissingUserKeyError):
        novel.build_bible(None, "plan")


def test_image_requires_cost_confirmation():
    with pytest.raises(image_gen.CostNotConfirmedError):
        image_gen.generate_cut_image(FAKE, "p", "c", "s")


def _source_files():
    files = [ROOT / "app.py", ROOT / "config.py"] + list((ROOT / "core").glob("*.py"))
    return files


def test_no_developer_key_paths():
    forbidden = [r"os\.environ", r"getenv", r"st\.secrets", r"GOOGLE_API_KEY", r"GEMINI_API_KEY",
                 r"load_dotenv", r"AIza[0-9A-Za-z_\-]{35}"]
    for f in _source_files():
        # 주석/문서 문자열 설명은 허용하지 않기 위해 전체 텍스트를 검사하되 key_guard 설명문은 제외 패턴 처리
        text = f.read_text(encoding="utf-8")
        text = re.sub(r'""".*?"""', "", text, flags=re.S)  # docstring 제외
        for pat in forbidden:
            assert not re.search(pat, text), f"{f.name}: forbidden pattern {pat}"


def test_client_created_only_in_key_guard():
    for f in _source_files():
        if f.name == "key_guard.py":
            continue
        assert "genai.Client(" not in f.read_text(encoding="utf-8"), f.name


def test_key_not_leaked_in_errors(monkeypatch, capsys):
    class Boom:
        def __init__(self, api_key):
            raise ValueError(f"bad key {api_key}")

    monkeypatch.setattr(key_guard.genai, "Client", Boom)
    with pytest.raises(key_guard.InvalidUserKeyError) as ei:
        key_guard.validate_key(FAKE)
    assert FAKE not in str(ei.value)

    with pytest.raises(RuntimeError) as ei2:
        novel.build_bible(FAKE, "plan")
    assert FAKE not in str(ei2.value)
    out = capsys.readouterr()
    assert FAKE not in out.out + out.err
