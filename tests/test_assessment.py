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
    node_data_items,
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
    assert {c.code for c in children("svcv4:SVCV4:4.0")} == {"HOD", "PFD"}
    assert {c.code for c in children("svcv4:HOD:4.0")} == {"POP", "CLN", "LOC"}
    assert {c.code for c in children("svcv4:PFD:4.0")} == {
        "MIS",
        "NUL",
        "CDS",
        "SPL",
        "REG",
        "NCG",
        "PRD_MECH_EXON_REL",
        "PRD_EXON_REL",
        "PRD_MECH",
    }


def test_id_round_trips() -> None:
    rid = make_ruleset_id("vcep-cm-svcv4", "MIS_PRD_INIT", "1.0")
    assert rid == "vcep-cm-svcv4:MIS_PRD_INIT:1.0"
    assert parse_ruleset_id(rid) == ("vcep-cm-svcv4", "MIS_PRD_INIT", "1.0")


def test_master_ids_default_to_svcv4_4_0() -> None:
    assert make_ruleset_id(MASTER_NAMESPACE, "POP_FRQ") == "svcv4:POP_FRQ:4.0"
    assert MASTER_NAMESPACE == "svcv4" and MASTER_VERSION == "4.0"


@pytest.mark.parametrize(
    "namespace",
    [
        "svc",
        "svc-gene-MYH7",
        "VCEP-hl-svcv4",
        "vcep_hl_svc",
        "svc-hl",
        "-svcv4",
        "vcep-hl-svc",  # the retired suffix
        "vcep--hl-svcv4",
    ],
)
def test_bad_namespace_is_rejected(namespace: str) -> None:
    with pytest.raises(ValueError):
        parse_ruleset_id(f"{namespace}:POP:1.0")


def test_master_namespace_cannot_be_a_derived_one() -> None:
    with pytest.raises(ValueError):
        Specification(namespace="svcv4", version="1.0", base="svcv4:4.0")


# --------------------------------------------------------------------------- #
# specifications: the master release and derived releases (two levels at most)
# --------------------------------------------------------------------------- #


def test_master_specification_is_registered() -> None:
    master = SPECIFICATIONS["svcv4:4.0"]
    assert master.namespace == "svcv4" and master.version == "4.0"
    assert master.base is None


def test_derived_version_is_independent_of_the_master() -> None:
    """A derived release keeps its own version (1.0) and pins one master release (4.0)."""
    cm = SPECIFICATIONS["vcep-cm-svcv4:1.0"]
    assert cm.version == "1.0" and cm.base == "svcv4:4.0"


def test_derived_specification_requires_a_base() -> None:
    with pytest.raises(ValueError):
        Specification(namespace="vcep-hl-svcv4", version="1.0")


def test_master_specification_cannot_have_a_base() -> None:
    with pytest.raises(ValueError):
        Specification(namespace="svcv4", version="2.0", base="svcv4:4.0")


def test_third_level_derivation_is_rejected() -> None:
    """A derived specification may only be based on a master (svcv4) release."""
    with pytest.raises(ValueError):
        Specification(namespace="vcep-hl-svcv4", version="1.0", base="vcep-cm-svcv4:1.0")
    assert "vcep-hl-svcv4:1.0" not in SPECIFICATIONS


def test_base_must_be_a_registered_master_release() -> None:
    with pytest.raises(ValueError):
        register_specification("vcep-hl-svcv4", "1.0", base="svcv4:9.9")
    assert "vcep-hl-svcv4:1.0" not in SPECIFICATIONS


@pytest.fixture
def hl_spec():
    """A throwaway derived spec that drops the POP subtree; removed after the test."""
    spec = register_specification("test-hl-svcv4", "1.0", base="svcv4:4.0", removed_codes=["POP"])
    yield spec
    for rid in [k for k in RULESETS if k.startswith("test-hl-svcv4:")]:
        del RULESETS[rid]
    del SPECIFICATIONS[spec.id]


def test_unchanged_codes_resolve_as_lazy_copies(hl_spec) -> None:
    master = resolve("svcv4:CLN_AFF:4.0")
    copy = resolve("test-hl-svcv4:CLN_AFF:1.0")
    assert copy.id == "test-hl-svcv4:CLN_AFF:1.0"
    assert copy.namespace == "test-hl-svcv4" and copy.version == "1.0"
    assert copy.method_type == master.method_type and copy.params == master.params
    assert copy.parent == "test-hl-svcv4:CLN:1.0"  # its place in the tree, re-namespaced


