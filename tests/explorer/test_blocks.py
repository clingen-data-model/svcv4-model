import posixpath
import re
from pathlib import Path, PurePosixPath

import pytest

from svcv4_model.explorer.build import GENERATED_HEADER, Context, load_block_sidecars
from svcv4_model.explorer.bundles import load_bundles
from svcv4_model.explorer.pages.blocks import (
    FIXED_CONCEPTS,
    FIXED_RECORDS,
    block_names,
    render_block,
    render_blocks_index,
)
from svcv4_model.explorer.pages.code_page import linked_blocks
from svcv4_model.explorer.pages.codes_index import render_codes_index
from svcv4_model.explorer.site import pages_for
from svcv4_model.explorer.tree import load_nodes
from tests.explorer.test_code_page import _with_minted_chains

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "explorer"
DOCS = Path(__file__).resolve().parents[2] / "docs"


@pytest.fixture(scope="module")
def nodes():
    return load_nodes()


def _ctx(nodes, tmp_path, bundles=None, **kw) -> Context:
    if bundles is None:
        bundles = load_bundles(ROOT)
    return Context.create(nodes, bundles, docs_dir=tmp_path / "docs", bundles_root=ROOT, **kw)


def _section(page: str, heading: str) -> str:
    return page.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]


# --- the plan's four checks -----------------------------------------------------------------


def test_data_item_page_lists_its_codes(nodes, tmp_path):
    page = render_block("data-items", "affectedCaseObservation", _ctx(nodes, tmp_path))
    assert page.startswith(GENERATED_HEADER + "\n")
    used = _section(page, "Used by")
    assert "[`CLN_AFF`](../../../explore/codes/CLN_AFF.md) (" in used
    assert (
        "[`CLN_AFF_MONO_SPEC_THOR`](../../../explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_THOR)"
        in (used)
    )


def test_unpublished_index_lists_moi(nodes, tmp_path):
    index = render_blocks_index(_ctx(nodes, tmp_path, bundles={}))
    assert "](concepts/MOI.md)" in index


def test_codes_index_links_cells_to_their_rows(nodes, tmp_path):
    index = render_codes_index(_ctx(nodes, tmp_path))
    row = next(x for x in index.splitlines() if x.startswith("| [`CLN_AFF_MONO_SPEC_THOR`]"))
    assert "(../../explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_THOR)" in row
    assert "`svcv4:CLN_AFF_MONO_SPEC_THOR:4.0`" in row
    assert "| cell |" in row


def test_unpublished_index_lists_case_observation(nodes, tmp_path):
    index = render_blocks_index(_ctx(nodes, tmp_path, bundles={}))
    assert "[`CaseObservation`](records/CaseObservation.md)" in index


# --- block list -----------------------------------------------------------------------------


@pytest.mark.parametrize("published", [True, False])
def test_block_list_covers_every_link(nodes, tmp_path, published):
    ctx = _ctx(nodes, tmp_path, bundles=None if published else {})
    names = block_names(ctx)
    for kind, linked in linked_blocks(ctx).items():
        assert linked <= set(names[kind]), kind
    assert set(FIXED_RECORDS) <= set(names["records"])
    assert set(FIXED_CONCEPTS) <= set(names["concepts"])
    assert "molecularMechanismRecord" in names["records"]  # an evidence: registry path
    assert "homozygoteTally" in names["data-items"]  # a registry path head
    if published:
        assert set(ctx.index["dataItems"]) <= set(names["data-items"])
        assert set(ctx.index["records"]) <= set(names["records"])
        assert set(ctx.index["concepts"]) <= set(names["concepts"])
        assert "daft" in names["data-items"]


@pytest.mark.parametrize("published", [True, False])
def test_pages_for_writes_every_block(nodes, tmp_path, published):
    ctx = _ctx(nodes, tmp_path, bundles=None if published else {})
    pages = pages_for(ctx)
    for kind, names in block_names(ctx).items():
        for name in names:
            assert f"explore/blocks/{kind}/{name}.md" in pages
    assert "explore/blocks/index.md" in pages
    assert "explore/codes/index.md" in pages


# --- shape ----------------------------------------------------------------------------------


def test_published_data_item_shape(nodes, tmp_path):
    page = render_block("data-items", "affectedCaseObservation", _ctx(nodes, tmp_path))
    shape = _section(page, "Shape")
    assert '| `case` | 1 of 1 | `"→ svcv4.record:TINY.proband-1"` |' in shape
    assert '| `phenotypeSpecificity` | 1 of 1 | `"SPECIFIC"` |' in shape
    assert '`["→ svcv4.record:TINY.proband-1"]`' in shape


