import copy
import posixpath
import re
from pathlib import Path, PurePosixPath

import pytest

from svcv4_model.explorer.build import Context
from svcv4_model.explorer.bundles import load_bundles
from svcv4_model.explorer.pages.code_facts import minted_page_codes
from svcv4_model.explorer.pages.code_page import linked_blocks, render_code_page
from svcv4_model.explorer.pages.code_shape import hides_example
from svcv4_model.explorer.tree import load_nodes

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "explorer"


@pytest.fixture(scope="module")
def nodes():
    return load_nodes()


def _ctx(nodes, tmp_path, bundles=None, **kw) -> Context:
    if bundles is None:
        bundles = load_bundles(ROOT)
    return Context.create(nodes, bundles, docs_dir=tmp_path / "docs", bundles_root=ROOT, **kw)


def test_cln_aff_header_cells_and_backrefs(nodes, tmp_path):
    page = render_code_page("CLN_AFF", _ctx(nodes, tmp_path))
    assert page.startswith("---\nsearch:\n  boost: 2\n---\n")
    assert "**Method id:** `svcv4:CLN_AFF:4.0`" in page
    assert "1 line in 1 practice variant" in page
    assert '<span id="CLN_AFF_MONO_SPEC_THOR"></span>' in page
    assert "../../examples/practice-variant-set/tiny.md#line-SVCV4.HOD.CLN.CLN_AFF)" in page
    # the cell's own back reference sits on its row
    assert "tiny.md#line-SVCV4.HOD.CLN.CLN_AFF.CLN_AFF_MONO_SPEC_THOR" in page
    assert "TINY TESTG c.1A&gt;G" in page  # the title from notes.md


def test_cln_aff_sections_in_order(nodes, tmp_path):
    page = render_code_page("CLN_AFF", _ctx(nodes, tmp_path))
    order = [
        "## What it means",
        "## Where it sits",
        "## Line shape",
        "## Data items",
        "## Cells",
        "## Records it draws on",
        "## Specification",
        "## Outcomes without a score",
        "## In practice",
    ]
    positions = [page.index(h) for h in order]
    assert positions == sorted(positions)
    assert "## Children" not in page  # CLN_AFF is a leaf by display kind
    assert "../../explore/blocks/data-items/affectedCaseObservation.md" in page
    assert "../../explore/blocks/records/CaseObservation.md" in page
    assert "`count_times_points`" not in page.split("## Specification")[1].split("##")[0]
    assert "`sum_with_cap`" in page  # the bundle methodType for CLN_AFF lines
    assert "`affected-observation-assessment`" in page  # the registry pattern


def test_cln_aff_leaves_out_rule_text(nodes, tmp_path):
    page = render_code_page("CLN_AFF", _ctx(nodes, tmp_path))
    assert "unless" not in page  # the POP_FRQ gate example restates a rule
    assert "vcep" not in page.lower()


def test_nul_inf_minted_row(nodes, tmp_path):
    page = render_code_page("NUL_INF", _ctx(nodes, tmp_path))
    row = next(line for line in page.splitlines() if 'id="NUL_INF_PLP"' in line)
    assert "*not in registry*" in row
    assert "Informative P/LP variant" in row


def test_mis_has_no_practice_example(nodes, tmp_path):
    page = render_code_page("MIS", _ctx(nodes, tmp_path))
    assert '!!! note "No practice example yet"' in page
    assert "## Children" in page
    assert "## Data items" not in page


def test_pfd_shows_its_own_data_item(nodes, tmp_path):
    """PFD is a combining code that reads variantConsequence on its own line."""
    page = render_code_page("PFD", _ctx(nodes, tmp_path))
    assert "## Children" in page and "## Data items" in page
    assert page.index("## Children") < page.index("## Data items")
    assert "its own `variantConsequence` `DataItem`" in page
    assert "`variantConsequence.entryWorkflows` | router |" in page
    assert "`variantConsequence.nmdPredicted` | gate |" in page
    assert "variantConsequence" in linked_blocks(_ctx(nodes, tmp_path, bundles={}))["data-items"]


def test_unpublished(nodes, tmp_path):
    page = render_code_page("CLN_AFF", _ctx(nodes, tmp_path, bundles={}))
    assert "Practice examples not yet published" in page
    assert "tiny" not in page
    assert "practice variant" not in page.split("## What it means")[0]
    assert "No practice example yet" not in page


def test_provisional_marker(nodes, tmp_path):
    page = render_code_page("NUL_PRD_EXON_REL", _ctx(nodes, tmp_path))
    assert '!!! info "Provisional"' in page
    assert "Provisional" not in render_code_page("NUL", _ctx(nodes, tmp_path))
    # combination caps: every bundle carries their lines (2026-12-03)
    assert "Provisional" not in render_code_page("NUL_PRD_FXN", _ctx(nodes, tmp_path))


