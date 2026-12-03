import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

import pytest
from mkdocs.exceptions import PluginError

from svcv4_model.explorer import build_all
from svcv4_model.explorer.build import GENERATED_HEADER
from svcv4_model.explorer.site import MANIFEST, TrackedPageError, tracked_files

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "explorer" / "tiny"
HOOK = Path(__file__).resolve().parents[2] / "hooks" / "explorer.py"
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


def _stale_page(docs: Path, rel: str) -> Path:
    page = docs / rel
    page.write_text(f"---\nsearch:\n  boost: 2\n---\n{GENERATED_HEADER}\n\n# GONE\n")
    return page


def _list_in_manifest(docs: Path, rel: str) -> None:
    manifest = docs / MANIFEST
    manifest.write_text(json.dumps([*json.loads(manifest.read_text()), rel]))


def test_deletes_stale_page_listed_in_manifest(repo):
    docs = repo / "docs"
    build_all(repo, docs)
    stale = _stale_page(docs, "explore/codes/GONE.md")
    _list_in_manifest(docs, "explore/codes/GONE.md")
    build_all(repo, docs)
    assert not stale.exists()


def test_deletes_stale_page_with_long_front_matter(repo):
    docs = repo / "docs"
    build_all(repo, docs)
    stale = docs / "explore" / "codes" / "GONE.md"
    front = "".join(f"key{i}: {i}\n" for i in range(30))
    stale.write_text(f"---\n{front}---\n{GENERATED_HEADER}\n\n# GONE\n")
    _list_in_manifest(docs, "explore/codes/GONE.md")
    build_all(repo, docs)
    assert not stale.exists()


def test_keeps_page_with_header_not_in_manifest(repo):
    docs = repo / "docs"
    build_all(repo, docs)
    page = _stale_page(docs, "explore/codes/GONE.md")
    build_all(repo, docs)
    assert page.exists()


def test_keeps_manifest_listed_page_without_header(repo):
    docs = repo / "docs"
    build_all(repo, docs)
    page = docs / "explore" / "codes" / "MINE.md"
    page.write_text("# Mine\n")
    _list_in_manifest(docs, "explore/codes/MINE.md")
    build_all(repo, docs)
    assert page.read_text() == "# Mine\n"


@pytest.mark.parametrize("text", [None, "not json", '{"a": 1}'])
def test_bad_manifest_deletes_nothing(repo, text):
    _add_fixture(repo)
    docs = repo / "docs"
    build_all(repo, docs)
    manifest = docs / MANIFEST
    if text is None:
        manifest.unlink()
    else:
        manifest.write_text(text)
    shutil.rmtree(repo / PVS / "tiny")
    build_all(repo, docs)
    assert (docs / PVS / "tiny.md").exists()
    assert (docs / PVS / "tiny.bundle.json").exists()
    assert json.loads(manifest.read_text())  # rewritten for the next run


def test_manifest_cannot_reach_outside_generated_places(repo):
    docs = repo / "docs"
    build_all(repo, docs)
    outside = docs / "index.md"
    outside.write_text(f"{GENERATED_HEADER}\n# Home\n")
    _list_in_manifest(docs, "index.md")
    build_all(repo, docs)
    assert outside.exists()


def _git_repo(repo: Path) -> None:
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)


def _git_add(repo: Path, *paths: Path) -> None:
    subprocess.run(["git", "add", "--", *map(str, paths)], cwd=repo, check=True)


def test_tracked_files_outside_git_is_empty(repo):
    (repo / "docs" / PVS).mkdir(parents=True)
    (repo / "docs" / PVS / "index.md").write_text("# PVS\n")
    assert tracked_files(repo / "docs") == set()


def test_published_build_refuses_to_overwrite_tracked_page(repo):
    _git_repo(repo)
    index = repo / "docs" / PVS / "index.md"
    index.parent.mkdir(parents=True)
    index.write_text("# Practice variant set\n")
    _git_add(repo, index)
    assert tracked_files(repo / "docs") == {index}
    _add_fixture(repo)
    with pytest.raises(TrackedPageError, match="index.md: tracked hand-maintained page"):
        build_all(repo, repo / "docs")
    assert index.read_text() == "# Practice variant set\n"
    assert not (repo / "docs" / PVS / "tiny.md").exists()  # nothing written


def test_untracked_pages_are_written_then_deleted_by_manifest(repo):
    _git_repo(repo)
    docs = repo / "docs"
    keep = docs / PVS / "v1-actc1.md"  # tracked, hand-maintained, not a slug in the bundles
    keep.parent.mkdir(parents=True)
    keep.write_text("# ACTC1\n")
    _git_add(repo, keep)
    mine = docs / PVS / "draft.md"  # untracked, no header
    mine.write_text("# Draft\n")
    _add_fixture(repo)
    build_all(repo, docs)
    assert GENERATED_HEADER in (docs / PVS / "index.md").read_text()
    shutil.rmtree(repo / PVS / "tiny")
    build_all(repo, docs)
    left = sorted(p.name for p in (docs / PVS).iterdir())
    assert left == ["draft.md", "v1-actc1.md"]
    assert keep.read_text() == "# ACTC1\n"


