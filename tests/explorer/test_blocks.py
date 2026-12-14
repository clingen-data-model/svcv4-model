import posixpath
import re
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path, PurePosixPath

import pytest
from markdown.extensions.toc import slugify

from svcv4_model.explorer.build import GENERATED_HEADER, Context, load_block_sidecars
from svcv4_model.explorer.bundles import load_bundles
from svcv4_model.explorer.pages.blocks import (
    FIXED_CONCEPTS,
    FIXED_RECORDS,
    Usage,
    block_names,
    render_block,
    render_blocks_index,
    usage,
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


@dataclass
class Built:
    """One context, with `usage(ctx)` computed once for every page rendered from it."""

    ctx: Context

    @cached_property
    def use(self) -> Usage:
        return usage(self.ctx)

    def block(self, kind: str, name: str) -> str:
        return render_block(kind, name, self.ctx, self.use)

    def index(self) -> str:
        return render_blocks_index(self.ctx, self.use)


@pytest.fixture(scope="module")
def pub(nodes, tmp_path_factory) -> Built:
    return Built(_ctx(nodes, tmp_path_factory.mktemp("pub")))


@pytest.fixture(scope="module")
def unpub(nodes, tmp_path_factory) -> Built:
    return Built(_ctx(nodes, tmp_path_factory.mktemp("unpub"), bundles={}))


@pytest.fixture(params=[True, False], ids=["published", "unpublished"])
def built(request, pub, unpub) -> Built:
    return pub if request.param else unpub


def _section(page: str, heading: str) -> str:
    return page.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]


# --- the plan's four checks -----------------------------------------------------------------


def test_data_item_page_lists_its_codes(pub):
    page = pub.block("data-items", "affectedCaseObservation")
    assert page.startswith(GENERATED_HEADER + "\n")
    used = _section(page, "Used by")
    assert "[`CLN_AFF`](../../../explore/codes/CLN_AFF.md) (" in used
    assert (
        "[`CLN_AFF_MONO_SPEC_EXCL`](../../../explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_EXCL)"
        in (used)
    )


def test_unpublished_index_lists_moi(unpub):
    index = unpub.index()
    assert "](concepts/MOI.md)" in index


def test_codes_index_links_cells_to_their_rows(pub):
    index = render_codes_index(pub.ctx)
    row = next(x for x in index.splitlines() if x.startswith("| [`CLN_AFF_MONO_SPEC_EXCL`]"))
    assert "(../../explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_EXCL)" in row
    assert "`svcv4:CLN_AFF_MONO_SPEC_EXCL:4.0`" in row
    assert "| cell |" in row


def test_unpublished_index_lists_case_observation(unpub):
    index = unpub.index()
    assert "[`CaseObservation`](records/CaseObservation.md)" in index


# --- block list -----------------------------------------------------------------------------


def test_block_list_covers_every_link(built):
    ctx = built.ctx
    names = block_names(ctx)
    for kind, linked in linked_blocks(ctx).items():
        assert linked <= set(names[kind]), kind
    assert set(FIXED_RECORDS) <= set(names["records"])
    assert set(FIXED_CONCEPTS) <= set(names["concepts"])
    assert "molecularMechanismRecord" in names["records"]  # an evidence: registry path
    assert "homozygoteTally" in names["data-items"]  # a registry path head
    if ctx.published:
        assert set(ctx.index["dataItems"]) <= set(names["data-items"])
        assert set(ctx.index["records"]) <= set(names["records"])
        assert set(ctx.index["concepts"]) <= set(names["concepts"])
        assert "daft" in names["data-items"]


def test_pages_for_writes_every_block(built):
    ctx = built.ctx
    pages = pages_for(ctx)
    for kind, names in block_names(ctx).items():
        for name in names:
            assert f"explore/blocks/{kind}/{name}.md" in pages
    assert "explore/blocks/index.md" in pages
    assert "explore/codes/index.md" in pages


# --- shape ----------------------------------------------------------------------------------


def test_published_data_item_shape(pub):
    page = pub.block("data-items", "affectedCaseObservation")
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