def test_removed_codes_and_their_subtrees_do_not_resolve(hl_spec) -> None:
    for code in ("POP", "POP_FRQ", "POP_HMZ"):
        with pytest.raises(KeyError):
            resolve(f"test-hl-svcv4:{code}:1.0")
    assert {c.code for c in children("test-hl-svcv4:HOD:1.0")} == {"CLN", "LOC"}


def test_derived_roots_mirror_the_master(hl_spec) -> None:
    assert [r.id for r in roots("test-hl-svcv4", "1.0")] == ["test-hl-svcv4:SVCV4:1.0"]


def test_an_override_keeps_the_master_method_type(hl_spec) -> None:
    with pytest.raises(ValueError, match="must keep the master method_type"):
        ruleset(
            "CLN_AFF",
            "x",
            "case-count-grouping-assessment",
            namespace="test-hl-svcv4",
            version="1.0",
        )


def test_a_removed_code_cannot_be_overridden(hl_spec) -> None:
    with pytest.raises(ValueError, match="cannot be overridden"):
        ruleset(
            "POP_FRQ",
            "x",
            "population-frequency-assessment",
            namespace="test-hl-svcv4",
            version="1.0",
        )


def test_derived_rulesets_need_an_explicit_version() -> None:
    """A derived release's version is its own — it never defaults to the master's 4.0."""
    with pytest.raises(ValueError, match="explicit version"):
        ruleset("POP_FRQ", "x", "population-frequency-assessment", namespace="vcep-cm-svcv4")


def test_rulesets_need_a_registered_specification() -> None:
    with pytest.raises(ValueError, match="is not registered"):
        ruleset(
            "POP_FRQ", "x", "population-frequency-assessment", namespace="nope-svcv4", version="1.0"
        )


def test_an_unknown_code_in_a_derived_namespace_does_not_resolve(hl_spec) -> None:
    with pytest.raises(KeyError):
        resolve("test-hl-svcv4:NOT_A_CODE:1.0")


def test_a_pattern_is_reused_across_distinct_rulesets() -> None:
    """methodType (pattern) recurs; ruleset ids do not."""
    mis_er = resolve("svcv4:PRD_EXON_REL:4.0")
    nul_er = resolve("svcv4:PRD_MECH_EXON_REL:4.0")
    assert mis_er.method_type == nul_er.method_type == "exon-relevance-assessment"
    assert mis_er.id != nul_er.id
    # same pattern, different config: missense configures no mechanism type; the
    # mechanism step configures "LOF" (NUL/CDS/SPL) and "CONSISTENT_WITH_EFFECT" (REG/NCG)
    assert mis_er.params["mechanism_bands"] == []
    assert [b["mechanism_type"] for b in nul_er.params["mechanism_bands"]] == [
        "LOF",
        "CONSISTENT_WITH_EFFECT",
    ]


def test_hierarchy_is_navigable() -> None:
    mis_prd = "svcv4:MIS_PRD:4.0"
    kids = {c.code for c in children(mis_prd)}
    assert kids == {"MIS_PRD_INIT"}
    # the second step is shared: registered under PFD, used under MIS_PRD
    assert resolve("svcv4:PRD_EXON_REL:4.0").used_under == [mis_prd]
    assert resolve(mis_prd).parent == "svcv4:MIS_PRD_FXN:4.0"


def test_insilico_subcode_is_tool_agnostic() -> None:
    """The predictor tool lives in params, not the code."""
    r = resolve("svcv4:MIS_PRD_INIT:4.0")
    assert "REVEL" not in r.code
    assert r.method_type == "insilico-predictor-assessment"
    assert "REVEL" in r.params["selectable_tools"]


def test_prd_init_is_one_leaf_per_family() -> None:
    """NUL scores its initial points from one ordered table: one leaf, then exon relevance."""
    kids = {c.code for c in children("svcv4:NUL_PRD:4.0")}
    assert kids == {"NUL_PRD_INIT"}
    used = {c for c in ("PRD_MECH_EXON_REL", "PRD_MECH")}
    assert all("svcv4:NUL_PRD:4.0" in resolve(f"svcv4:{c}:4.0").used_under for c in used)


