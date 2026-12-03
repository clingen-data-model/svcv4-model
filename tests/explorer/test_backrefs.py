"""A code page's "In practice" rows are exactly the pvs-index.json lines with its id (spec §9)."""

import json
import re
import shutil
from pathlib import Path

import pytest

from svcv4_model.explorer import build_all

REPO = Path(__file__).resolve().parents[2]
FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "explorer" / "tiny"
PVS = "examples/practice-variant-set"
_ROW_LINE = re.compile(r"\(\.\./\.\./examples/practice-variant-set/([^/)#]+)\.md#(line-[^)]+)\)")


def _in_practice_rows(page: str) -> list[tuple[str, str]]:
    """`(slug, anchor)` from the Line column of each row of the page's "In practice" table."""
    section = page.split("\n## In practice\n", 1)[1].split("\n## ", 1)[0]
    rows = [r for r in section.splitlines() if r.startswith("| [")]
    # the Variant column's link has no fragment, so the first line link is the Line column
    return [_ROW_LINE.findall(r)[0] for r in rows]


def _check(repo: Path, docs: Path) -> None:
    build_all(repo, docs)
    index = json.loads((docs / "_generated" / "pvs-index.json").read_text())
    pages = sorted((docs / "explore" / "codes").glob("*.md"))
    assert pages
    n_rows = 0
    for path in pages:
        code = path.stem
        if code == "index":
            continue
        want = sorted(
            (e["slug"], e["anchor"])
            for e in index["lines"].get(code, [])
            if e["id"] == f"svcv4:{code}:4.0"
        )
        got = _in_practice_rows(path.read_text())
        assert len(got) == len(set(got)), f"{code}: duplicated row"
        assert sorted(got) == want, code
        n_rows += len(got)
    assert n_rows  # the check saw at least one back reference


def test_fixture_backrefs(tmp_path):
    shutil.copytree(FIXTURE, tmp_path / PVS / "tiny")
    (tmp_path / "docs").mkdir()
    _check(tmp_path, tmp_path / "docs")


@pytest.mark.skipif(
    not any((REPO / PVS).glob("*/bundle.json")), reason="no practice-variant bundles"
)
def test_published_backrefs(tmp_path):
    _check(REPO, tmp_path / "docs")
