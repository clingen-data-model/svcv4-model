import json
import shutil
from pathlib import Path

import pytest

from svcv4_model.explorer import build_all
from svcv4_model.explorer.build import GENERATED_HEADER

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "explorer" / "tiny"
PVS = "examples/practice-variant-set"


@pytest.fixture
def repo(tmp_path) -> Path:
    """A tmp repo root with no bundles and an empty docs directory."""
    (tmp_path / PVS).mkdir(parents=True)
    (tmp_path / "docs").mkdir()
    return tmp_path


def _add_fixture(repo: Path) -> None:
    shutil.copytree(FIXTURE, repo / PVS / "tiny")


def _rel(paths, docs: Path) -> set[str]:
    return {p.relative_to(docs).as_posix() for p in paths}


def test_writes_code_and_variant_pages_with_bundles(repo):
    _add_fixture(repo)
    docs = repo / "docs"
    written = _rel(build_all(repo, docs), docs)
    assert "explore/codes/CLN_AFF.md" in written
    assert f"{PVS}/tiny.md" in written
    assert f"{PVS}/index.md" in written
    assert "_generated/pvs-index.json" in written
    assert (docs / PVS / "tiny.bundle.json").read_text() == (FIXTURE / "bundle.json").read_text()
    index = json.loads((docs / "_generated" / "pvs-index.json").read_text())
    assert index["bundleFormat"] == "0.1.0"
    assert "CLN_AFF" in index["lines"]


def test_second_run_writes_nothing(repo):
    _add_fixture(repo)
    docs = repo / "docs"
    assert build_all(repo, docs)
    assert build_all(repo, docs) == []


def test_no_bundles_writes_code_pages_only(repo):
    docs = repo / "docs"
    written = _rel(build_all(repo, docs), docs)
    codes = {p for p in written if p.startswith("explore/codes/")}
    assert "explore/codes/index.md" in codes
    assert len(codes - {"explore/codes/index.md"}) == 53
    assert "explore/blocks/index.md" in written
    assert not any(p.startswith("examples/") for p in written)
    assert not (docs / "examples").exists()
    assert not (docs / "_generated" / "pvs-index.json").exists()


def test_code_page_header_after_front_matter(repo):
    docs = repo / "docs"
    build_all(repo, docs)
    head = (docs / "explore" / "codes" / "CLN_AFF.md").read_text().splitlines()[:10]
    assert head[0] == "---"
    assert GENERATED_HEADER in head


def test_keeps_files_without_header(repo):
    docs = repo / "docs"
    mine = docs / "explore" / "codes" / "NOTES.md"
    mine.parent.mkdir(parents=True)
    mine.write_text("# Hand-written\n")
    build_all(repo, docs)
    assert mine.read_text() == "# Hand-written\n"


def test_never_touches_hand_maintained_variant_pages(repo):
    docs = repo / "docs"
    pvs = docs / PVS
    pvs.mkdir(parents=True)
    (pvs / "index.md").write_text("# Practice variant set\n")
    (pvs / "v1-actc1.md").write_text("# ACTC1\n")
    assert not any(p.is_relative_to(pvs) for p in build_all(repo, docs))
    assert (pvs / "index.md").read_text() == "# Practice variant set\n"
    assert (pvs / "v1-actc1.md").read_text() == "# ACTC1\n"


def test_deletes_stale_generated_pages(repo):
    docs = repo / "docs"
    build_all(repo, docs)
    stale = docs / "explore" / "codes" / "GONE.md"
    stale.write_text(f"---\nsearch:\n  boost: 2\n---\n{GENERATED_HEADER}\n\n# GONE\n")
    build_all(repo, docs)
    assert not stale.exists()


def test_removing_bundles_deletes_their_outputs(repo):
    _add_fixture(repo)
    docs = repo / "docs"
    build_all(repo, docs)
    shutil.rmtree(repo / PVS / "tiny")
    build_all(repo, docs)
    pvs = docs / PVS
    assert not (pvs / "tiny.md").exists()
    assert not (pvs / "tiny.bundle.json").exists()
    assert not (docs / "_generated" / "pvs-index.json").exists()


def test_keeps_json_it_did_not_write(repo):
    docs = repo / "docs"
    other = docs / PVS / "other.bundle.json"
    other.parent.mkdir(parents=True)
    other.write_text("{}\n")
    build_all(repo, docs)
    assert other.read_text() == "{}\n"