def _hook():
    spec = importlib.util.spec_from_file_location("explorer_hook", HOOK)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_hook_reports_a_bad_bundle_in_one_line(repo):
    bad = repo / PVS / "broken" / "bundle.json"
    bad.parent.mkdir()
    bad.write_text("{not json")
    config = {"config_file_path": str(repo / "mkdocs.yml"), "docs_dir": str(repo / "docs")}
    with pytest.raises(PluginError) as err:
        _hook().on_pre_build(config)
    msg = str(err.value)
    assert "\n" not in msg
    assert msg.startswith("explorer: ValueError: ")
    assert str(bad) in msg


def test_writes_leave_no_temp_files(repo):
    _add_fixture(repo)
    docs = repo / "docs"
    build_all(repo, docs)
    assert not [p for p in docs.rglob("*") if p.name.endswith(".tmp")]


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


def _add_tour(repo: Path, name: str, text: str) -> None:
    tours = repo / "explorer" / "tours"
    tours.mkdir(parents=True, exist_ok=True)
    (tours / f"{name}.md").write_text(text)


def test_copies_tours_with_header(repo):
    _add_tour(repo, "tour", "# Tour\n\nBody.\n")
    _add_tour(repo, "tour-pfd", "---\nsearch:\n  exclude: true\n---\n# PFD tour\n")
    docs = repo / "docs"
    written = _rel(build_all(repo, docs), docs)
    assert {"explore/tour.md", "explore/tour-pfd.md"} <= written
    tour = (docs / "explore" / "tour.md").read_text().splitlines()
    assert tour[0] == GENERATED_HEADER
    assert "# Tour" in tour
    pfd = (docs / "explore" / "tour-pfd.md").read_text().splitlines()
    assert pfd[:4] == ["---", "search:", "  exclude: true", "---"]
    assert pfd[4] == GENERATED_HEADER
    assert build_all(repo, docs) == []


def test_removed_tour_is_deleted_and_pathways_are_never_touched(repo):
    _add_tour(repo, "tour", "# Tour\n")
    docs = repo / "docs"
    pathway = docs / "explore" / "pathways" / "nonsense.md"
    pathway.parent.mkdir(parents=True)
    pathway.write_text(f"{GENERATED_HEADER}\n# Nonsense\n")
    build_all(repo, docs)
    _list_in_manifest(docs, "explore/pathways/nonsense.md")
    (repo / "explorer" / "tours" / "tour.md").unlink()
    build_all(repo, docs)
    assert not (docs / "explore" / "tour.md").exists()
    assert pathway.exists()


def test_tour_named_like_a_generated_page_is_refused(repo):
    _add_tour(repo, "map", "# Not the map\n")
    docs = repo / "docs"
    with pytest.raises(ValueError, match="explore/map.md"):
        build_all(repo, docs)
    assert not (docs / "explore").exists()  # nothing written


TINY_STATEMENT = "#/classification/svcv4.classification:TINY"


def test_tour_window_directive_renders_a_tab_set(repo):
    _add_fixture(repo)
    _add_tour(
        repo,
        "tour",
        f"# Tour\n\nThe Statement:\n{{{{ window: tiny {TINY_STATEMENT} }}}}\n"
        f"Again:\n\n  {{{{window: tiny {TINY_STATEMENT}}}}}\n",
    )
    docs = repo / "docs"
    build_all(repo, docs)
    page = (docs / "explore" / "tour.md").read_text()
    assert "{{" not in page
    assert page.count('<div class="tabbed-set tabbed-alternate win"') == 2
    assert 'id="__xw_1_1"' in page and 'id="__xw_2_1"' in page  # unique on the page
    assert f"tiny {TINY_STATEMENT}" in page
    assert "line, below …" in page  # child lines stubbed, as on the variant page
    assert "../../examples/practice-variant-set/tiny/#r-" in page  # records link to the bundle
    assert "Practice examples not yet published" not in page


def test_tour_window_for_missing_bundle_says_not_published(repo):
    _add_tour(repo, "tour", f"# Tour\n\n{{{{ window: tiny {TINY_STATEMENT} }}}}\n\nAfter.\n")
    docs = repo / "docs"
    build_all(repo, docs)
    page = (docs / "explore" / "tour.md").read_text()
    assert "*Practice examples not yet published.*" in page
    assert "tabbed-set" not in page and "{{" not in page
    assert "After." in page


def test_tour_window_with_bad_pointer_is_refused(repo):
    _add_fixture(repo)
    _add_tour(repo, "tour", "# Tour\n\n{{ window: tiny #/classification/nope }}\n")
    docs = repo / "docs"
    with pytest.raises(ValueError, match=r"explorer/tours/tour\.md: .*#/classification/nope"):
        build_all(repo, docs)
    assert not (docs / "explore" / "tour.md").exists()


def test_tracked_files_cover_explore(repo):
    _git_repo(repo)
    pathway = repo / "docs" / "explore" / "pathways" / "nonsense.md"
    pathway.parent.mkdir(parents=True)
    pathway.write_text("# Nonsense\n")
    _git_add(repo, pathway)
    assert tracked_files(repo / "docs") == {pathway}


def test_tour_refuses_to_overwrite_tracked_explore_page(repo):
    _add_tour(repo, "tour", "# Tour\n")
    docs = repo / "docs"
    page = docs / "explore" / "tour.md"
    page.parent.mkdir(parents=True)
    page.write_text("# Hand-written tour\n")
    with pytest.raises(TrackedPageError, match="tour.md: tracked hand-maintained page"):
        build_all(repo, docs, tracked={page})
    assert page.read_text() == "# Hand-written tour\n"