def test_specialization_overrides_one_node_by_id() -> None:
    base = resolve("svcv4:MIS_PRD_INIT:4.0")
    spec = resolve("vcep-cm-svcv4:MIS_PRD_INIT:1.0")
    assert base.method_type == spec.method_type  # same pattern
    assert base.id != spec.id and base.namespace != spec.namespace  # distinct ruleset id
    assert spec.params["selected_tool"] == "REVEL"
    # the override keeps its place in the tree, inside its own namespace
    assert spec.parent == "vcep-cm-svcv4:MIS_PRD:1.0"
    kids = {c.code: c for c in children("vcep-cm-svcv4:MIS_PRD:1.0")}
    assert set(kids) == {"MIS_PRD_INIT"}
    assert resolve("vcep-cm-svcv4:PRD_EXON_REL:1.0").used_under == ["vcep-cm-svcv4:MIS_PRD:1.0"]
    assert kids["MIS_PRD_INIT"] is spec  # the override, not the master copy


def test_bad_id_is_rejected() -> None:
    with pytest.raises(ValueError):
        Ruleset(
            id="not-valid",
            code="POP",
            label="x",
            method_type="population-observation-assessment",
            namespace="svcv4",
        )


def test_id_must_agree_with_its_fields() -> None:
    with pytest.raises(ValueError):
        Ruleset(
            id="svcv4:POP:4.0",
            code="POP_FRQ",
            label="x",
            method_type="population-observation-assessment",
            namespace="svcv4",
        )


def test_two_statements_same_methodtype_different_specifiedby() -> None:
    """A ruleset drives specifiedBy: same methodType, distinct code-based id."""
    base_id = "svcv4:MIS_PRD_INIT:4.0"
    spec_id = "vcep-cm-svcv4:MIS_PRD_INIT:1.0"
    mt = resolve(base_id).method_type
    base = Statement(
        code="MIS_PRD_INIT",
        score=3.0,
        direction="supports",
        specified_by=Method(code="svcv4:MIS_PRD_INIT", id=base_id, method_type=mt),
    )
    spec = Statement(
        code="MIS_PRD_INIT",
        score=4.0,
        direction="supports",
        specified_by=Method(code="svcv4:MIS_PRD_INIT", id=spec_id, method_type=mt),
    )
    assert base.specified_by.method_type == spec.specified_by.method_type == mt
    assert base.specified_by.id != spec.specified_by.id
    assert resolve(base.specified_by.id).namespace == "svcv4"
    assert resolve(spec.specified_by.id).namespace == "vcep-cm-svcv4"


def test_hod_count_grouping_cells() -> None:
    """HOD codes group similar cases into cells (n x per-case) under the code."""
    cells = [c.code for c in children("svcv4:CLN_AFF:4.0")]
    # no subtotal layer (Q4): monoallelic then biallelic cells, straight under CLN_AFF
    assert "CLN_AFF_MONO_CONS_EXCL" in cells and "CLN_AFF_BIAL_EXCL_HOM" in cells
    assert cells.index("CLN_AFF_MONO_HOT_FEW") < cells.index("CLN_AFF_BIAL_RARE_CTP")
    assert len(cells) == 19
    alt = [c.code for c in children("svcv4:CLN_ALT:4.0")]
    assert alt == [
        "CLN_ALT_SAME_BOTH",
        "CLN_ALT_SAME_ONE",
        "CLN_ALT_SAME_REC",
        "CLN_ALT_OTHER_BOTH",
        "CLN_ALT_OTHER_ONE",
    ]
    for gone in ("CLN_AFF_MONO", "CLN_AFF_BIAL", "CLN_ALTV", "CLN_ALTG"):
        assert f"svcv4:{gone}:4.0" not in RULESETS
    assert "moi-table-subtotal-assessment" not in ASSESSMENT_TYPES
    assert resolve("svcv4:CLN_AFF_MONO_CONS_EXCL:4.0").method_type == (
        "case-count-grouping-assessment"
    )
    # POP_FRQ, POP_HMZ and LOC_PHE are plain leaves: their bands are rules, not codes
    for leaf in ("POP_FRQ", "POP_HMZ", "LOC_PHE"):
        assert children(f"svcv4:{leaf}:4.0") == []


