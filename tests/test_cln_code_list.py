"""The CLN codes follow SM 4 and manuscript Table 3."""

from __future__ import annotations

import re

import pytest

from svcv4_model import ASSESSMENT_TYPES, RULESETS, children, node_data_items


def _node(code: str):
    return RULESETS[f"svcv4:{code}:4.0"]


def _range(code: str) -> tuple[float | None, float | None]:
    pattern = ASSESSMENT_TYPES[_node(code).method_type]
    return pattern.score_min, pattern.score_max


def _items(code: str) -> dict[str, tuple[str, str | None]]:
    return {di.key: (di.role, di.path) for di in node_data_items(_node(code))}


def _cells(code: str) -> list[str]:
    return [c.code for c in children(f"svcv4:{code}:4.0")]


@pytest.mark.parametrize(
    ("code", "expected"),
    [
        ("CLN_AFF", (0.0, None)),
        ("CLN_DNV", (0.0, None)),
        ("CLN_UAF", (None, 0.0)),
        ("CLN_ALT", (None, 0.0)),
        ("CLN_CCS", (None, None)),
    ],
)
def test_ranges_follow_table_3(code: str, expected):
    assert _range(code) == expected


def test_cln_ccs_cap_is_still_to_be_set():
    assert "cap to be set" in _node("CLN_CCS").description


CELL_POINTS = {
    "CLN_AFF_MONO_SPEC_EXCL": 1.0,
    "CLN_AFF_MONO_SPEC_OPEN": 0.5,
    "CLN_AFF_MONO_CONS_EXCL": 0.5,
    "CLN_AFF_MONO_CONS_OPEN": 0.25,
    "CLN_AFF_MONO_HOT_MANY": 2.0,
    "CLN_AFF_MONO_HOT_FEW": 1.0,
    "CLN_AFF_BIAL_RARE_CTP": 3.0,
    "CLN_AFF_BIAL_RARE_ATP": 1.5,
    "CLN_AFF_BIAL_RARE_CTV": 1.5,
    "CLN_AFF_BIAL_UNCM_CTP": 2.0,
    "CLN_AFF_BIAL_UNCM_ATP": 1.0,
    "CLN_AFF_BIAL_UNCM_CTV": 1.0,
    "CLN_AFF_BIAL_OPEN_CTP": 1.0,
    "CLN_AFF_BIAL_OPEN_ATP": 0.75,
    "CLN_AFF_BIAL_OPEN_CTV": 0.5,
    "CLN_AFF_BIAL_EXCL_HOM": 1.0,
    "CLN_AFF_BIAL_OPEN_HOM": 0.5,
    "CLN_AFF_BIAL_EXCL_NON": 0.0,
    "CLN_AFF_BIAL_OPEN_NON": 0.0,
    "CLN_UAF_DOM_NEAR": -4.0,
    "CLN_UAF_DOM_HIGH": -2.0,
    "CLN_UAF_DOM_LOW": 0.0,
    "CLN_UAF_HOM_NEAR": -4.0,
    "CLN_UAF_HOM_HIGH": -2.0,
    "CLN_UAF_HOM_LOW": 0.0,
    "CLN_UAF_TRANSP_NEAR": -4.0,
    "CLN_UAF_TRANSP_HIGH": -2.0,
    "CLN_UAF_TRANSP_LOW": 0.0,
    "CLN_UAF_TRANSLP_NEAR": -2.0,
    "CLN_UAF_TRANSLP_HIGH": -1.0,
    "CLN_UAF_TRANSLP_LOW": 0.0,
    "CLN_UAF_NON": 0.0,
    "CLN_ALT_SAME_BOTH": 0.0,
    "CLN_ALT_OTHER_BOTH": 0.0,
    "CLN_ALT_SAME_ONE": -0.5,
    "CLN_ALT_OTHER_ONE": -0.5,
    "CLN_ALT_SAME_REC": -1.0,
    "CLN_DNV_SPEC_CONF": 7.0,
    "CLN_DNV_SPEC_UNCONF_HIGH": 6.0,
    "CLN_DNV_SPEC_UNCONF_MID": 4.0,
    "CLN_DNV_SPEC_UNCONF_LOW": 3.0,
    "CLN_DNV_SPEC_UNCONF_NONE": 0.0,
    "CLN_DNV_CONS_CONF": 4.0,
    "CLN_DNV_CONS_UNCONF_HIGH": 3.0,
    "CLN_DNV_CONS_UNCONF_MID": 2.0,
    "CLN_DNV_CONS_UNCONF_NONE": 0.0,
    "CLN_DNV_NONCOD_CONF": 1.0,
    "CLN_DNV_NONCOD_UNCONF": 0.0,
}


