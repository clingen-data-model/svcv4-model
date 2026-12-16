"""SM 17 regulatory (REG_) and non-coding RNA gene (NCG_) families (November 2026 review
version): the model and the reference (non-authoritative) scorer. The codes and routing are
in test_reg_ncg_code_list.py.
"""

from __future__ import annotations

import pytest

from svcv4_model import (
    RULESETS,
    RegulatoryImpactCriterion,
    RegulatoryNoncodingAssessment,
    RegulatoryNoncodingOutcome,
    RegulatoryNoncodingPredictiveEvidence,
)
from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.informative import (
    InformativeVariant,
    InformativeVariantsEvidence,
    VariantClassification,
)
from svcv4_model.mechanism import ExonRelevance, GenccMechanism, MechanismExonRelevanceEvidence
from svcv4_model.regulatory_noncoding import REG_PRD_INITIAL_CRITERIA
from svcv4_model.scoring import (
    ScoreResult,
    reference_keep_higher_pathogenicity,
    reference_score_regulatory_noncoding,
)
from svcv4_model.scoring.pfd.regulatory_noncoding import (
    BRANCHES,
    regulatory_initial_points,
)

DEF = GeneDiseaseValidity.DEFINITIVE
_R = RegulatoryImpactCriterion
_O = RegulatoryNoncodingOutcome
_P = VariantClassification.PATHOGENIC
_LP = VariantClassification.LIKELY_PATHOGENIC
_B = VariantClassification.BENIGN


# --------------------------------------------------------------------------- model


def test_first_applicable_row_wins_regardless_of_capture_order() -> None:
    assert regulatory_initial_points([_R.CRITICAL_MOTIF, _R.PARTIAL_PROMOTER_UTR_OR_ELEMENT]) == (
        _R.PARTIAL_PROMOTER_UTR_OR_ELEMENT,
        4.0,
    )
    assert regulatory_initial_points([_R.PREDICTED_DAMAGING])[1] == 1.0
    assert regulatory_initial_points([_R.UPSTREAM_AUG_CREATED])[1] == 2.0
    assert regulatory_initial_points([_R.TSS_AND_500BP_UPSTREAM, _R.CRITICAL_MOTIF])[1] == 6.0
    # nothing applies -> the last row: no impact / benign / no prediction -> 0.0
    assert regulatory_initial_points([]) == (None, 0.0)


def test_initial_rows_are_the_code_lists() -> None:
    reg = RULESETS["svcv4:REG_PRD_INIT:4.0"].params["path_tables"]["regulatory.violet"]
    assert [r["points"] for r in reg] == [6.0, 4.0, 2.0, 2.0, 1.0, 0.0]
    assert len(reg) == len(REG_PRD_INITIAL_CRITERIA)
    ncg = RULESETS["svcv4:NCG_PRD_INIT:4.0"].params["path_tables"]["noncoding_gene.orange"]
    assert [r["points"] for r in ncg] == [2.0, 0.0]


def test_caps_are_the_code_lists() -> None:
    reg, ncg = BRANCHES[_O.PROXIMAL_REGULATORY], BRANCHES[_O.NCRNA_OTHER]
    assert (reg.prd_hi, reg.held_hi, reg.inf_lo, reg.inf_hi) == (6.0, 9.0, -8.0, 8.0)
    assert (ncg.prd_hi, ncg.held_hi, ncg.inf_lo, ncg.inf_hi) == (2.0, 9.0, -3.0, 3.0)


# --------------------------------------------------------------------------- scorer helpers


def _mer(mech=GenccMechanism.ESTABLISHED, exon=ExonRelevance.ALL):
    return MechanismExonRelevanceEvidence(gencc_mechanism=mech, exon_relevance=exon)


def _inf(*classes):
    return InformativeVariantsEvidence(
        variants=[InformativeVariant(classification=c) for c in classes]
    )


