"""Tests for the assessment registry: patterns, rulesets, hierarchy, specialization."""

from __future__ import annotations

import pytest

from svcv4_model import (
    ASSESSMENT_TYPES,
    MASTER_NAMESPACE,
    MASTER_VERSION,
    RULESETS,
    SPECIFICATIONS,
    Method,
    Ruleset,
    Specification,
    Statement,
    children,
    make_ruleset_id,
    parse_ruleset_id,
    register_specification,
    resolve,
    roots,
    ruleset,
)


def test_every_ruleset_references_a_known_pattern() -> None:
    for r in RULESETS.values():
        assert r.method_type in ASSESSMENT_TYPES


def test_every_ruleset_parent_resolves() -> None:
    """Master parents are registered; a derived node's parent may be a lazy copy."""
    for r in RULESETS.values():
        if r.parent is not None:
            assert resolve(r.parent).code


def test_svcv4_method_composes_hod_and_prd() -> None:
    assert {r.code for r in roots()} == {"SVCV4"}
    assert {c.code for c in children("aacc-svc:SVCV4:4.0")} == {"HOD", "PFD"}
    assert {c.code for c in children("aacc-svc:HOD:4.0")} == {"POP", "CLN", "LOC"}
    assert {c.code for c in children("aacc-svc:PFD:4.0")} == {"PFD_ROUTER"}
    assert {c.code for c in children("aacc-svc:PFD_ROUTER:4.0")} == {"MIS", "NUL", "CDS", "SPL"}


def test_id_round_trips() -> None:
    rid = make_ruleset_id("vcep-cm-svc", "MIS_PRD_INIT_INSILICO", "1.0")
    assert rid == "vcep-cm-svc:MIS_PRD_INIT_INSILICO:1.0"
    assert parse_ruleset_id(rid) == ("vcep-cm-svc", "MIS_PRD_INIT_INSILICO", "1.0")


def test_master_ids_default_to_aacc_svc_4_0() -> None:
    assert make_ruleset_id(MASTER_NAMESPACE, "POP_FRQ") == "aacc-svc:POP_FRQ:4.0"
    assert MASTER_NAMESPACE == "aacc-svc" and MASTER_VERSION == "4.0"


@pytest.mark.parametrize(
    "namespace",
    [
        "svc",
        "svcv4",
        "hl-svcv4",
        "svc-gene-MYH7",
        "VCEP-hl-svc",
        "vcep_hl_svc",
        "svc-hl",
        "-svc",
        "vcep--hl-svc",
        "aacc-hl-svc",  # the aacc- prefix is reserved for the master
    ],
)
def test_bad_namespace_is_rejected(namespace: str) -> None:
    with pytest.raises(ValueError):
        parse_ruleset_id(f"{namespace}:POP:1.0")


def test_master_namespace_cannot_be_a_derived_one() -> None:
    with pytest.raises(ValueError):
        Specification(namespace="aacc-svc", version="1.0", base="aacc-svc:4.0")


# --------------------------------------------------------------------------- #
# specifications: the master release and derived releases (two levels at most)
# --------------------------------------------------------------------------- #


def test_master_specification_is_registered() -> None:
    master = SPECIFICATIONS["aacc-svc:4.0"]
    assert master.namespace == "aacc-svc" and master.version == "4.0"
    assert master.base is None


def test_derived_version_is_independent_of_the_master() -> None:
    """A derived release keeps its own version (1.0) and pins one master release (4.0)."""
    cm = SPECIFICATIONS["vcep-cm-svc:1.0"]
    assert cm.version == "1.0" and cm.base == "aacc-svc:4.0"


def test_derived_specification_requires_a_base() -> None:
    with pytest.raises(ValueError):
        Specification(namespace="vcep-hl-svc", version="1.0")


def test_master_specification_cannot_have_a_base() -> None:
    with pytest.raises(ValueError):
        Specification(namespace="aacc-svc", version="2.0", base="aacc-svc:4.0")


def test_third_level_derivation_is_rejected() -> None:
    """A derived specification may only be based on a master (aacc-svc) release."""
    with pytest.raises(ValueError):
        Specification(namespace="vcep-hl-svc", version="1.0", base="vcep-cm-svc:1.0")
    assert "vcep-hl-svc:1.0" not in SPECIFICATIONS


def test_base_must_be_a_registered_master_release() -> None:
    with pytest.raises(ValueError):
        register_specification("vcep-hl-svc", "1.0", base="aacc-svc:9.9")
    assert "vcep-hl-svc:1.0" not in SPECIFICATIONS


