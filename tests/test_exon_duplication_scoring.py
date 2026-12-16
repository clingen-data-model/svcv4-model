"""Tests for reference_score_exon_duplication (non-authoritative)."""

from __future__ import annotations

from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.exon_duplication import (
    ExonDuplicationAssessment,
    ExonDuplicationOutcome,
    ExonDuplicationPredictiveEvidence,
    ExpertAssignedCode,
    ExpertCode,
    Triplosensitivity,
)
from svcv4_model.informative import (
    InformativeVariant,
    InformativeVariantsEvidence,
    VariantClassification,
)
from svcv4_model.mechanism import ExonRelevance, GenccMechanism, MechanismExonRelevanceEvidence
from svcv4_model.pfd import PfdParentCode
from svcv4_model.scoring import reference_score_exon_duplication

MOD = GeneDiseaseValidity.MODERATE
B = VariantClassification.BENIGN
P = VariantClassification.PATHOGENIC


def _mer(mech: GenccMechanism, exon: ExonRelevance) -> MechanismExonRelevanceEvidence:
    return MechanismExonRelevanceEvidence(gencc_mechanism=mech, exon_relevance=exon)


def _inf(cls: VariantClassification, n: int) -> InformativeVariantsEvidence:
    return InformativeVariantsEvidence(
        variants=[InformativeVariant(id=f"v{i}", classification=cls) for i in range(n)]
    )


def _expert(*pairs: tuple[ExpertCode, float]) -> list[ExpertAssignedCode]:
    return [ExpertAssignedCode(code=c, points=p) for c, p in pairs]


def test_tandem_yellow_maximal() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.TANDEM_NMD,
        parent_code=PfdParentCode.NUL,
        predictive=ExonDuplicationPredictiveEvidence(initial_points=6.0),
        mechanism_exon_relevance=_mer(GenccMechanism.ESTABLISHED, ExonRelevance.ALL),
        fxn_points=8.0,
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "NUL"
    assert r.sub_code_points["PRD"] == 6.0
    assert r.sub_code_points["FXN"] == 8.0
    assert r.held_combined["PRD+FXN"] == 10.0  # 6+8 capped at +10


def test_upper_orange_held_9() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.TANDEM_NO_NMD,
        predictive=ExonDuplicationPredictiveEvidence(initial_points=3.0),
        mechanism_exon_relevance=_mer(GenccMechanism.ESTABLISHED, ExonRelevance.ALL),
        fxn_points=8.0,
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "CDS"
    assert r.sub_code_points["PRD"] == 3.0
    assert r.held_combined["PRD+FXN"] == 9.0  # 3+8 capped at +9


def test_gain_blue_fxn_is_na() -> None:
    # blue GAIN_NMD: FXN is NA -> fxn_points=8.0 is IGNORED; parent floors at -1 (PRD suppressed)
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.GAIN_NMD,
        fxn_points=8.0,  # must be ignored
        informative=_inf(B, 1),  # one benign -> INF -2.0
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "NUL"
    assert "FXN" not in r.sub_code_points  # FXN NA, not consumed
    assert "PRD+FXN" not in r.held_combined  # no held combine on a gain path
    assert r.sub_code_points["INF"] == -2.0
    assert r.parent_total == -1.0  # cap(-2, [-1, 6]) -> -1.0 (proves parent_lo=-1)


def test_gain_blue_inf_ceiling_6() -> None:
    # blue: PRD +4 (Established x All) + a big positive INF -> parent clamps to +6
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.GAIN_NMD,
        predictive=ExonDuplicationPredictiveEvidence(initial_points=4.0),
        mechanism_exon_relevance=_mer(GenccMechanism.ESTABLISHED, ExonRelevance.ALL),
        informative=_inf(P, 6),  # +2 first P + 5x+1 = +7 -> capped to +6 by inf_hi=6
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.sub_code_points["PRD"] == 4.0
    assert r.sub_code_points["INF"] == 6.0  # +7 tally clamped by inf_hi=6
    assert r.parent_total == 6.0  # cap(4+6, [-1, 6]) -> 6.0


def test_violet_gain_no_nmd_floor() -> None:
    # violet GAIN_NO_NMD: CDS_, FXN-NA, parent floors at -1 (PRD suppressed, benign INF)
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.GAIN_NO_NMD,
        fxn_points=8.0,  # ignored (FXN NA)
        informative=_inf(B, 1),  # INF -2.0
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "CDS"
    assert "FXN" not in r.sub_code_points
    assert r.parent_total == -1.0  # cap(-2, [-1, 6]) -> -1.0