def test_unpublished_data_item_shape(unpub):
    page = unpub.block("data-items", "affectedCaseObservation")
    shape = _section(page, "Shape")
    # read by the CLN_AFF cells (Q4)
    assert "| `phenotypeSpecificity` | input | the field that places a case in its cell |" in shape
    # an example that restates a rule (the POP_FRQ gate on CLN_AFF) or is absent shows a dash
    for kind, names in block_names(unpub.ctx).items():
        for name in names:
            for row in _section(unpub.block(kind, name), "Shape").splitlines()[1:]:
                if row.startswith("| `"):
                    assert not row.endswith("|  |"), (kind, name, row)
    assert "Practice examples not yet published" in page
    assert "tiny" not in page


def test_record_and_concept_shape(pub, unpub):
    gnomad = _section(pub.block("records", "CohortAlleleFrequencyStudyResult"), "Shape")
    assert "| `focusCount` | 1 of 1 | `0` |" in gnomad
    assert '| `focus` | 1 of 1 | `"→ ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST"` |' in gnomad
    epi = _section(pub.block("records", "epidemiologyRecord"), "Shape")
    assert "| `value.prevalence` | 1 of 1 | `0.0001` |" in epi
    gene = _section(pub.block("concepts", "Gene"), "Shape")
    assert '| `name` | 1 of 1 | `"TESTG"` |' in gene
    unpublished = unpub.block("records", "CaseObservation")
    assert "Practice examples not yet published" in _section(unpublished, "Shape")


# --- used by, in practice, what it is -------------------------------------------------------


def test_record_used_by_and_in_practice(pub):
    page = pub.block("records", "CaseObservation")
    used = _section(page, "Used by")
    assert "[`affectedCaseObservation`](../data-items/affectedCaseObservation.md)" in used
    assert "[`CLN_AFF`](../../../explore/codes/CLN_AFF.md)" in used
    practice = _section(page, "In practice")
    assert (
        "[TINY TESTG c.1A&gt;G](../../../examples/practice-variant-set/tiny.md"
        "#r-svcv4.record-TINY.proband-1)" in practice
    )


def test_registry_record_used_by(unpub):
    page = unpub.block("records", "molecularMechanismRecord")
    used = _section(page, "Used by")
    assert "explore/codes/" in used  # the codes whose rules read an evidence: path


def test_data_item_in_practice_and_cited_records(pub):
    page = pub.block("data-items", "daft")
    assert "[`epidemiologyRecord`](../records/epidemiologyRecord.md)" in _section(page, "Used by")
    practice = _section(page, "In practice")
    assert "tiny.md#line-SVCV4.HOD.POP.POP_FRQ)" in practice


def test_concept_used_by(pub, unpub):
    used = _section(pub.block("concepts", "Gene"), "Used by")
    assert "`geneContextQualifier`" in used
    moi = unpub.block("concepts", "MOI")
    assert "`modeOfInheritanceQualifier`" in _section(moi, "Used by")
    assert "[`CLN_AFF`](../../../explore/codes/CLN_AFF.md)" in _section(moi, "Used by")
    gene = _section(unpub.block("concepts", "Gene"), "Used by")
    assert gene.strip() == "It fills the proposition's `geneContextQualifier` slot."


def test_index_counts_code_pages(unpub):
    row = next(x for x in unpub.index().splitlines() if "(data-items/affectedCaseObservation" in x)
    assert row.endswith("| 1 |")  # CLN_AFF; its 20 cells collapse into it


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


#: A derived namespace is lowercase and stands alone or before `:`; anchors such as
#: `#line-SVCV4.HOD` and `#r-svcv4.record-…` are not namespaces.
_RULE_TEXT = re.compile(
    r"[≥≤]|(?i:\bunless\b|configur|speciali)"
    r"|(?<![#\w-])[a-z0-9]+(?:-[a-z0-9]+)*-svcv4(?![\w.-])"
    r"|[+\-−]\s?\d+(?:\.\d+)?\s*(?i:points?|pts)\b|×\s*\d"
)