COUNTING_CODES = ("CLN_AFF", "CLN_UAF", "CLN_ALT", "CLN_DNV", "LOC_SEG")


def _leaf_cells(rid: str) -> list[Ruleset]:
    kids = children(rid)
    return [c for k in kids for c in (_leaf_cells(k.id) or [k])]


@pytest.mark.parametrize("code", COUNTING_CODES)
def test_counting_codes_are_rollups(code: str) -> None:
    """Q4 (2026-12-03): a counting code sums its case-type cells under a cap; the count x
    points rule is on the cells. The code keeps only the gates that apply to it as a whole."""
    node = resolve(f"svcv4:{code}:4.0")
    assert ASSESSMENT_TYPES[node.method_type].group == "rollup"
    assert all(di.role == "gate" for di in node_data_items(node))
    cells = _leaf_cells(node.id)
    assert cells
    for cell in cells:
        assert cell.method_type == "case-count-grouping-assessment", cell.code
        assert ASSESSMENT_TYPES[cell.method_type].group == "initial"


def test_pfd_routes_by_variant_consequence() -> None:
    """PFD carries the route map (entry type → families) and reads variantConsequence."""
    from svcv4_model.assessment import (
        ASSESSMENT_TYPES,
        PFD_ENTRY_GATES,
        PFD_ROUTE_MAP,
        VARIANT_CONSEQUENCE_CORE_FIELDS,
    )
    from svcv4_model.inputs import MolecularConsequence

    assert "svcv4:PFD_ROUTER:4.0" not in RULESETS  # folded into PFD
    assert "variant-impact-router" not in ASSESSMENT_TYPES
    r = resolve("svcv4:PFD:4.0")
    pat = ASSESSMENT_TYPES[r.method_type]
    assert pat.group == "rollup" and pat.output_kind == "points"
    paths = {di.path: di.role for di in pat.data_items}
    assert paths["variantConsequence.entryWorkflows"] == "router"
    assert paths["variantConsequence.molecularConsequence"] == "input"
    assert all(p.startswith("variantConsequence.") for p in paths)

    route = r.params["route_map"]
    assert route is PFD_ROUTE_MAP
    assert route["missense"] == ["MIS", "SPL"]  # both assessed, one applies
    assert route["canonical splice"] == ["SPL"]
    assert route["in-frame indel"] == ["CDS", "SPL"]  # SM 10: splice effect -> SPL too
    assert route["exon duplication"] == ["NUL", "CDS", "SPL"]  # SM 14 expert path
    assert set(route["frameshift"]) == {"NUL", "CDS"}  # resolved by a within-workflow branch
    # one entry type per variant-type value, in the bundle vocabulary
    assert len(route) == len(MolecularConsequence)

    # every routed family is a real child of PFD
    kids = {c.code for c in children("svcv4:PFD:4.0")}
    for fams in route.values():
        assert set(fams) <= kids

    # every entry type has its gates, each a gate data item on the pattern
    assert r.params["entry_gates"] is PFD_ENTRY_GATES
    assert set(PFD_ENTRY_GATES) == set(route)
    gate_fields = {p.split(".", 1)[1] for p, role in paths.items() if role == "gate"}
    for gates in PFD_ENTRY_GATES.values():
        assert set(gates) <= gate_fields
        for when in gates.values():
            assert when is None or set(when) <= set(gates) | set(VARIANT_CONSEQUENCE_CORE_FIELDS)