@pytest.fixture
def hl_spec():
    """A throwaway derived spec that drops the POP subtree; removed after the test."""
    spec = register_specification("test-hl-svc", "1.0", base="aacc-svc:4.0", removed_codes=["POP"])
    yield spec
    for rid in [k for k in RULESETS if k.startswith("test-hl-svc:")]:
        del RULESETS[rid]
    del SPECIFICATIONS[spec.id]


def test_unchanged_codes_resolve_as_lazy_copies(hl_spec) -> None:
    master = resolve("aacc-svc:CLN_AFF:4.0")
    copy = resolve("test-hl-svc:CLN_AFF:1.0")
    assert copy.id == "test-hl-svc:CLN_AFF:1.0"
    assert copy.namespace == "test-hl-svc" and copy.version == "1.0"
    assert copy.method_type == master.method_type and copy.params == master.params
    assert copy.parent == "test-hl-svc:CLN:1.0"  # its place in the tree, re-namespaced


def test_removed_codes_and_their_subtrees_do_not_resolve(hl_spec) -> None:
    for code in ("POP", "POP_FRQ", "POP_HMZ"):
        with pytest.raises(KeyError):
            resolve(f"test-hl-svc:{code}:1.0")
    assert {c.code for c in children("test-hl-svc:HOD:1.0")} == {"CLN", "LOC"}


def test_derived_roots_mirror_the_master(hl_spec) -> None:
    assert [r.id for r in roots("test-hl-svc", "1.0")] == ["test-hl-svc:SVCV4:1.0"]


def test_an_override_keeps_the_master_method_type(hl_spec) -> None:
    with pytest.raises(ValueError, match="must keep the master method_type"):
        ruleset("CLN_AFF", "x", "band-selection-assessment", namespace="test-hl-svc", version="1.0")


def test_a_removed_code_cannot_be_overridden(hl_spec) -> None:
    with pytest.raises(ValueError, match="cannot be overridden"):
        ruleset(
            "POP_FRQ",
            "x",
            "population-frequency-assessment",
            namespace="test-hl-svc",
            version="1.0",
        )


def test_derived_rulesets_need_an_explicit_version() -> None:
    """A derived release's version is its own — it never defaults to the master's 4.0."""
    with pytest.raises(ValueError, match="explicit version"):
        ruleset("POP_FRQ", "x", "population-frequency-assessment", namespace="vcep-cm-svc")


def test_rulesets_need_a_registered_specification() -> None:
    with pytest.raises(ValueError, match="is not registered"):
        ruleset(
            "POP_FRQ", "x", "population-frequency-assessment", namespace="nope-svc", version="1.0"
        )


def test_an_unknown_code_in_a_derived_namespace_does_not_resolve(hl_spec) -> None:
    with pytest.raises(KeyError):
        resolve("test-hl-svc:NOT_A_CODE:1.0")


def test_a_pattern_is_reused_across_distinct_rulesets() -> None:
    """methodType (pattern) recurs; ruleset ids do not."""
    mis_er = resolve("aacc-svc:MIS_PRD_EXON_REL:4.0")
    nul_er = resolve("aacc-svc:NUL_PRD_EXON_REL:4.0")
    assert mis_er.method_type == nul_er.method_type == "exon-relevance-assessment"
    assert mis_er.id != nul_er.id
    # same pattern, different config: missense configures no mechanism type;
    # the null family configures a "LOF" mechanism-classification type
    assert mis_er.params["mechanism_bands"] == []
    assert [b["mechanism_type"] for b in nul_er.params["mechanism_bands"]] == ["LOF"]


def test_hierarchy_is_navigable() -> None:
    mis_prd = "aacc-svc:MIS_PRD:4.0"
    kids = {c.code for c in children(mis_prd)}
    assert kids == {"MIS_PRD_INIT_INSILICO", "MIS_PRD_EXON_REL"}
    assert resolve(mis_prd).parent == "aacc-svc:MIS_PRD_FXN:4.0"


def test_insilico_subcode_is_tool_agnostic() -> None:
    """The predictor tool lives in params, not the code."""
    r = resolve("aacc-svc:MIS_PRD_INIT_INSILICO:4.0")
    assert "REVEL" not in r.code
    assert r.method_type == "insilico-predictor-assessment"
    assert "REVEL" in r.params["selectable_tools"]


def test_prd_init_spectra_are_or_siblings() -> None:
    """NUL predictive-init offers the OR-selected impact spectra + exon-relevance."""
    kids = {c.code for c in children("aacc-svc:NUL_PRD:4.0")}
    assert kids == {
        "NUL_PRD_INIT_PROT_IMP",
        "NUL_PRD_INIT_ALT_START_IMP",
        "NUL_PRD_INIT_ALT_START_FXN",
        "NUL_PRD_INIT_MECH_IMP",
        "NUL_PRD_EXON_REL",
    }


