"""Tests for the SVCv4 Single/Multi-Exon Duplication/Gain (NUL_/CDS_) workflow model."""

from __future__ import annotations

import pytest

from svcv4_model.exon_duplication import (
    ExonDuplicationAssessment,
    ExonDuplicationOutcome,
    ExonDuplicationPredictiveEvidence,
    ExpertAssignedCode,
    ExpertCode,
    Triplosensitivity,
    exon_duplication_outcome,
)
from svcv4_model.functional import FunctionalAssayEvidence, ProteinFunctionalAssay
from svcv4_model.informative import (
    InformativeVariant,
    InformativeVariantsEvidence,
    VariantClassification,
)
from svcv4_model.mechanism import ExonRelevance, MechanismExonRelevanceEvidence
from svcv4_model.pfd import PfdParentCode


def _maximal_assessment() -> ExonDuplicationAssessment:
    return ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.TANDEM_NMD,
        parent_code=PfdParentCode.NUL,
        predictive=ExonDuplicationPredictiveEvidence(
            basis="Molecularly-proven tandem duplication; PTC >50 bp upstream (NMD)",
            initial_points=6.0,
            molecularly_tandem=True,
            nmd_predicted=True,
            both_breakpoints_inside_cds=True,
            orf_fraction_duplicated=0.4,
            duplicated_domain_critical=False,
            adjusted_points=6.0,
        ),
        mechanism_exon_relevance=MechanismExonRelevanceEvidence(
            exon_relevance=ExonRelevance.ALL,
        ),
        functional=FunctionalAssayEvidence(protein_assays=[ProteinFunctionalAssay()]),
        informative=InformativeVariantsEvidence(
            variants=[
                InformativeVariant(
                    id="clinvar:VCV000000131",
                    classification=VariantClassification.PATHOGENIC,
                )
            ]
        ),
        prd_points=6.0,
        fxn_points=2.0,
        inf_points=1.0,
        prd_fxn_combined=8.0,
        parent_total=9.0,
    )


def _outside_cds_assessment() -> ExonDuplicationAssessment:
    """The green (BREAKPOINT_OUTSIDE_CDS) path: expert-assigned codes and points."""
    return ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        parent_code=PfdParentCode.CDS,
        predictive=ExonDuplicationPredictiveEvidence(
            basis="Not proven tandem; one breakpoint in the 5' UTR",
            molecularly_tandem=False,
            both_breakpoints_inside_cds=False,
        ),
        expert_assigned=[
            ExpertAssignedCode(code=ExpertCode.CDS_PRD, points=1.0, rationale="analyst"),
        ],
        informative=InformativeVariantsEvidence(
            variants=[
                InformativeVariant(
                    id="clinvar:VCV000000132",
                    classification=VariantClassification.BENIGN,
                )
            ]
        ),
        prd_points=0.0,
        inf_points=-2.0,
        parent_total=-2.0,
    )


def _tandem_no_nmd_assessment() -> ExonDuplicationAssessment:
    """The upper-orange (TANDEM_NO_NMD) branch: CDS_ with populated functional + held combined."""
    return ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.TANDEM_NO_NMD,
        parent_code=PfdParentCode.CDS,
        predictive=ExonDuplicationPredictiveEvidence(
            basis="Tandem, in-frame elongation; >50% of ORF duplicated",
            initial_points=3.0,
            molecularly_tandem=True,
            nmd_predicted=False,
            both_breakpoints_inside_cds=True,
            orf_fraction_duplicated=0.6,
            adjusted_points=3.0,
        ),
        mechanism_exon_relevance=MechanismExonRelevanceEvidence(
            exon_relevance=ExonRelevance.MOST,
        ),
        functional=FunctionalAssayEvidence(protein_assays=[ProteinFunctionalAssay()]),
        informative=InformativeVariantsEvidence(
            variants=[
                InformativeVariant(
                    id="clinvar:VCV000000133",
                    classification=VariantClassification.LIKELY_PATHOGENIC,
                )
            ]
        ),
        prd_points=3.0,
        fxn_points=2.0,
        inf_points=1.0,
        prd_fxn_combined=5.0,
        parent_total=6.0,
    )


def test_assessment_round_trips_json() -> None:
    original = _maximal_assessment()
    rehydrated = ExonDuplicationAssessment.model_validate(original.model_dump(mode="json"))
    assert rehydrated == original