def test_required_gates_follow_their_conditions() -> None:
    from svcv4_model.assessment import required_gates

    nuclear = {"mitochondrial": False}
    assert required_gates("missense", {}) == ["spliceImpactPredicted", "met1Affected"]
    assert required_gates("nonsense", {**nuclear, "nmdPredicted": False}) == ["nmdPredicted"]
    assert required_gates("nonsense", {**nuclear, "nmdPredicted": True}) == [
        "nmdPredicted",
        "rescuePredicted",
    ]
    # SM 22: no NMD in the mitochondrial genome
    assert required_gates("nonsense", {"mitochondrial": True}) == []
    assert required_gates("exon deletion", {"wholeGene": True}) == ["geneType", "wholeGene"]
    assert required_gates("exon deletion", {"wholeGene": False}) == [
        "geneType",
        "wholeGene",
        "firstCodingExonDeleted",
    ]
    assert required_gates(
        "exon deletion", {**nuclear, "wholeGene": False, "firstCodingExonDeleted": False}
    ) == ["geneType", "wholeGene", "firstCodingExonDeleted", "nmdPredicted"]
    assert required_gates(
        "exon deletion", {"wholeGene": False, "firstCodingExonDeleted": True}
    ) == ["geneType", "wholeGene", "firstCodingExonDeleted", "alternativeStart"]
    assert required_gates("start lost", {}) == ["met1Affected", "alternativeStart"]
    assert required_gates("in-frame indel", {}) == ["framePreserved", "spliceImpactPredicted"]
    assert required_gates("exon duplication", {"wholeGene": False}) == [
        "geneType",
        "wholeGene",
        "molecularlyTandem",
        "bothBreakpointsInCds",
    ]
    assert required_gates(
        "exon duplication", {**nuclear, "wholeGene": False, "bothBreakpointsInCds": True}
    ) == ["geneType", "wholeGene", "molecularlyTandem", "bothBreakpointsInCds", "nmdPredicted"]
    with pytest.raises(KeyError):
        required_gates("single- or multi-exon deletion", {})


def test_held_prd_fxn_values_are_provisional() -> None:
    """The SMs give the held PRD+FXN value no evidence code of its own (SM 6 MIS_FXN), so
    the x_PRD_FXN lines are provisional codes (2026-12-16)."""
    for code in ("MIS_PRD_FXN", "NUL_PRD_FXN", "CDS_PRD_FXN", "SPL_PRD_SPA_FXN"):
        assert resolve(f"svcv4:{code}:4.0").provisional, code
    assert not resolve("svcv4:SPL_PRD_SPA:4.0").provisional
    master = [r for r in RULESETS.values() if r.namespace == MASTER_NAMESPACE]
    assert sum(r.provisional for r in master) == 97


def test_missense_caps() -> None:
    """SM 6 and manuscript Table 3: MIS −8..+9; MIS_PRD + MIS_FXN held at −8..+6."""
    mis = ASSESSMENT_TYPES[resolve("svcv4:MIS:4.0").method_type]
    assert (mis.score_min, mis.score_max) == (-8.0, 9.0)
    assert resolve("svcv4:MIS_PRD_FXN:4.0").params == {
        "cap_min": -8.0,
        "cap_max": 6.0,
        "path_caps": {},
    }


def test_reg_and_ncg_inf_have_case_types() -> None:
    for fam in ("REG", "NCG"):
        inf = resolve(f"svcv4:{fam}_INF:4.0")
        assert not inf.provisional
        assert [c.code for c in children(inf.id)] == [
            f"{fam}_INF_PLP",
            f"{fam}_INF_VUS",
            f"{fam}_INF_BLB",
        ]
    assert resolve("svcv4:NCG_INF:4.0").params["cap_max"] == 3.0


def test_shared_prd_steps_read_their_own_axes() -> None:
    """PRD_EXON_REL has no mechanism axis; PRD_MECH has no exon axis (SM 6, SM 13)."""

    def keys(code: str) -> set[str]:
        return {di.key for di in node_data_items(resolve(f"svcv4:{code}:4.0"))}

    exon = {"exon_relevance", "mane_status", "exon_known_irrelevant"}
    exon |= {"exon_has_established_pathogenic"}
    mech = {"mechanism_type", "mechanism_class", "gene_disease_validity"}
    assert keys("PRD_EXON_REL") == {"initial_points"} | exon
    assert keys("PRD_MECH") == {"initial_points"} | mech
    assert keys("PRD_MECH_EXON_REL") == {"initial_points"} | exon | mech