def test_specialization_overrides_one_node_by_id() -> None:
    base = resolve("aacc-svc:MIS_PRD_INIT_INSILICO:4.0")
    spec = resolve("vcep-cm-svc:MIS_PRD_INIT_INSILICO:1.0")
    assert base.method_type == spec.method_type  # same pattern
    assert base.id != spec.id and base.namespace != spec.namespace  # distinct ruleset id
    assert spec.params["selected_tool"] == "REVEL"
    # the override keeps its place in the tree, inside its own namespace
    assert spec.parent == "vcep-cm-svc:MIS_PRD:1.0"
    kids = {c.code: c for c in children("vcep-cm-svc:MIS_PRD:1.0")}
    assert set(kids) == {"MIS_PRD_INIT_INSILICO", "MIS_PRD_EXON_REL"}
    assert kids["MIS_PRD_INIT_INSILICO"] is spec  # the override, not the master copy


def test_bad_id_is_rejected() -> None:
    with pytest.raises(ValueError):
        Ruleset(
            id="not-valid",
            code="POP",
            label="x",
            method_type="population-observation-assessment",
            namespace="aacc-svc",
        )


def test_id_must_agree_with_its_fields() -> None:
    with pytest.raises(ValueError):
        Ruleset(
            id="aacc-svc:POP:4.0",
            code="POP_FRQ",
            label="x",
            method_type="population-observation-assessment",
            namespace="aacc-svc",
        )


def test_two_statements_same_methodtype_different_specifiedby() -> None:
    """A ruleset drives specifiedBy: same methodType, distinct code-based id."""
    base_id = "aacc-svc:MIS_PRD_INIT_INSILICO:4.0"
    spec_id = "vcep-cm-svc:MIS_PRD_INIT_INSILICO:1.0"
    mt = resolve(base_id).method_type
    base = Statement(
        code="MIS_PRD_INIT_INSILICO",
        score=3.0,
        direction="supports",
        specified_by=Method(code="aacc-svc:MIS_PRD_INIT_INSILICO", id=base_id, method_type=mt),
    )
    spec = Statement(
        code="MIS_PRD_INIT_INSILICO",
        score=4.0,
        direction="supports",
        specified_by=Method(code="aacc-svc:MIS_PRD_INIT_INSILICO", id=spec_id, method_type=mt),
    )
    assert base.specified_by.method_type == spec.specified_by.method_type == mt
    assert base.specified_by.id != spec.specified_by.id
    assert resolve(base.specified_by.id).namespace == "aacc-svc"
    assert resolve(spec.specified_by.id).namespace == "vcep-cm-svc"


def test_hod_count_grouping_cells() -> None:
    """HOD codes group similar cases into cells (n x per-case) under the code."""
    mono = {c.code for c in children("aacc-svc:CLN_AFF_MONO:4.0")}
    assert "CLN_AFF_MONO_CONS_THOR" in mono
    assert resolve("aacc-svc:CLN_AFF_MONO_CONS_THOR:4.0").method_type == (
        "case-count-grouping-assessment"
    )
    assert {c.code for c in children("aacc-svc:POP_HMZ:4.0")} == {"POP_HMZ_DOM", "POP_HMZ_OTH"}


def test_pfd_router_selects_family_from_consequence() -> None:
    """The PFD variant-impact router carries the consequence→family route map."""
    from svcv4_model.assessment import ASSESSMENT_TYPES
    from svcv4_model.inputs import VBC, MolecularConsequence

    r = resolve("aacc-svc:PFD_ROUTER:4.0")
    pat = ASSESSMENT_TYPES[r.method_type]
    assert pat.group == "router" and pat.output_kind == "route"
    assert [di.role for di in pat.data_items] == ["router"]

    route = r.params["route_map"]
    assert route["MISSENSE"] == ["MIS"]  # unambiguous
    assert route["SPLICE"] == ["SPL"]
    assert route["INFRAME_INDEL"] == ["CDS"]
    assert set(route["FRAMESHIFT"]) == {"NUL", "CDS"}  # resolved by a within-workflow branch

    # every routed family is a real child of the router
    router_kids = {c.code for c in children("aacc-svc:PFD_ROUTER:4.0")}
    for fams in route.values():
        assert set(fams) <= router_kids

    # the VBC carries the routing evidence
    vbc = VBC(variation={}, molecular_consequence=MolecularConsequence.MISSENSE)
    assert vbc.molecular_consequence == "MISSENSE"
    assert route[vbc.molecular_consequence] == ["MIS"]