def _a(outcome, *, gdv=DEF, mer=None, **pred) -> ScoreResult:
    extra = {k: pred.pop(k) for k in list(pred) if k in _ASSESSMENT_FIELDS}
    a = RegulatoryNoncodingAssessment(
        prediction_outcome=outcome,
        predictive=RegulatoryNoncodingPredictiveEvidence(**pred) if pred else None,
        mechanism_exon_relevance=mer if mer is not None else _mer(),
        **extra,
    )
    return reference_score_regulatory_noncoding(a, gene_disease_validity=gdv)


_ASSESSMENT_FIELDS = {"fxn_points", "informative", "cre_gene_link_validated"}


# --------------------------------------------------------------------------- REG


def test_reg_whole_promoter_full_points() -> None:
    r = _a(_O.PROXIMAL_REGULATORY, regulatory_criteria=[_R.TSS_AND_500BP_UPSTREAM])
    assert r.parent_code == "REG"
    assert r.sub_code_points == {"PRD": 6.0}
    assert r.parent_total == 6.0
    assert r.authoritative is False


def test_reg_matrix_most_suspected() -> None:
    r = _a(
        _O.PROXIMAL_REGULATORY,
        regulatory_criteria=[_R.TSS_AND_500BP_UPSTREAM],
        mer=_mer(GenccMechanism.SUSPECTED, ExonRelevance.MOST),
    )
    assert r.sub_code_points["PRD"] == pytest.approx(0.75)


def test_reg_insilico_at_most_plus_one() -> None:
    r = _a(_O.PROXIMAL_REGULATORY, regulatory_criteria=[_R.PREDICTED_DAMAGING])
    assert r.sub_code_points["PRD"] == 1.0


def test_reg_no_criteria_scores_zero_not_nd() -> None:
    r = _a(_O.PROXIMAL_REGULATORY, regulatory_criteria=[])
    assert r.sub_code_points["PRD"] == 0.0


def test_reg_nothing_captured_is_nd() -> None:
    r = _a(_O.PROXIMAL_REGULATORY)
    assert "PRD" not in r.sub_code_points
    assert r.parent_total is None


def test_reg_never_negative_prd() -> None:
    r = _a(_O.PROXIMAL_REGULATORY, initial_points=-1.0)
    assert r.sub_code_points["PRD"] == 0.0
    assert any("never negative" in p for p in r.provenance)


def test_reg_mechanism_inconsistent_with_effect_zeroes_prd() -> None:
    r = _a(
        _O.PROXIMAL_REGULATORY,
        regulatory_criteria=[_R.TSS_AND_500BP_UPSTREAM],
        mechanism_consistent_with_effect=False,
    )
    assert r.sub_code_points["PRD"] == 0.0


def test_reg_prd_fxn_cap_is_the_figure_value_nine() -> None:
    r = _a(
        _O.PROXIMAL_REGULATORY,
        regulatory_criteria=[_R.TSS_AND_500BP_UPSTREAM],
        fxn_points=8.0,
    )
    assert r.held_combined["PRD+FXN"] == 9.0
    assert any("+10.0" in p and "open question" in p for p in r.provenance)


def test_reg_inf_cap_and_parent_cap() -> None:
    r = _a(
        _O.PROXIMAL_REGULATORY,
        regulatory_criteria=[_R.TSS_AND_500BP_UPSTREAM],
        fxn_points=8.0,
        informative=_inf(*[_P] * 10),
    )
    assert r.sub_code_points["INF"] == 8.0
    assert r.parent_total == 10.0


def test_reg_vus_low_guidance_is_a_note_not_a_cap() -> None:
    r = _a(_O.PROXIMAL_REGULATORY, regulatory_criteria=[_R.PARTIAL_PROMOTER_UTR_OR_ELEMENT])
    assert r.parent_total == 4.0
    assert any("VUS-Low" in p for p in r.provenance)


# --------------------------------------------------------------------------- distal CRE