# --- green: at least one breakpoint outside the CDS (SM 14) ------------------------------- #


def test_outside_cds_is_expert_assigned_and_can_be_pathogenic() -> None:
    # SM 14 green path: no table; the analyst assigns codes and points. No 0.0 ceiling.
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        expert_assigned=_expert((ExpertCode.SPL_PRD, 2.0), (ExpertCode.SPL_SPA, 3.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "SPL"  # inferred: every code is in one family
    assert r.sub_code_points == {"SPL_PRD": 2.0, "SPL_SPA": 3.0}
    assert r.parent_total == 5.0
    assert any("expert" in p for p in r.provenance)


def test_outside_cds_uses_the_captured_parent_code_for_mixed_families() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        parent_code=PfdParentCode.CDS,
        expert_assigned=_expert((ExpertCode.CDS_PRD, 1.0), (ExpertCode.SPL_SPA, 1.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "CDS"
    assert r.parent_total == 2.0


def test_outside_cds_mixed_families_without_parent_is_flagged() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        expert_assigned=_expert((ExpertCode.CDS_PRD, 1.0), (ExpertCode.SPL_SPA, 1.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code is None
    assert any("parent_code" in p for p in r.provenance)


def test_outside_cds_without_expert_codes_is_nd() -> None:
    a = ExonDuplicationAssessment(prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS)
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.sub_code_points == {}
    assert r.parent_total is None


def test_outside_cds_parent_held_in_the_generic_range() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        expert_assigned=_expert((ExpertCode.CDS_PRD, 6.0), (ExpertCode.CDS_FXN, 8.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_total == 10.0


def test_whole_gene_without_triplosensitivity_evidence_is_na() -> None:
    for trip in (None, Triplosensitivity.NO_EVIDENCE):
        a = ExonDuplicationAssessment(
            prediction_outcome=ExonDuplicationOutcome.WHOLE_GENE,
            predictive=ExonDuplicationPredictiveEvidence(triplosensitivity=trip),
        )
        r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
        assert r.parent_code == "CDS"
        assert r.parent_total is None
        assert r.sub_code_points == {}
        assert any("CDS_NA" in p for p in r.provenance)


def test_whole_gene_not_triplosensitive_takes_the_analysts_points_in_range() -> None:
    def score(pts: float | None) -> float | None:
        a = ExonDuplicationAssessment(
            prediction_outcome=ExonDuplicationOutcome.WHOLE_GENE,
            predictive=ExonDuplicationPredictiveEvidence(
                triplosensitivity=Triplosensitivity.NOT_TRIPLOSENSITIVE, initial_points=pts
            ),
        )
        return reference_score_exon_duplication(a, gene_disease_validity=MOD).parent_total

    assert score(-2.0) == -2.0
    assert score(-6.0) == -4.0  # held to the code list's -4.0 to -1.0
    assert score(0.0) == -1.0
    assert score(None) is None  # the analyst's points not captured: _ND


def test_whole_gene_known_triplosensitive_is_the_expert_path() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.WHOLE_GENE,
        parent_code=PfdParentCode.CDS,
        predictive=ExonDuplicationPredictiveEvidence(
            triplosensitivity=Triplosensitivity.KNOWN_TRIPLOSENSITIVE
        ),
        expert_assigned=[ExpertAssignedCode(code=ExpertCode.CDS_PRD, points=2.0)],
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.sub_code_points == {"CDS_PRD": 2.0}
    assert r.parent_total == 2.0


def test_all_outcomes_score_without_error() -> None:
    for outcome in ExonDuplicationOutcome:
        r = reference_score_exon_duplication(
            ExonDuplicationAssessment(prediction_outcome=outcome), gene_disease_validity=MOD
        )
        if outcome is ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS:
            assert r.parent_code is None  # no codes assigned yet
        else:
            assert r.parent_code in {"NUL", "CDS"}


def test_empty_is_all_nd() -> None:
    r = reference_score_exon_duplication(ExonDuplicationAssessment(), gene_disease_validity=MOD)
    assert r.sub_code_points == {}
    assert r.parent_total is None
