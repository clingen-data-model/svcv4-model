import copy
from pathlib import Path

import pytest

from svcv4_model.explorer.build import Context
from svcv4_model.explorer.bundles import load_bundles
from svcv4_model.explorer.pages.code_page import render_code_page
from svcv4_model.explorer.pages.codes import minted_page_codes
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
    assert "TINY TESTG c.1A>G" in page  # the title from notes.md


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


def test_unpublished(nodes, tmp_path):
    page = render_code_page("CLN_AFF", _ctx(nodes, tmp_path, bundles={}))
    assert "Practice examples not yet published" in page
    assert "tiny" not in page
    assert "practice variant" not in page.split("## What it means")[0]
    assert "No practice example yet" not in page


def test_provisional_marker(nodes, tmp_path):
    page = render_code_page("NUL_PRD_FXN", _ctx(nodes, tmp_path))
    assert '!!! info "Provisional"' in page
    assert "Provisional" not in render_code_page("NUL", _ctx(nodes, tmp_path))


def test_rules_link_only_when_the_page_exists(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path)
    assert "## Rules as documented" not in render_code_page("CLN_AFF", ctx)
    rules = tmp_path / "docs" / "reference" / "rules"
    rules.mkdir(parents=True)
    (rules / "cln.md").write_text("# CLN\n")
    page = render_code_page("CLN_AFF", ctx)
    assert "](../../reference/rules/cln.md)" in page
    assert "## Rules as documented" not in render_code_page("NUL", ctx)


def test_outcomes_counted(nodes, tmp_path):
    page = render_code_page("LOC_PHE", _ctx(nodes, tmp_path))
    section = page.split("## Outcomes without a score")[1].split("\n## ")[0]
    assert "ND 1" in section


def _with_minted_page(bundles: dict) -> dict:
    """Add a NUL_PRD_INIT line beneath the combining NUL_PRD line."""
    out = copy.deepcopy(bundles)
    stack = [next(iter(out["tiny"]["classification"].values()))]
    while stack:
        line = stack.pop()
        if line["specifiedBy"]["name"] == "NUL_PRD":
            break
        stack += [
            i
            for i in line.get("hasEvidenceLines", line.get("hasEvidenceItems", []))
            if i.get("type") == "EvidenceLine"
        ]
    line["hasEvidenceItems"].append(
        {
            "type": "EvidenceLine",
            "specifiedBy": {
                "type": "Method",
                "id": "svcv4:NUL_PRD_INIT:4.0",
                "name": "NUL_PRD_INIT",
                "description": "Initial null prediction",
                "methodType": "value_by_path",
            },
            "directionOfEvidenceProvided": "supports",
            "scoreOfEvidenceProvided": 1.0,
            "hasEvidenceItems": [
                {
                    "type": "DataItem",
                    "name": "proteinConsequencePrediction",
                    "value": {
                        "predictedConsequence": "NMD",
                        "sourceRecords": ["#/evidence/svcv4.record:TINY.proband-1"],
                    },
                }
            ],
        }
    )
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
    assert "holds `DataItem`s" in nul_inf and "NUL_INF_PLP" not in nul_inf
    cln_aff = render_code_page("CLN_AFF", ctx).split("## Line shape")[1].split("## ")[0]
    assert '"id": "svcv4:CLN_AFF_MONO_SPEC_THOR:4.0"' in cln_aff
    assert '"<number>"' in cln_aff


def test_read_by_counts_many_cells(nodes, tmp_path):
    page = render_code_page("CLN_AFF", _ctx(nodes, tmp_path))
    row = next(x for x in page.splitlines() if "`affectedCaseObservation.case`" in x)
    assert row.endswith("| 20 cells |")
