"""The practice-variant artifact pages: written from the repo, read back to the same files."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from svcv4_model.explorer.artifact.pages import (
    SITE_URL,
    context,
    entry,
    render_index,
    render_variant,
    signed,
    source_facts,
)
from svcv4_model.explorer.artifact.recover import (
    assemble,
    dump_bundle,
    normalize,
    notes,
    panes,
    recover_page,
)

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "tests" / "fixtures" / "explorer"
PVS = ROOT / "examples" / "practice-variant-set"

needs_pandoc = pytest.mark.skipif(shutil.which("pandoc") is None, reason="pandoc not installed")


@pytest.fixture(scope="module")
def fixture_ctx():
    return context(FIXTURES, ROOT / "docs")


@pytest.fixture(scope="module")
def repo_ctx():
    return context(PVS, ROOT / "docs")


def _round_trip(ctx, root: Path, slug: str) -> str:
    page = render_variant(ctx, slug)
    got = recover_page(page, fixes=False)
    assert dump_bundle(got.bundle) == (root / slug / "bundle.json").read_text()
    assert got.notes == (root / slug / "notes.md").read_text()
    return page


@needs_pandoc
def test_fixture_round_trips(fixture_ctx):
    page = _round_trip(fixture_ctx, FIXTURES, "tiny")
    # notes.md has no section for the Statement, the families or the records: each gets a
    # heading of its own, which reading the page back leaves out
    assert '<h2 id="l-SVCV4" class="auto">' in page
    assert '<h3 id="l-POP" class="auto">' in page
    assert '<h2 id="s-the-evidence-section" class="auto">' in page


@needs_pandoc
@pytest.mark.parametrize("slug", ["v4-hnf4a", "v6-nf1"])
def test_practice_variant_round_trips(repo_ctx, slug):
    _round_trip(repo_ctx, PVS, slug)


@needs_pandoc
def test_layout_follows_notes(repo_ctx):
    page = render_variant(repo_ctx, "v4-hnf4a")
    heads = re.findall(r'<h([23]) id="([^"]+)"(?: class="(\w+)")?>', page)
    ids = [h[1] for h in heads if h[2] != "rid"]
    assert ids == [
        "s-the-bundle",
        "s-the-tree-at-a-glance",
        "l-SVCV4",
        "l-HOD",
        "l-POP",
        "l-CLN",
        "l-LOC",
        "l-PFD",
        "l-NUL",
        "s-the-variants-section",
        "s-the-concepts-section",
        "s-the-evidence-section",
        "s-changes-from-the-older-fixture",
        "s-open-questions",
    ]
    assert not [h for h in heads if h[2] == "auto"]
    # the Statement's window comes before its prose; a record's prose sits above its window
    statement = page.split('id="l-SVCV4"', 1)[1].split("<h2", 1)[0]
    assert statement.index('<section class="win"') < statement.index("<p>The Statement is")
    gnomad = page.split('id="r-svcv4.record-PVS-v4-HNF4A.gnomad"', 1)[1].split("<h3", 1)[0]
    assert gnomad.index("<p>The gnomAD query") < gnomad.index('<section class="win"')


@needs_pandoc
def test_windows_and_links(repo_ctx):
    page = render_variant(repo_ctx, "v4-hnf4a")
    # the Compact pane is the doc site's two-tier view; the JSON pane keeps the placeholders
    assert '<div class="pane compact"><ul><li><span class="t">Statement</span>' in page
    assert '<details class="more"><summary>more: ' in page
    assert '<a class="jc" href="#l-HOD">/* HOD line, below */</a>' in page
    assert '<span class="jk">"bundleFormat"</span>: "0.1.0"' in page
    # PFD's head names the family it selected, linked to its code page on the live site
    assert (
        f'<span class="k" title="evidenceOutcome">selected </span><a href="{SITE_URL}'
        'explore/codes/NUL/" target="_blank" rel="noopener" class="c" title="code page">NUL</a>'
    ) in page
    # every link is an anchor on the page, the register, or absolute
    ids = set(re.findall(r'\sid="([^"]+)"', page))
    for href in re.findall(r'href="([^"]+)"', page):
        if href.startswith("#"):
            assert href[1:] in ids, href
        else:
            assert href == "index.html" or href.startswith(("http://", "https://")), href


def test_recovery_reads_the_hand_built_shape():
    """Skeleton first, Statement second, no bundleFormat: the hand-built pages' order."""
    bundle = json.loads((FIXTURES / "tiny" / "bundle.json").read_text())
    sid, st = next(iter(bundle["classification"].items()))
    skeleton = {
        sec: {k: f"/* {r['type']}, below */" for k, r in bundle[sec].items()}
        for sec in ("variants", "concepts", "evidence")
    }
    skeleton["classification"] = {sid: "/* the Statement, below */"}
    text = json.dumps(skeleton).replace('"/*', "/*").replace('*/"', "*/")
    windows = [text, json.dumps(st)]
    windows += [
        json.dumps(r) for sec in ("variants", "concepts", "evidence") for r in bundle[sec].values()
    ]
    assert dump_bundle(assemble(windows)) == (FIXTURES / "tiny" / "bundle.json").read_text()