def test_rules_link_only_when_the_page_exists(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path)
    assert "## Rules as documented" not in render_code_page("CLN_AFF", ctx)
    rules = tmp_path / "docs" / "reference" / "rules"
    rules.mkdir(parents=True)
    (rules / "cln.md").write_text("# CLN\n")
    page = render_code_page("CLN_AFF", ctx)
    assert "](../../reference/rules/cln.md)" in page
    assert "## Rules as documented" not in render_code_page("NUL", ctx)
    (rules / "pfd.md").write_text("# PFD\n")
    assert "](../../reference/rules/pfd.md)" in render_code_page("NUL_PRD_EXON_REL", ctx)
    assert "## Rules as documented" not in render_code_page("HOD", ctx)


def test_outcomes_counted(nodes, tmp_path):
    page = render_code_page("LOC_PHE", _ctx(nodes, tmp_path))
    section = page.split("## Outcomes without a score")[1].split("\n## ")[0]
    assert "ND 1" in section


def _find_line(bundles: dict, code: str) -> dict:
    stack = [next(iter(bundles["tiny"]["classification"].values()))]
    while stack:
        line = stack.pop()
        if line["specifiedBy"]["name"] == code:
            return line
        stack += [
            i
            for i in line.get("hasEvidenceLines", line.get("hasEvidenceItems", []))
            if i.get("type") == "EvidenceLine"
        ]
    raise KeyError(code)


def _add_line(bundles: dict, parent: str, code: str, description: str, items: list) -> None:
    _find_line(bundles, parent)["hasEvidenceItems"].append(
        {
            "type": "EvidenceLine",
            "name": f"{code}(1.0)",
            "specifiedBy": {
                "type": "Method",
                "id": f"svcv4:{code}:4.0",
                "name": code,
                "description": description,
                "methodType": "value_by_path",
            },
            "directionOfEvidenceProvided": "supports",
            "scoreOfEvidenceProvided": 1.0,
            "hasEvidenceItems": items,
        }
    )


def _data_item(name: str = "proteinConsequencePrediction") -> dict:
    return {
        "type": "DataItem",
        "name": name,
        "value": {
            "predictedConsequence": "NMD",
            "sourceRecords": ["#/evidence/svcv4.record:TINY.proband-1"],
        },
    }


def _with_minted_page(bundles: dict) -> dict:
    """Add a NUL_PRD_INIT line beneath the combining NUL_PRD line."""
    out = copy.deepcopy(bundles)
    _add_line(out, "NUL_PRD", "NUL_PRD_INIT", "Initial null prediction", [_data_item()])
    return out


def _with_minted_chains(bundles: dict) -> dict:
    """Page-minted codes beneath page-minted codes, under NUL_PRD and under CLN."""
    out = _with_minted_page(bundles)
    _add_line(out, "NUL_PRD_INIT", "NUL_PRD_INIT_SUB", "A nested minted line", [_data_item()])
    _add_line(out, "CLN", "CLN_MINT", "A minted CLN line", [])
    _add_line(out, "CLN_MINT", "CLN_MINT_SUB", "A nested minted CLN line", [_data_item()])
    return out


def test_minted_code_with_its_own_page(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path, bundles=_with_minted_page(load_bundles(ROOT)))
    assert minted_page_codes(ctx) == ["NUL_PRD_INIT"]
    page = render_code_page("NUL_PRD_INIT", ctx)
    assert "**Method id:** `svcv4:NUL_PRD_INIT:4.0`" in page
    assert "# `NUL_PRD_INIT` — Initial null prediction" in page
    assert '!!! warning "Not in registry"' in page
    assert "[`NUL_PRD`](../../explore/codes/NUL_PRD.md)" in page  # breadcrumb and parent
    assert "`value_by_path`" in page
    assert "tiny.md#line-SVCV4.PFD.NUL.NUL_PRD_FXN.NUL_PRD.NUL_PRD_INIT" in page
    assert "proteinConsequencePrediction" in page
    assert "../../explore/blocks/records/CaseObservation.md" in page
    # the parent's page lists it as a child
    parent = render_code_page("NUL_PRD", ctx)
    assert "[`NUL_PRD_INIT`](../../explore/codes/NUL_PRD_INIT.md)" in parent


def test_every_page_code_renders(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path)
    for code in nodes.page_codes():
        page = render_code_page(code, ctx)
        assert f"**Method id:** `svcv4:{code}:4.0`" in page
        assert render_code_page(code, ctx) == page  # deterministic


def test_line_shape_uses_registry_cells_only(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path)
    nul_inf = render_code_page("NUL_INF", ctx).split("## Line shape")[1].split("## ")[0]
    assert "holds `DataItem`s" in nul_inf
    assert "also hold child lines for `NUL_INF_PLP`" in nul_inf
    assert "svcv4:NUL_INF_PLP:4.0" not in nul_inf  # not in the JSON skeleton
    cln_aff = render_code_page("CLN_AFF", ctx).split("## Line shape")[1].split("## ")[0]
    assert '"id": "svcv4:CLN_AFF_MONO_SPEC_THOR:4.0"' in cln_aff
    assert '"<number>"' in cln_aff
    assert '"name": "CLN_AFF_MONO_SPEC_THOR(<number>)"' in cln_aff