def test_distal_cre_needs_a_validated_link() -> None:
    r = _a(_O.DISTAL_CRE, initial_points=4.0, cre_gene_link_validated=False)
    assert r.parent_code is None and r.parent_total is None and r.sub_code_points == {}
    assert any("NA" in p for p in r.provenance)


def test_distal_cre_needs_moderate_gene_disease_validity() -> None:
    r = _a(_O.DISTAL_CRE, initial_points=4.0, cre_gene_link_validated=True, gdv=None)
    assert r.parent_total is None


def test_distal_cre_expert_points_when_gates_hold() -> None:
    r = _a(_O.DISTAL_CRE, initial_points=4.0, cre_gene_link_validated=True)
    assert r.parent_code == "REG"
    assert r.sub_code_points["PRD"] == 4.0


# --------------------------------------------------------------------------- NCG


def test_ncg_critical_region_two_points() -> None:
    r = _a(_O.NCRNA_OTHER, ncrna_critical_region_implicated=True)
    assert r.parent_code == "NCG"
    assert r.sub_code_points["PRD"] == 2.0


def test_ncg_unknown_region_zero() -> None:
    r = _a(_O.NCRNA_OTHER, ncrna_critical_region_implicated=False)
    assert r.sub_code_points["PRD"] == 0.0


def test_ncg_insilico_earns_nothing() -> None:
    r = _a(
        _O.NCRNA_OTHER,
        ncrna_critical_region_implicated=False,
        regulatory_criteria=[_R.PREDICTED_DAMAGING],
    )
    assert r.sub_code_points["PRD"] == 0.0
    assert any("in-silico" in p for p in r.provenance)


def test_ncg_caps() -> None:
    r = _a(
        _O.NCRNA_OTHER,
        ncrna_critical_region_implicated=True,
        fxn_points=8.0,
        informative=_inf(_P, _P, _P, _LP, _LP),
    )
    assert r.held_combined["PRD+FXN"] == 9.0
    assert r.sub_code_points["INF"] == 3.0
    assert r.parent_total == 10.0
    r = _a(_O.NCRNA_OTHER, ncrna_critical_region_implicated=False, informative=_inf(_B, _B, _B))
    assert r.sub_code_points["INF"] == -3.0


# --------------------------------------------------------------------------- whole-gene ncRNA


def test_whole_gene_ncrna_deletion_reuses_sm13_nul_whole_gene() -> None:
    from svcv4_model.scoring.pfd.exon_deletion import WHOLE_GENE_BRANCH
    from svcv4_model.scoring.pfd.regulatory_noncoding import BRANCHES

    assert BRANCHES[_O.NCRNA_WHOLE_GENE] is WHOLE_GENE_BRANCH
    # mechanism only: exon relevance FEW does not reduce the +10
    r = _a(_O.NCRNA_WHOLE_GENE, mer=_mer(GenccMechanism.ESTABLISHED, ExonRelevance.FEW))
    assert r.parent_code == "NUL"
    assert r.sub_code_points["PRD"] == 10.0
    r = _a(_O.NCRNA_WHOLE_GENE, mer=_mer(GenccMechanism.LIKELY, ExonRelevance.ALL))
    assert r.sub_code_points["PRD"] == 5.0


# --------------------------------------------------------------------------- coding overlap


def test_coding_overlap_keeps_the_higher_path() -> None:
    reg = ScoreResult(parent_code="REG", parent_total=4.0)
    coding = ScoreResult(parent_code="NUL", parent_total=6.0)
    kept = reference_keep_higher_pathogenicity(reg, coding)
    assert kept.parent_code == "NUL" and kept.parent_total == 6.0
    assert any("REG" in p and "4.0" in p for p in kept.provenance)
    kept = reference_keep_higher_pathogenicity(
        ScoreResult(parent_code="REG", parent_total=7.0), coding
    )
    assert kept.parent_code == "REG"
    # an unscored path never wins over a scored one
    kept = reference_keep_higher_pathogenicity(ScoreResult(parent_code="REG"), coding)
    assert kept.parent_code == "NUL"