def test_long_examples_are_cut(nodes, tmp_path):
    bundles = load_bundles(ROOT)
    item = bundles["tiny"]["classification"]["svcv4.classification:TINY"]
    item = item["hasEvidenceLines"][0]["hasEvidenceItems"][1]["hasEvidenceItems"][0]
    item = item["hasEvidenceItems"][0]["hasEvidenceItems"][0]
    assert item["name"] == "affectedCaseObservation"
    item["value"]["phenotypeSpecificity"] = "x" * 200
    page = render_block("data-items", "affectedCaseObservation", _ctx(nodes, tmp_path, bundles))
    row = next(x for x in page.splitlines() if x.startswith("| `phenotypeSpecificity`"))
    example = row.split("| ")[-1].strip(" |`")
    assert example.endswith("…") and len(example) <= 60


def test_unpublished_data_item_shape(nodes, tmp_path):
    page = render_block("data-items", "affectedCaseObservation", _ctx(nodes, tmp_path, {}))
    shape = _section(page, "Shape")
    assert "| `phenotypeSpecificity` | input | SPECIFIC/CONSISTENT/INCONSISTENT |" in shape
    assert "Practice examples not yet published" in page
    assert "tiny" not in page


def test_record_and_concept_shape(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path)
    gnomad = _section(render_block("records", "CohortAlleleFrequencyStudyResult", ctx), "Shape")
    assert "| `focusCount` | 1 of 1 | `0` |" in gnomad
    assert '| `focus` | 1 of 1 | `"→ ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST"` |' in gnomad
    epi = _section(render_block("records", "epidemiologyRecord", ctx), "Shape")
    assert "| `value.prevalence` | 1 of 1 | `0.0001` |" in epi
    gene = _section(render_block("concepts", "Gene", ctx), "Shape")
    assert '| `name` | 1 of 1 | `"TESTG"` |' in gene
    unpublished = render_block("records", "CaseObservation", _ctx(nodes, tmp_path, {}))
    assert "Practice examples not yet published" in _section(unpublished, "Shape")


# --- used by, in practice, what it is -------------------------------------------------------


def test_record_used_by_and_in_practice(nodes, tmp_path):
    page = render_block("records", "CaseObservation", _ctx(nodes, tmp_path))
    used = _section(page, "Used by")
    assert "[`affectedCaseObservation`](../data-items/affectedCaseObservation.md)" in used
    assert "[`CLN_AFF`](../../../explore/codes/CLN_AFF.md)" in used
    practice = _section(page, "In practice")
    assert (
        "[TINY TESTG c.1A&gt;G](../../../examples/practice-variant-set/tiny.md"
        "#r-svcv4.record-TINY.proband-1)" in practice
    )


def test_registry_record_used_by(nodes, tmp_path):
    page = render_block("records", "molecularMechanismRecord", _ctx(nodes, tmp_path, {}))
    used = _section(page, "Used by")
    assert "explore/codes/" in used  # the codes whose rules read an evidence: path


def test_data_item_in_practice_and_cited_records(nodes, tmp_path):
    page = render_block("data-items", "daft", _ctx(nodes, tmp_path))
    assert "[`epidemiologyRecord`](../records/epidemiologyRecord.md)" in _section(page, "Used by")
    practice = _section(page, "In practice")
    assert "tiny.md#line-SVCV4.HOD.POP.POP_FRQ)" in practice


def test_concept_used_by(nodes, tmp_path):
    used = _section(render_block("concepts", "Gene", _ctx(nodes, tmp_path)), "Used by")
    assert "`geneContextQualifier`" in used
    moi = render_block("concepts", "MOI", _ctx(nodes, tmp_path, {}))
    assert "`modeOfInheritanceQualifier`" in _section(moi, "Used by")
    assert "[`CLN_AFF`](../../../explore/codes/CLN_AFF.md)" in _section(moi, "Used by")


def test_what_it_is(nodes, tmp_path):
    sidecar = {("data-items", "daft"): "Hand-written prose about DAFT.\n"}
    ctx = _ctx(nodes, tmp_path, block_sidecars=sidecar)
    assert "Hand-written prose about DAFT." in _section(
        render_block("data-items", "daft", ctx), "What it is"
    )
    statement = _section(render_block("records", "Statement", ctx), "What it is")
    assert "other groups' classifications" in statement
    concept = _section(render_block("concepts", "MOI", ctx), "What it is")
    assert "`concepts` section" in concept