def test_missense_only_inf_items_sit_on_mis_inf() -> None:
    def keys(code: str) -> set[str]:
        return {di.key for di in node_data_items(resolve(f"svcv4:{code}:4.0"))}

    mis_only = {"aa", "grantham_distance", "vbc_grantham_distance", "motif_qualifying"}
    assert mis_only <= keys("MIS_INF")
    gates = {"distinct_from_vbc", "classified_under_svcv4", "prediction_only"}
    gates |= {"mde_mechanism", "in_path_window", "circularity"}
    for code in ("MIS_INF", "NUL_INF", "CDS_INF", "SPL_INF", "REG_INF", "NCG_INF"):
        assert gates <= keys(code), code
        if code != "MIS_INF":
            assert not mis_only & keys(code), code
    assert "effect_mechanism" in keys("MIS_INF") & keys("SPL_INF")


def test_held_caps_by_family_and_path() -> None:
    """Manuscript Table 3 held caps, with the paths that cap more narrowly (SPLFXN-4..11)."""

    def caps(code: str) -> tuple[float, float, dict]:
        p = resolve(f"svcv4:{code}:4.0").params
        return p["cap_min"], p["cap_max"], p["path_caps"]

    assert caps("MIS_PRD_FXN")[:2] == (-8.0, 6.0)
    nul = caps("NUL_PRD_FXN")
    assert nul[:2] == (-8.0, 10.0)
    assert nul[2]["frameshift.nsd"] == nul[2]["stop_lost.yellow"] == (-8.0, 9.0)
    cds = caps("CDS_PRD_FXN")
    assert cds[:2] == (-8.0, 9.0)
    assert cds[2]["inframe_indel.repeat"] == (-8.0, 8.0)
    assert cds[2]["start_lost.violet"] == (-8.0, 0.0)
    assert caps("REG_PRD_FXN")[:2] == caps("NCG_PRD_FXN")[:2] == (-8.0, 9.0)
    spa = caps("SPL_PRD_SPA")
    assert spa[:2] == (-6.0, 6.0)
    assert spa[2]["canonical_splice.yellow"] == (0.0, 6.0)
    assert spa[2]["missense.upper_orange"] == (-1.0, 6.0)
    assert spa[2]["intronic_synonymous.blue"] == (-2.0, 2.0)
    assert spa[2]["intronic_synonymous.lilac"] == (-3.0, 0.0)
    held = caps("SPL_PRD_SPA_FXN")
    assert held[:2] == (-8.0, 9.0)
    assert held[2]["canonical_splice.violet"] == (-8.0, 0.0)


def test_family_rollup_ranges_and_path_caps() -> None:
    """NUL, CDS and SPL −8..+10 (Table 3); narrower on some paths (SM 13-15, SM 6/11/12)."""
    for fam in ("NUL", "CDS", "SPL"):
        pat = ASSESSMENT_TYPES[resolve(f"svcv4:{fam}:4.0").method_type]
        assert (pat.score_min, pat.score_max) == (-8.0, 10.0), fam
    assert resolve("svcv4:NUL:4.0").params["path_caps"] == {"exon_duplication.blue": (-1.0, 6.0)}
    assert resolve("svcv4:CDS:4.0").params["path_caps"]["exon_deletion.grey"] == (-8.0, 0.0)
    assert resolve("svcv4:SPL:4.0").params["path_caps"]["missense.violet"] == (-8.0, 0.0)


def test_splice_ranges() -> None:
    """Table 3: SPL_PRD −1..+6, SPL_SPA −6..+3, held SPL_PRD + SPL_SPA −6..+6."""

    def rng(code: str) -> tuple[float | None, float | None]:
        pat = ASSESSMENT_TYPES[resolve(f"svcv4:{code}:4.0").method_type]
        return pat.score_min, pat.score_max

    assert rng("SPL_PRD") == (-1.0, 6.0)
    assert rng("SPL_PRD_INIT") == (-1.0, 6.0)
    assert rng("SPL_SPA") == (-6.0, 3.0)
    assert rng("SPL_PRD_SPA") == (-6.0, 6.0)


