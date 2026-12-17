"""Registry data items carry a path into the bundle structure (spec §4.3, Q7)."""

from __future__ import annotations

import re

import pytest

from svcv4_model import (
    ASSESSMENT_TYPES,
    RULESETS,
    SPECIFICATIONS,
    children,
    node_data_items,
    register_specification,
    resolve,
    ruleset,
)
from svcv4_model.assessment import DataItemSpec

PATH = re.compile(
    r"^(\w+\.\w+(\.\w+)?|proposition\.\w+|line:(\*_PRD_INIT|[A-Z][A-Z0-9_]*)\.score|evidence:\w+\.\w+(\.\w+)?)$"
)

DATA_ITEMS = [
    (method_type, di)
    for method_type, pattern in ASSESSMENT_TYPES.items()
    for di in pattern.data_items
]

#: Every (node, data item) pair: the path each code actually reads.
EFFECTIVE = [(rs.code, di.key, di.path) for rs in RULESETS.values() for di in node_data_items(rs)]


def test_registry_has_data_items():
    assert DATA_ITEMS


@pytest.mark.parametrize(
    ("method_type", "di"), DATA_ITEMS, ids=[f"{m}:{d.key}" for m, d in DATA_ITEMS]
)
def test_every_data_item_has_a_bundle_path(method_type: str, di: DataItemSpec):
    assert di.path, f"{method_type}: {di.key} has no path"
    assert PATH.match(di.path), f"{method_type}: {di.key} path {di.path!r} has no known form"


@pytest.mark.parametrize(
    ("code", "key", "path"), EFFECTIVE, ids=[f"{c}:{k}" for c, k, _ in EFFECTIVE]
)
def test_every_effective_path_has_a_known_form(code: str, key: str, path: str | None):
    assert path, f"{code}: {key} has no path"
    assert PATH.match(path), f"{code}: {key} path {path!r} has no known form"


def test_path_defaults_to_none():
    assert DataItemSpec(key="x", role="input").path is None


def test_cln_aff_paths_follow_the_spec_example():
    # the gates stay on CLN_AFF; the phenotype specificity is read by its cells (Q4)
    paths = {
        di.key: di.path for di in ASSESSMENT_TYPES["affected-observation-assessment"].data_items
    }
    assert paths == {
        "moi": "proposition.modeOfInheritanceQualifier",
        "pop_frq_points": "line:POP_FRQ.score",
        "exon_relevance": "transcriptRelevance.exonRelevanceTier",
    }
    assert _effective("CLN_AFF_BIAL_EXCL_HOM")["case_group"] == (
        "affectedCaseObservation.phenotypeSpecificity"
    )


#: The paths each counting code listed before it became a rollup (Q4, 2026-12-03).
COUNTING_CODE_PATHS = {
    "CLN_AFF": {
        "affectedCaseObservation.phenotypeSpecificity",
        "proposition.modeOfInheritanceQualifier",
        "line:POP_FRQ.score",
    },
    "CLN_UAF": {
        "unaffectedIndividualObservation.ageMatchedPenetrance",
        "unaffectedIndividualObservation.zygosity",
    },
    "CLN_ALT": {
        "alternativeCauseObservation.phenotypeSeverity",
        "alternativeCauseObservation.alternativeVariant",
    },
    "CLN_DNV": {
        "deNovoCaseObservation.parentageConfirmed",
        "deNovoCaseObservation.phenotypeSpecificity",
    },
    "LOC_SEG": {
        "segregationObservation.relative",
        "segregationObservation.case",
        "proposition.modeOfInheritanceQualifier",
        "segregationObservation.affectedStatus",
    },
}


def _cells(rid: str) -> list:
    return [c for k in children(rid) for c in (_cells(k.id) or [k])]


@pytest.mark.parametrize("code", sorted(COUNTING_CODE_PATHS))
def test_counting_code_paths_are_still_declared(code: str):
    """Each path is still read: a gate by the counting code, an input by every cell."""
    node = RULESETS[f"svcv4:{code}:4.0"]
    own = {di.path for di in node_data_items(node)}
    for cell in _cells(node.id):
        read = own | {di.path for di in node_data_items(cell)}
        assert COUNTING_CODE_PATHS[code] <= read, (cell.code, COUNTING_CODE_PATHS[code] - read)


def test_node_data_items_add_to_the_pattern():
    keys = [di.key for di in node_data_items(RULESETS["svcv4:CLN_UAF_DOM_LOW:4.0"])]
    assert keys == ["case_group", "count", "vbc_zygosity", "second_allele"]
    with pytest.raises(ValueError, match="data items repeat a key"):
        ruleset(
            "TEST_DUP_ITEMS",
            "dup",
            "case-count-grouping-assessment",
            parent="CLN_UAF",
            data_items=[DataItemSpec(key="count", role="input", path="x.y")],
        )
    assert "svcv4:TEST_DUP_ITEMS:4.0" not in RULESETS