def test_read_by_counts_many_cells(nodes, tmp_path):
    page = render_code_page("CLN_AFF", _ctx(nodes, tmp_path))
    row = next(x for x in page.splitlines() if "`affectedCaseObservation.case`" in x)
    assert row.endswith("| 20 cells |")


_LINK = re.compile(r"\]\((?!https?:|#)([^)#]+)(?:#[^)]*)?\)")
_BLOCK = re.compile(r"^explore/blocks/(data-items|records|concepts)/([^/]+)\.md$")


@pytest.mark.parametrize("published", [True, False])
@pytest.mark.parametrize("augment", [False, True])
def test_every_link_targets_a_generated_page(nodes, tmp_path, published, augment):
    bundles = load_bundles(ROOT) if published else {}
    if augment and published:
        bundles = _with_minted_chains(bundles)
    ctx = _ctx(nodes, tmp_path, bundles=bundles)
    codes = set(nodes.page_codes()) | set(minted_page_codes(ctx))
    blocks = linked_blocks(ctx)
    found: dict[str, set[str]] = {"data-items": set(), "records": set(), "concepts": set()}
    base = PurePosixPath("explore/codes")
    for code in sorted(codes):
        for target in _LINK.findall(render_code_page(code, ctx)):
            rel = PurePosixPath(posixpath.normpath(base / target)).as_posix()
            if rel.startswith("explore/codes/"):
                assert rel.removeprefix("explore/codes/").removesuffix(".md") in codes, (code, rel)
            elif m := _BLOCK.match(rel):
                assert m[2] in blocks[m[1]], (code, rel)
                found[m[1]].add(m[2])
            elif rel.startswith("reference/rules/"):
                assert (ctx.docs_dir / rel).is_file(), (code, rel)
            else:
                assert published and rel == "examples/practice-variant-set/tiny.md", (code, rel)
    assert found == blocks


def test_unknown_code_in_a_path_is_plain_text(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path)
    page = render_code_page("NUL_PRD_EXON_REL", ctx)
    assert "score on the `NUL_PRD_INIT` line" in page  # no page is written for it
    assert "NUL_PRD_INIT.md" not in page


def test_linked_blocks(nodes, tmp_path):
    blocks = linked_blocks(_ctx(nodes, tmp_path))
    assert "affectedCaseObservation" in blocks["data-items"]
    assert "CaseObservation" in blocks["records"]
    assert "molecularMechanismRecord" in blocks["records"]  # from an evidence: path
    unpublished = linked_blocks(_ctx(nodes, tmp_path, bundles={}))
    assert "CaseObservation" not in unpublished["records"]
    assert "molecularMechanismRecord" in unpublished["records"]


def test_minted_chain_breadcrumb_and_rules(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path, bundles=_with_minted_chains(load_bundles(ROOT)))
    assert minted_page_codes(ctx) == [
        "CLN_MINT",
        "CLN_MINT_SUB",
        "NUL_PRD_INIT",
        "NUL_PRD_INIT_SUB",
    ]
    page = render_code_page("NUL_PRD_INIT_SUB", ctx)
    crumbs = next(x for x in page.splitlines() if x.startswith("[`SVCV4`]"))
    assert crumbs.endswith(
        "[`NUL_PRD`](../../explore/codes/NUL_PRD.md) › "
        "[`NUL_PRD_INIT`](../../explore/codes/NUL_PRD_INIT.md) › `NUL_PRD_INIT_SUB`"
    )
    rules = tmp_path / "docs" / "reference" / "rules"
    rules.mkdir(parents=True)
    (rules / "cln.md").write_text("# CLN\n")
    page = render_code_page("CLN_MINT_SUB", ctx)
    assert "[`CLN`](../../explore/codes/CLN.md) › [`CLN_MINT`]" in page
    assert "](../../reference/rules/cln.md)" in page


def test_repeat_cell_lines_get_distinct_link_text(nodes, tmp_path):
    bundles = copy.deepcopy(load_bundles(ROOT))
    cln_aff = _find_line(bundles, "CLN_AFF")
    cln_aff["hasEvidenceItems"].append(copy.deepcopy(cln_aff["hasEvidenceItems"][0]))
    page = render_code_page("CLN_AFF", _ctx(nodes, tmp_path, bundles=bundles))
    row = next(x for x in page.splitlines() if 'id="CLN_AFF_MONO_SPEC_THOR"' in x)
    assert "[TINY TESTG c.1A&gt;G](" in row and "[TINY TESTG c.1A&gt;G (2)](" in row
    assert row.count("CLN_AFF_MONO_SPEC_THOR-2)") == 1


def test_no_registry_example_is_hidden(nodes):
    hidden = sorted(
        {
            (code, di["key"], di["example"])
            for code in nodes.all_codes()
            for di in nodes.node(code).get("dataItems", [])
            if hides_example(di.get("example"))
        }
    )
    for row in hidden:
        print(row)
    assert hidden == []
