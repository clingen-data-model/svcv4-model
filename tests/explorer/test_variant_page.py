import re
from pathlib import Path

import pytest

from svcv4_model.explorer.build import GENERATED_HEADER, Context, pages_for
from svcv4_model.explorer.bundles import load_bundles
from svcv4_model.explorer.pages.catalog import render_catalog
from svcv4_model.explorer.pages.variant_page import render_variant_page
from svcv4_model.explorer.tree import load_nodes

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "explorer"
PVS = "examples/practice-variant-set/"


@pytest.fixture(scope="module")
def nodes():
    return load_nodes()


def _ctx(nodes, tmp_path, bundles=None) -> Context:
    if bundles is None:
        bundles = load_bundles(ROOT)
    return Context.create(nodes, bundles, docs_dir=tmp_path / "docs", bundles_root=ROOT)


@pytest.fixture
def page(nodes, tmp_path) -> str:
    return render_variant_page("tiny", _ctx(nodes, tmp_path))


def test_line_anchor_and_code_link(page):
    assert page.startswith(GENERATED_HEADER + "\n")
    assert "#### `CLN_AFF` {#line-SVCV4.HOD.CLN.CLN_AFF}" in page
    assert 'href="../../../explore/codes/CLN_AFF/"' in page  # the specifiedBy.id in a window
    assert 'href="../../../explore/codes/CLN_AFF/#CLN_AFF_MONO_SPEC_THOR"' in page


def test_record_heading_and_used_at(page):
    head = "### `svcv4.record:TINY.proband-1` {#r-svcv4.record-TINY.proband-1}"
    assert head in page
    after = page.split(head, 1)[1].split("\n### ", 1)[0]
    assert "](#line-SVCV4.HOD.CLN.CLN_AFF.CLN_AFF_MONO_SPEC_THOR)" in after


def test_variant_used_by_statement_and_records(page):
    head = "### `ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST`"
    after = page.split(head, 1)[1].split("\n### ", 1)[0]
    assert "[`SVCV4`](#line-SVCV4)" in after  # the proposition's subject
    assert "(#r-svcv4.record-TINY.proband-1)" in after  # a record that points to it


def test_header_glance_notes(page):
    assert "# TINY TESTG c.1A>G" in page
    assert "A synthetic variant used only by the generator tests." in page
    assert (
        "| [TESTG](#r-HGNC-0001) | [test disease](#r-MONDO-0000001) "
        "| [Autosomal dominant inheritance](#r-HP-0000006) | [NM_000001.1](#r-NM_000001.1) "
        "| [NC_000001.11:g.1000A>G](#r-ga4gh-VA.TESTTESTTESTTESTTESTTESTTESTTEST) "
        "| Likely Pathogenic | +7.0 |"
    ) in page
    assert "[Download `bundle.json`](tiny.bundle.json)" in page
    glance = page.split("## At a glance", 1)[1].split("\n## ", 1)[0]
    assert "- [`SVCV4`](../../explore/codes/SVCV4.md) +7.0 [↓](#line-SVCV4)" in glance
    assert "\n        - [`CLN`](../../explore/codes/CLN.md) +1.0" in glance
    assert "`LOC_PHE`](../../explore/codes/LOC_PHE.md) — · **ND**" in glance
    # the family note sits under its line, once
    assert page.count("One specific, thoroughly tested proband supports pathogenicity.") == 1
    hod = page.split("#### `HOD` {#line-SVCV4.HOD}", 1)[1].split("\n#### ", 1)[0]
    assert "One specific, thoroughly tested proband" in hod
    assert "## Open questions" in page and "## Changes" not in page


def _html(page: str) -> str:
    markdown = pytest.importorskip("markdown")
    return markdown.markdown(
        page,
        extensions=["attr_list", "md_in_html", "tables", "pymdownx.tabbed", "pymdownx.superfences"],
        extension_configs={"pymdownx.tabbed": {"alternate_style": True}},
    )