def _effective(code: str) -> dict[str, str | None]:
    return {di.key: di.path for di in node_data_items(RULESETS[f"svcv4:{code}:4.0"])}


def test_shared_prd_steps_read_the_initial_points_beside_them():
    for code in ("PRD_MECH_EXON_REL", "PRD_EXON_REL", "PRD_MECH"):
        assert _effective(code)["initial_points"] == "line:*_PRD_INIT.score"


def test_override_replaces_the_pattern_default():
    assert _effective("CLN_DNV_SPEC_CONF")["count"] == "deNovoCaseObservation.case"


def test_no_override_keeps_the_pattern_default():
    assert _effective("CLN_AFF_MONO_SPEC_EXCL")["count"] == "affectedCaseObservation.case"


def test_leaves_without_subcodes_read_their_own_paths():
    # POP_FRQ, POP_HMZ and LOC_PHE are plain leaves; their bands are rules, not codes
    assert _effective("POP_FRQ")["faf"] == "alleleFrequency.faf"
    assert _effective("POP_HMZ")["homozygote_count"] == "homozygoteTally.count"
    assert _effective("POP_HMZ")["moi"] == "proposition.modeOfInheritanceQualifier"
    assert _effective("LOC_PHE")["testing.diagnostic_yield_for_phenotypes"] == (
        "locusPhenotypeSpecificity.diagnosticYieldBand"
    )


def test_paths_must_name_a_data_item_of_the_pattern():
    with pytest.raises(ValueError, match="paths for keys its pattern does not have"):
        ruleset(
            "TEST_BAD_PATHS",
            "bad",
            "population-frequency-assessment",
            parent="POP",
            paths={"no_such_key": "alleleFrequency.faf"},
        )
    assert "svcv4:TEST_BAD_PATHS:4.0" not in RULESETS


@pytest.fixture
def derived():
    """A throwaway derived spec; removed after the test."""
    spec = register_specification("test-paths-svcv4", "1.0", base="svcv4:4.0")
    yield spec
    for rid in [k for k in RULESETS if k.startswith("test-paths-svcv4:")]:
        del RULESETS[rid]
    del SPECIFICATIONS[spec.id]


def test_derived_copies_keep_the_master_paths(derived) -> None:
    master = resolve("svcv4:PRD_MECH_EXON_REL:4.0")
    assert resolve("test-paths-svcv4:PRD_MECH_EXON_REL:1.0").paths == master.paths
    override = ruleset(
        "PRD_MECH_EXON_REL",
        "x",
        "exon-relevance-assessment",
        namespace="test-paths-svcv4",
        version="1.0",
    )
    assert override.paths == master.paths


def test_derived_copies_keep_the_master_data_items(derived) -> None:
    master = resolve("svcv4:CLN_DNV_SPEC_CONF:4.0")
    assert master.data_items
    override = ruleset(
        "CLN_DNV_SPEC_CONF",
        "x",
        "case-count-grouping-assessment",
        namespace="test-paths-svcv4",
        version="1.0",
    )
    assert override.data_items == master.data_items


#: Master nodes whose descriptions carry numbers: the long ones that predate the one-line
#: descriptions (Q8), and CLN and CLN_CCS, which state a threshold and a table.
LONG_DESCRIPTIONS = frozenset(
    {
        "MIS_PRD_INIT",
        "PRD_EXON_REL",
        "MIS_INF",
        "NUL_INF",
        "CDS_INF",
        "SPL_INF",
        "CLN",
        "CLN_CCS",
        # the SM 17 eligibility rules and caps, as the other INF codes state theirs
        "REG_INF",
        "NCG_INF",
        "PFD",
        "REG_PRD_INIT",
        "NCG_PRD_INIT",
    }
)
MASTER = [rs for rs in RULESETS.values() if rs.namespace == "svcv4"]


@pytest.mark.parametrize("rs", MASTER, ids=[rs.code for rs in MASTER])
def test_every_master_ruleset_has_a_description(rs) -> None:
    assert rs.description and rs.description.strip(), f"{rs.code} has no description"


@pytest.mark.parametrize(
    "rs",
    [rs for rs in MASTER if rs.code not in LONG_DESCRIPTIONS],
    ids=[rs.code for rs in MASTER if rs.code not in LONG_DESCRIPTIONS],
)
def test_one_line_descriptions_state_no_numbers(rs) -> None:
    # names what a code is; no points, thresholds, caps or multipliers (Q8)
    assert rs.description is not None
    text = rs.description.replace("SVCv4", "")  # the standard's name is the one allowed digit
    assert not re.search(r"\d", text), f"{rs.code}: {rs.description!r}"
    assert "\n" not in rs.description
    assert not re.search(r"speciali|namespace|override", rs.description, re.I)