def test_index_summary_from_sidecar(nodes, tmp_path):
    sidecar = {
        ("records", "CaseObservation"): "# Heading\n\nOne [person](../x.md) seen. More text.\n"
    }
    index = render_blocks_index(_ctx(nodes, tmp_path, {}, block_sidecars=sidecar))
    row = next(x for x in index.splitlines() if "(records/CaseObservation.md)" in x)
    assert "| One person seen. |" in row
    row = next(x for x in index.splitlines() if "(records/Statement.md)" in x)
    assert "| — |" in row


def test_load_block_sidecars(tmp_path):
    (tmp_path / "blocks" / "records").mkdir(parents=True)
    (tmp_path / "blocks" / "records" / "CaseObservation.md").write_text("A case.\n")
    (tmp_path / "blocks" / "other").mkdir()
    (tmp_path / "blocks" / "other" / "x.md").write_text("ignored\n")
    assert load_block_sidecars(tmp_path) == {("records", "CaseObservation"): "A case.\n"}
    assert load_block_sidecars(tmp_path / "missing") == {}


@pytest.mark.parametrize("published", [True, False])
def test_no_rule_text(nodes, tmp_path, published):
    ctx = _ctx(nodes, tmp_path, bundles=None if published else {})
    for kind, names in block_names(ctx).items():
        for name in names:
            page = render_block(kind, name, ctx)
            assert "unless" not in page and "≥" not in page and "≤" not in page, (kind, name)
            assert "computational" not in page.lower().replace(
                "computationalvariantfunctionalimpactanalysisresult", ""
            )


# --- codes index ----------------------------------------------------------------------------


def test_codes_index_order_and_counts(nodes, tmp_path):
    index = render_codes_index(_ctx(nodes, tmp_path))
    assert index.startswith(GENERATED_HEADER + "\n")
    assert '<input id="codes-filter"' in index
    rows = [x for x in index.splitlines() if x.startswith("| [`") or x.startswith("| `")]
    codes = [re.match(r"\| \[?`([A-Z0-9_]+)`", x)[1] for x in rows]
    assert codes[0] == "SVCV4"
    assert "PFD_ROUTER" not in codes
    assert nodes.is_cell(codes[codes.index("CLN_AFF") + 1])
    assert codes.index("NUL_INF_PLP") == codes.index("NUL_INF") + 1  # minted, after its parent
    assert len(codes) == len(set(codes))
    cln_aff = rows[codes.index("CLN_AFF")]
    assert cln_aff.endswith("| leaf | 1 | 1 |")
    minted = rows[codes.index("NUL_INF_PLP")]
    assert "*not in registry*" in minted and "Informative P/LP variant" in minted


def test_unpublished_codes_index(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path, bundles={})
    index = render_codes_index(ctx)
    assert "| Lines |" not in index
    rows = [x for x in index.splitlines() if x.startswith("| [`") or x.startswith("| `")]
    cells = [c for c in nodes.all_codes() if nodes.is_cell(c)]
    assert len(rows) == len(nodes.page_codes()) + len(cells)


def test_codes_index_minted_pages(nodes, tmp_path):
    index = render_codes_index(
        _ctx(nodes, tmp_path, bundles=_with_minted_chains(load_bundles(ROOT)))
    )
    rows = [x for x in index.splitlines() if x.startswith("| [`")]
    codes = [re.match(r"\| \[`([A-Z0-9_]+)`", x)[1] for x in rows]
    assert codes.index("NUL_PRD_INIT") == codes.index("NUL_PRD") + 1
    assert codes.index("NUL_PRD_INIT_SUB") == codes.index("NUL_PRD_INIT") + 1
    assert "[`CLN_MINT`](../../explore/codes/CLN_MINT.md)" in index


# --- every link resolves --------------------------------------------------------------------

_LINK = re.compile(r"\]\((?!https?:|#|mailto:)([^)#\s]+\.md)(?:#[^)]*)?\)")


@pytest.mark.parametrize(
    "bundles", ["published", "unpublished", "minted"], ids=["published", "unpublished", "minted"]
)
def test_every_md_link_resolves(nodes, bundles):
    loaded = {"published": load_bundles(ROOT), "unpublished": {}}.get(bundles)
    if bundles == "minted":
        loaded = _with_minted_chains(load_bundles(ROOT))
    ctx = Context.create(nodes, loaded, docs_dir=DOCS, bundles_root=ROOT)
    pages = pages_for(ctx)
    missing = set()
    for path, content in pages.items():
        base = PurePosixPath(path).parent
        for target in _LINK.findall(content):
            rel = posixpath.normpath((base / target).as_posix())
            if rel not in pages and not (DOCS / rel).is_file():
                missing.add((path, rel))
    assert not missing
