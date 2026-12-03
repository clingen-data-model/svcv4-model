"""Every code page is found by its method id and ranked first (spec §3.4, §9).

Runs on the built site: `uv run mkdocs build` first, else the test is skipped. `mkdocs.yml` sets
the search separator to `[\\s\\-:]+`, so `svcv4:CLN_AFF:4.0` indexes as `svcv4`, `CLN_AFF` and
`4.0`, and a search for `CLN_AFF` also finds the ids inside bundle-page JSON.
"""

import json
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
INDEX = REPO / "site" / "search" / "search_index.json"
CODES = REPO / "docs" / "explore" / "codes"


@pytest.mark.skipif(not INDEX.is_file(), reason="site not built")
def test_code_pages_carry_method_id_and_boost():
    docs = json.loads(INDEX.read_text())["docs"]
    codes = sorted(p.stem for p in CODES.glob("*.md") if p.stem != "index")
    assert codes
    for code in codes:
        entries = [d for d in docs if d["location"].startswith(f"explore/codes/{code}/")]
        assert entries, f"{code}: no search entry"
        assert any(f"svcv4:{code}:4.0" in d["text"] for d in entries), code
        assert all(d.get("boost") == 2 for d in entries), code
        assert any(f"<code>{code}</code>" in d["title"] for d in entries), code


@pytest.mark.skipif(not INDEX.is_file(), reason="site not built")
def test_separator_splits_method_ids():
    config = json.loads(INDEX.read_text())["config"]
    assert ":" in config["separator"], config["separator"]