def test_every_cln_cell_has_its_points():
    cells = {c for code in ("CLN_AFF", "CLN_UAF", "CLN_ALT", "CLN_DNV") for c in _cells(code)}
    assert cells == set(CELL_POINTS)


@pytest.mark.parametrize(("cell", "points"), sorted(CELL_POINTS.items()))
def test_cell_points_follow_sm_4(cell: str, points: float):
    assert _node(cell).params == {"per_case_points": points}


def test_cln_ccs_params():
    assert _node("CLN_CCS").params == {
        "or_threshold_exclusive": 5.0,
        "ci_must_exclude": 1.0,
        "points": 4.0,
        "min_case_variant_count": 5,
        "min_case_count": 100,
        "controls_matched": True,
    }


def test_cln_ccs_reads_the_robustness_fields():
    items = _items("CLN_CCS")
    for key, field in (
        ("or_ci_lower", "oddsRatioCiLower"),
        ("or_ci_upper", "oddsRatioCiUpper"),
        ("case_variant_count", "caseVariantCount"),
        ("controls_matched", "controlsMatched"),
    ):
        assert items[key] == ("input", f"caseControlStudyResult.{field}")


TRANSCRIPT_GATE = {"All": 1.0, "Most": 0.5, "Few": 0.0}


@pytest.mark.parametrize("code", ["CLN_AFF", "CLN_DNV"])
def test_transcript_gate(code: str):
    assert _items(code)["exon_relevance"] == ("gate", "transcriptRelevance.exonRelevanceTier")
    assert _node(code).params["transcript_gate"] == TRANSCRIPT_GATE


def test_cln_dnv_gates_on_pop_frq_and_moi():
    items = _items("CLN_DNV")
    assert items["pop_frq_points"] == ("gate", "line:POP_FRQ.score")
    assert items["moi"] == ("gate", "proposition.modeOfInheritanceQualifier")
    assert _node("CLN_DNV").params["moi_applicability"] == {
        "confirmed": ["AD", "SD", "AR", "XLD", "XLR"],
        "unconfirmed": ["AD", "SD", "XLD", "XLR-male"],
        "excluded": ["MT"],
    }


@pytest.mark.parametrize("cell", _cells("CLN_DNV"))
def test_cln_dnv_cells_read_rate_region_and_sex(cell: str):
    items = _items(cell)
    assert items["de_novo_rate_band"] == ("input", "deNovoCaseObservation.deNovoRateBand")
    assert items["vbc_region"] == ("input", "deNovoCaseObservation.vbcRegion")
    assert items["proband_sex"] == ("input", "evidence:CaseObservation.sex")


def test_cln_aff_moi_gate_names_the_tables():
    pattern = ASSESSMENT_TYPES["affected-observation-assessment"]
    moi = next(di for di in pattern.data_items if di.key == "moi")
    assert moi.example == (
        "AD, XLD, MT and XLR males → Table 1; AR and XLR females → Table 2; SD both"
    )