def test_recovery_leaves_out_window_headings():
    page = (
        "<h1>T</h1><p>a</p>"
        '<h2 id="s-x" class="auto">X</h2><section class="win" id="w">x</section>'
        '<h3 id="r-k" class="rid">k</h3>'
    )
    if shutil.which("pandoc") is None:
        pytest.skip("pandoc not installed")
    assert notes(page) == "# T\n\na\n"
    assert panes(page) == []


@pytest.mark.parametrize("path", sorted(PVS.glob("*/bundle.json")), ids=lambda p: p.parent.name)
def test_old_name_fixes_are_no_ops_on_the_repo(path):
    bundle = json.loads(path.read_text())
    assert normalize(bundle) == []
    assert dump_bundle(bundle) == path.read_text()


def test_source_facts_both_layouts():
    a = source_facts((PVS / "v1-actc1" / "source.md").read_text())
    assert a == {
        "tab_url": "https://docs.google.com/spreadsheets/d/"
        "1cxgrH3EZKFLBkUvCRbYdm7evP_vSXApB9_UWgeDT6SI/edit?gid=0#gid=0",
        "gene": "ACTC1",
        "variant": "NM_005159.5:c.488dup",
        "mde": "Hypertrophic Cardiomyopathy (HCM)",
        "mondo": "MONDO:0005045",
        "moi": "AD",
    }
    b = source_facts((PVS / "v5-myh7" / "source.md").read_text())
    assert (b["gene"], b["variant"], b["moi"]) == ("MYH7", "NM_000257.4:c.4909G>A", "AD")
    assert source_facts((PVS / "v29-rs1" / "source.md").read_text())["moi"] == "XL"


def test_index_entry(repo_ctx):
    e = entry(repo_ctx, "v4-hnf4a")
    assert (e.tab, e.pvs_id, e.cls_name, e.cls_code) == (
        "v4",
        "PVS-v4-HNF4A",
        "Pathogenic",
        "pathogenic",
    )
    assert (signed(e.score), signed(e.hod), signed(e.pfd), e.family) == (
        "+15.0",
        "+5.0",
        "+10.0",
        "NUL",
    )
    assert e.source == "SM 24 §1 (November 2026 review version); PVS v4 tab"
    assert e.open_questions == 9
    assert signed(0.0) == "+0.0" and signed(-0.5) == "-0.5" and signed(10.25) == "+10.25"


def test_index_lists_every_variant_in_tab_order(repo_ctx):
    html = render_index(repo_ctx)
    hrefs = re.findall(r'<a class="open" href="([^"]+)\.html">', html)
    assert hrefs[:3] == ["v1-actc1", "v2-atm", "v3-foxg1"]
    assert hrefs[-2:] == ["example-fbn1", "pkp2"]
    assert sorted(hrefs) == sorted(p.parent.name for p in PVS.glob("*/bundle.json"))


@needs_pandoc
def test_check_mode_writes_nothing_into_the_repo():
    before = {p: p.stat().st_mtime_ns for p in (PVS / "v4-hnf4a").iterdir()}
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "export_pv_artifact.py"), "--check", "v4-hnf4a"],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "1/1" in result.stdout
    assert {p: p.stat().st_mtime_ns for p in (PVS / "v4-hnf4a").iterdir()} == before