def test_no_rule_text(built):
    """Explore pages never restate a rule or a derived specification.

    Point values, thresholds, caps and `<group>-svcv4` ids are left out by construction (spec
    §1.3, §12 Q17): no page reads them. This scan of every code page, block page and index guards
    against a regression.
    """
    pages = {p: c for p, c in pages_for(built.ctx).items() if p.startswith("explore/")}
    assert "explore/blocks/index.md" in pages and "explore/codes/index.md" in pages
    found = {(p, m.group(0)) for p, c in pages.items() for m in _RULE_TEXT.finditer(c)}
    assert not found
    assert _RULE_TEXT.search("read by vcep-hl-svcv4:CLN_AFF:1.0, +0.5 points, × 2, Unless")
    for path, content in pages.items():
        text = content.lower().replace("computationalvariantfunctionalimpactanalysisresult", "")
        assert "computational" not in text, path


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
    assert codes.index("NUL_INF_MINT") == codes.index("NUL_INF") + 1  # minted, after its parent
    assert len(codes) == len(set(codes))
    cln_aff = rows[codes.index("CLN_AFF")]
    assert cln_aff.endswith("| leaf | 1 | 1 |")
    minted = rows[codes.index("NUL_INF_MINT")]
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
    assert codes.index("NUL_PRD_MINT") == codes.index("NUL_PRD") + 1
    assert codes.index("NUL_PRD_MINT_SUB") == codes.index("NUL_PRD_MINT") + 1
    assert "[`CLN_MINT`](../../explore/codes/CLN_MINT.md)" in index


# --- every link resolves --------------------------------------------------------------------

_MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
_HREF = re.compile(r'href="([^"]+)"')
_EXTERNAL = re.compile(r"^(?:https?:|mailto:)")


def _anchors(content: str) -> set[str]:
    """The fragment ids a page gives: `id="…"`, `{#…}` and the slugs of its other headings."""
    ids = set(re.findall(r'\bid="([^"]+)"', content)) | set(re.findall(r"\{#([^}\s]+)\}", content))
    for m in re.finditer(r"^#{1,6} (.+?)\s*$", content, re.M):
        heading = m.group(1)
        if "{#" in heading:
            continue
        heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        heading = re.sub(r"<[^>]+>", "", heading).replace("`", "")
        ids.add(slugify(heading, "-"))
    return ids


def _served_dir(path: str) -> PurePosixPath:
    """The URL directory MkDocs serves a page at: `a/b.md` at `a/b/`, `a/index.md` at `a/`."""
    p = PurePosixPath(path)
    return p.parent if p.name == "index.md" else p.parent / p.stem


def _source(rel: str, pages: dict[str, str]) -> str | None:
    """The generated page or the file under docs/ that a docs-relative path names."""
    if rel in pages:
        return pages[rel]
    return (DOCS / rel).read_text() if (DOCS / rel).is_file() else None


def _broken_links(pages: dict[str, str]) -> set[tuple[str, str]]:
    broken = set()
    for path, content in pages.items():
        here = _anchors(content)
        md = [(t, False) for t in _MD_LINK.findall(content)]
        html = [(t, True) for t in _HREF.findall(content)]
        for target, served in md + html:
            if _EXTERNAL.match(target):
                continue
            url, _, frag = target.partition("#")
            if not url:
                if frag not in here:
                    broken.add((path, target))
                continue
            if url.endswith(".bundle.json") and not served:
                continue  # Task 8 copies each bundle next to its page
            if served:  # a served URL, relative to the page's directory: a/b/ is a/b.md
                rel = posixpath.normpath((_served_dir(path) / url).as_posix())
                options = [f"{rel}.md", f"{rel}/index.md"] if url.endswith("/") else []
            elif url.endswith(".md"):
                options = [posixpath.normpath((PurePosixPath(path).parent / url).as_posix())]
            else:
                options = []
            source = next((c for c in map(lambda r: _source(r, pages), options) if c), None)
            if source is None or (frag and frag not in _anchors(source)):
                broken.add((path, target))
    return broken


@pytest.mark.parametrize("which", ["published", "unpublished", "minted"])
def test_every_link_resolves(nodes, which):
    """Every relative link in every generated page, fragments included, reaches a generated
    page or a file under docs/; `<slug>.bundle.json` links are allowed (Task 8 writes them)."""
    bundles = {"published": load_bundles(ROOT), "unpublished": {}}.get(which)
    if which == "minted":
        bundles = _with_minted_chains(load_bundles(ROOT))
    ctx = Context.create(nodes, bundles, docs_dir=DOCS, bundles_root=ROOT)
    assert not _broken_links(pages_for(ctx))


def test_link_check_catches_bad_fragments():
    pages = {
        "a.md": "# A page\n\n## `X` — y\n\n[ok](b.md#r-1) [ok](#a-page) [ok](#x-y)\n",
        "b.md": '### key {#r-1}\n\n<span id="c"></span>\n\n[bad](a.md#nope) [bad](#c2)\n',
    }
    assert _broken_links(pages) == {("b.md", "a.md#nope"), ("b.md", "#c2")}