CLN_AFF_CELL_ITEMS = {
    "testing_extent": "affectedCaseObservation.testingExtent",
    "non_genetic_cause_excluded": "affectedCaseObservation.nonGeneticCauseExcluded",
    "vbc_zygosity": "affectedCaseObservation.zygosity",
    "second_allele": "affectedCaseObservation.secondAllele",
    "second_allele_likelihood": "affectedCaseObservation.secondAllele.genotypeLikelihood",
    "additional_variants": "affectedCaseObservation.additionalVariants",
    "proband_sex": "evidence:CaseObservation.sex",
}


def test_cln_aff_cells_read_the_proband_fields():
    for cell in _cells("CLN_AFF"):
        items = _items(cell)
        if "_HOT_" in cell:
            assert not set(CLN_AFF_CELL_ITEMS) & set(items), cell
            continue
        for key, path in CLN_AFF_CELL_ITEMS.items():
            assert items[key] == ("input", path), (cell, key)


def test_cln_uaf_gates_on_moi_and_reads_the_second_allele():
    assert _items("CLN_UAF")["moi"] == ("gate", "proposition.modeOfInheritanceQualifier")
    for cell in _cells("CLN_UAF"):
        assert _items(cell)["second_allele"] == (
            "input",
            "unaffectedIndividualObservation.secondAlleleFound",
        )


def test_cln_alt_gates_on_moi_and_reads_penetrance_and_recessive_disease():
    assert _items("CLN_ALT")["moi"][0] == "gate"
    for cell in _cells("CLN_ALT"):
        items = _items(cell)
        assert items["age_matched_penetrance"] == (
            "input",
            "alternativeCauseObservation.ageMatchedPenetrance",
        )
        assert items["recessive_disease"] == (
            "input",
            "alternativeCauseObservation.recessiveDisease",
        )
    assert _node("CLN_ALT").description.endswith(
        "Not used for recessive MDEs or MDEs with multiple genetic contributors"
    )


def test_cln_uaf_labels():
    assert _node("CLN_UAF_DOM_NEAR").label.startswith(
        "Unaffected: dominant or semidominant, heterozygous"
    )
    for col in ("DOM", "HOM", "TRANSP", "TRANSLP"):
        assert "under 80% or unknown" in _node(f"CLN_UAF_{col}_LOW").label
    assert _node("CLN_UAF").description == (
        "Unrelated unaffected individuals carrying the VBC (one per family), within the age "
        "range of the penetrance estimate"
    )


def test_cln_alt_same_rec_needs_high_penetrance():
    assert _node("CLN_ALT_SAME_REC").label.endswith(", age-matched penetrance over 80%")


@pytest.mark.parametrize("row", ["RARE", "UNCM", "OPEN"])
def test_assumed_trans_and_vus_conditions(row: str):
    assert "never seen in cis" in _node(f"CLN_AFF_BIAL_{row}_ATP").description
    assert "only on evidence from the VBC" in _node(f"CLN_AFF_BIAL_{row}_CTV").description


def test_cln_description():
    text = _node("CLN").description
    assert text.startswith("Sum of CLN_AFF, CLN_UAF, CLN_ALT, CLN_DNV, CLN_CCS; no cap.")
    assert "CLN_AFF, CLN_ALT and CLN_UAF are NA (CLN_DNV kept)" in text
    assert not re.search(r"\n", text)


def test_case_model_holds_the_cln_inputs():
    from svcv4_model.case import MOI, Mde, Vbc, VbcRegion
    from svcv4_model.mechanism import ExonRelevance

    vbc = Vbc(region=VbcRegion.NON_CODING, exon_in_relevant_transcripts=ExonRelevance.MOST)
    assert vbc.region == "NON_CODING" and vbc.exon_in_relevant_transcripts == "MOST"
    assert Mde(de_novo_rate_percent=83.0).de_novo_rate_percent == 83.0
    with pytest.raises(ValueError):
        Mde(de_novo_rate_percent=101.0)
    assert MOI("MT") is MOI.MT