def test_spl_prd_init_reads_path_tables() -> None:
    init = resolve("svcv4:SPL_PRD_INIT:4.0")
    assert init.method_type == "initial-points-by-path-assessment"
    routing = init.params["splice_routing"]
    assert (routing["likely_above"], routing["unlikely_below"]) == (0.2, 0.1)
    tables = init.params["path_tables"]
    assert [r["points"] for r in tables["canonical_splice.yellow"]] == [6.0]
    assert [r["points"] for r in tables["missense.upper_orange"]] == [-1.0, 3.0, 2.0, 1.0, 0.0]
    keys = {di.key: di for di in node_data_items(init)}
    assert keys["predicted_outcome"].role == "router"
    assert keys["predicted_outcome"].path == "splicePrediction.predictedOutcome"
    assert {"workflow_path", "splice_prediction", "alternative_start"} <= set(keys)
    paths = {k: di.path for k, di in keys.items()}
    assert paths["ptc_distance_to_last_junction"] == (
        "proteinConsequencePrediction.ptcDistanceToLastJunction"
    )
    # the lower-orange in-frame rows read an in-frame indel predictor (SM 11, 12)
    assert paths["indel_predictor"] == "inSilicoPrediction.predictor"
    assert paths["indel_prediction_score"] == "inSilicoPrediction.score"
    assert paths["indel_prediction_band"] == "inSilicoPrediction.band"
    assert paths["indel_predictor_calibration"] == "inSilicoPrediction.calibration"


def test_spl_spa_params_and_gates() -> None:
    spa = resolve("svcv4:SPL_SPA:4.0")
    p = spa.params
    assert p["zero_when_prd_not_positive"] == [
        "canonical_splice.upper_orange",
        "canonical_splice.lower_orange",
    ]
    assert "canonical_splice.violet" in p["construct_only_paths"]
    assert "missense.violet" not in p["construct_only_paths"]  # SM 6 allows patient RNA
    fractions = [r["prd_fraction"] for r in p["path_tables"]["canonical_splice.yellow"]]
    assert fractions == [0.0, -0.25, -1.0]
    keys = {di.key: di.path for di in node_data_items(spa)}
    assert keys["sample_source"] == "spliceAssayResult.sampleSource"
    sample = next(di for di in node_data_items(spa) if di.key == "sample_source")
    assert (sample.example or "").startswith("patient | engineered")
    assert keys["concordant_with_prediction"] == "spliceAssayResult.concordantWithPrediction"


def test_functional_assay_gates_and_params() -> None:
    """SM 20 Fig 1 gates and the shared FXN config on all six x_FXN codes."""
    for fam in ("MIS", "NUL", "CDS", "SPL", "REG", "NCG"):
        node = resolve(f"svcv4:{fam}_FXN:4.0")
        keys = {di.key: di for di in node_data_items(node)}
        assert keys["mechanism_consistent"].role == "gate"
        assert keys["measures_vbc_consequence"].path == (
            "functionalAssayResult.measuresVbcConsequence"
        )
        assert {"controls", "calibration_source", "odds_path", "functional_score"} <= set(keys)
        assert keys["sample_source"].role == "gate"
        assert keys["sample_source"].path == "functionalAssayResult.sampleSource"
        assert keys["sample_source"].example == "patient | engineered"
        assert node.params["excluded_assays"] == {
            "rna_splicing": "SPL_SPA",
            "patient_derived": "LOC_PHE",
        }
        assert "LOC_PHE" in (node.description or ""), fam
    limits = resolve("svcv4:SPL_FXN:4.0").params["path_limits"]
    assert limits["canonical_splice.violet"]["max"] == 0.0
    cds = resolve("svcv4:CDS_FXN:4.0").params["path_limits"]
    assert cds["start_lost.violet"]["max"] == 0.0
    assert cds["exon_duplication.violet"]["not_applicable"]
    assert cds["inframe_indel.repeat"]["readouts"]
    nul = resolve("svcv4:NUL_FXN:4.0").params["path_limits"]
    assert nul["exon_duplication.blue"]["not_applicable"]
    assert "SPL_FXN_NA" in (resolve("svcv4:SPL_FXN:4.0").description or "")


def test_held_values_say_they_are_not_codes() -> None:
    for code in (
        "MIS_PRD_FXN",
        "NUL_PRD_FXN",
        "CDS_PRD_FXN",
        "SPL_PRD_SPA",
        "SPL_PRD_SPA_FXN",
        "REG_PRD_FXN",
        "NCG_PRD_FXN",
    ):
        assert "not an SVCv4 evidence code" in (resolve(f"svcv4:{code}:4.0").description or "")