def test_tandem_no_nmd_assessment_round_trips_json() -> None:
    original = _tandem_no_nmd_assessment()
    rehydrated = ExonDuplicationAssessment.model_validate(original.model_dump(mode="json"))
    assert rehydrated == original
    assert rehydrated.parent_code is PfdParentCode.CDS
    assert rehydrated.functional is not None
    assert rehydrated.prd_fxn_combined == 5.0


def test_outside_cds_assessment_round_trips_json() -> None:
    original = _outside_cds_assessment()
    rehydrated = ExonDuplicationAssessment.model_validate(original.model_dump(mode="json"))
    assert rehydrated == original
    assert rehydrated.parent_code is PfdParentCode.CDS
    assert rehydrated.functional is None


def test_assessment_is_permissive_when_empty() -> None:
    empty = ExonDuplicationAssessment()
    assert empty.prediction_outcome is None
    assert empty.parent_code is None
    assert empty.predictive is None
    assert empty.mechanism_exon_relevance is None
    assert empty.functional is None
    assert empty.informative is None
    assert empty.parent_total is None


def test_assessment_forbids_extra() -> None:
    with pytest.raises(ValueError):
        ExonDuplicationAssessment(not_a_field=1)


def test_predictive_forbids_extra() -> None:
    with pytest.raises(ValueError):
        ExonDuplicationPredictiveEvidence(not_a_field=1)


def test_prediction_outcome_values_round_trip() -> None:
    for outcome in ExonDuplicationOutcome:
        assert ExonDuplicationAssessment(prediction_outcome=outcome).prediction_outcome is outcome


def test_parent_code_accepts_nul_and_cds() -> None:
    for code in (PfdParentCode.NUL, PfdParentCode.CDS):
        assert ExonDuplicationAssessment(parent_code=code).parent_code is code


def test_importable_from_package_root() -> None:
    import svcv4_model

    for name in (
        "ExonDuplicationAssessment",
        "ExonDuplicationOutcome",
        "ExonDuplicationPredictiveEvidence",
        "ExpertAssignedCode",
        "ExpertCode",
        "Triplosensitivity",
    ):
        assert name in svcv4_model.__all__


def _outcome(**kw: object) -> ExonDuplicationOutcome | None:
    return exon_duplication_outcome(ExonDuplicationPredictiveEvidence(**kw))


def test_outcome_is_keyed_on_both_breakpoints_inside_cds() -> None:
    # SM 14 (October 2026 draft): one criterion for tandem and gain alike.
    o = ExonDuplicationOutcome
    inside = {"both_breakpoints_inside_cds": True}
    assert _outcome(molecularly_tandem=True, nmd_predicted=True, **inside) == o.TANDEM_NMD
    assert _outcome(molecularly_tandem=True, nmd_predicted=False, **inside) == o.TANDEM_NO_NMD
    assert _outcome(molecularly_tandem=False, nmd_predicted=True, **inside) == o.GAIN_NMD
    assert _outcome(molecularly_tandem=False, nmd_predicted=False, **inside) == o.GAIN_NO_NMD
    # tandem or gain with a breakpoint outside the CDS -> the green expert path
    for tandem in (True, False, None):
        assert (
            _outcome(molecularly_tandem=tandem, both_breakpoints_inside_cds=False)
            == o.BREAKPOINT_OUTSIDE_CDS
        )
    assert _outcome(whole_gene=True, both_breakpoints_inside_cds=False) == o.WHOLE_GENE


def test_outcome_needs_the_keying_inputs() -> None:
    assert exon_duplication_outcome(None) is None
    assert _outcome(molecularly_tandem=True, nmd_predicted=True) is None
    assert _outcome(both_breakpoints_inside_cds=True, molecularly_tandem=True) is None


def test_triplosensitivity_values() -> None:
    assert {t.value for t in Triplosensitivity} == {
        "NO_EVIDENCE",
        "NOT_TRIPLOSENSITIVE",
        "KNOWN_TRIPLOSENSITIVE",
    }


def test_expert_code_excludes_case_level_codes() -> None:
    # CLN_* evidence for same-breakpoint individuals is captured as Cases, not here.
    assert not any(c.value.startswith("CLN") for c in ExpertCode)
    with pytest.raises(ValueError):
        ExpertAssignedCode(code="CLN_AFF", points=1.0)