def _note_ids_once(notes_md: str, page: str) -> None:
    """Every heading id in notes.md is an id exactly once in the rendered page."""
    ids = re.findall(r'\bid="([^"]+)"', _html(page))
    note_ids = re.findall(r"^#{1,6} .*\{#([^}]+)\}\s*$", notes_md, re.M)
    assert note_ids
    assert {i: ids.count(i) for i in note_ids} == dict.fromkeys(note_ids, 1)


def test_heading_ids_and_fragment_links_resolve(page):
    out = _html(page)
    ids = set(re.findall(r'\bid="([^"]+)"', out))
    frags = set(re.findall(r'href="#([^"]+)"', out))
    assert frags and frags <= ids, sorted(frags - ids)
    assert '<h4 id="line-SVCV4.HOD.CLN.CLN_AFF">' in out


def test_deterministic(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path)
    assert render_variant_page("tiny", ctx) == render_variant_page("tiny", _ctx(nodes, tmp_path))
    assert render_catalog(ctx) == render_catalog(_ctx(nodes, tmp_path))


def test_catalog_row_and_filter(nodes, tmp_path):
    cat = render_catalog(_ctx(nodes, tmp_path))
    assert cat.startswith(GENERATED_HEADER + "\n")
    assert '<input id="pvs-filter"' in cat
    row = next(line for line in cat.splitlines() if "(tiny.md)" in line)
    assert "TESTG" in row and "test disease" in row and "Autosomal dominant" in row
    assert "Likely Pathogenic" in row and "+7.0" in row
    assert "NUL" in row  # the contributing PFD family


def test_no_bundles_writes_no_variant_pages(nodes, tmp_path):
    pages = pages_for(_ctx(nodes, tmp_path, bundles={}))
    assert "explore/codes/CLN_AFF.md" in pages
    assert not [p for p in pages if p.startswith(PVS)]


def test_bundles_give_variant_pages(nodes, tmp_path):
    pages = pages_for(_ctx(nodes, tmp_path))
    assert {PVS + "tiny.md", PVS + "index.md"} <= set(pages)


def test_fixture_note_ids_once(page):
    _note_ids_once((ROOT / "tiny" / "notes.md").read_text(), page)


EXTRA_NOTES = """
## Why this matters {#s-why}

A note the page has no fixed place for.

### A detail {#s-why-detail}

Under the note above.

## MIS: not in this bundle {#l-MIS}

A line note for a code the bundle lacks.

## The variants section {#s-the-variants-section}

About the variants.

## Changes from before {#s-changes}

- One change.

## Untagged heading

Kept, without an id.
"""


def test_every_notes_section_is_kept(nodes, tmp_path):
    notes_md = (ROOT / "tiny" / "notes.md").read_text() + EXTRA_NOTES
    (tmp_path / "tiny").mkdir()
    (tmp_path / "tiny" / "notes.md").write_text(notes_md)
    ctx = Context.create(
        nodes, load_bundles(ROOT), docs_dir=tmp_path / "docs", bundles_root=tmp_path
    )
    page = render_variant_page("tiny", ctx)
    notes = page.split("\n## Notes\n", 1)[1].split("\n## ", 1)[0]
    assert "### Why this matters {#s-why}\n\nA note the page has no fixed place for." in notes
    assert "#### A detail {#s-why-detail}" in notes
    assert "### MIS: not in this bundle {#l-MIS}" in notes
    assert "### Untagged heading\n\nKept, without an id." in notes
    assert "s-the-variants-section" not in notes and "s-changes" not in notes
    # Notes sits after the evidence lines and before the records
    assert page.index("## Evidence lines") < page.index("## Notes") < page.index("## Variants")
    variants = page.split("## Variants", 1)[1].split("\n### ", 1)[0]
    assert '<span id="s-the-variants-section"></span>' in variants
    assert "## Changes from before {#s-changes}" in page
    _note_ids_once(notes_md, page)
