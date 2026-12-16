"""SM 13 blue path (start exon deleted, potential alternative start; November 2026 review version).

The blue initial-points table is read top to bottom and the FIRST row that applies scores, not
the highest-scoring row. Each row is "protein fraction OR critical-domain impact".
"""

from __future__ import annotations

import pytest

from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.exon_deletion import (
    BLUE_INITIAL_ROWS,
    CriticalDomainImpact,
    ExonDeletionAssessment,
    ExonDeletionOutcome,
    ExonDeletionPredictiveEvidence,
    first_applicable_row,
)
from svcv4_model.mechanism import ExonRelevance, GenccMechanism, MechanismExonRelevanceEvidence
from svcv4_model.scoring import reference_score_exon_deletion

MOD = GeneDiseaseValidity.MODERATE
D = CriticalDomainImpact


def _blue(**kw: object) -> ExonDeletionAssessment:
    return ExonDeletionAssessment(
        prediction_outcome=ExonDeletionOutcome.START_CODON_ALT_START_UNPROVEN,
        predictive=ExonDeletionPredictiveEvidence(**kw),
        mechanism_exon_relevance=MechanismExonRelevanceEvidence(
            gencc_mechanism=GenccMechanism.ESTABLISHED, exon_relevance=ExonRelevance.ALL
        ),
    )


@pytest.mark.parametrize(
    ("fraction", "domain", "expected"),
    [
        (0.6, None, 6.0),
        (0.05, D.ENTIRE, 6.0),
        (0.3, None, 4.0),
        (0.05, D.PORTION, 4.0),
        (0.15, None, 2.0),
        (0.05, D.SOME_EVIDENCE, 2.0),
        (0.05, None, 0.0),
        (0.05, D.UNKNOWN, 0.0),
        (0.3, D.ENTIRE, 6.0),  # row 1 is reached first through the domain criterion
    ],
)
def test_blue_rows(fraction: float, domain: CriticalDomainImpact | None, expected: float) -> None:
    r = reference_score_exon_deletion(
        _blue(protein_fraction_removed=fraction, critical_domain_impact=domain),
        gene_disease_validity=MOD,
    )
    assert r.sub_code_points["PRD"] == expected


def test_first_applicable_row_is_not_the_highest() -> None:
    # The evaluator takes the first row whose condition holds, even if a later row scores more.
    rows = (("low first", lambda _p: True, 0.0), ("high later", lambda _p: True, 6.0))
    label, pts = first_applicable_row(rows, ExonDeletionPredictiveEvidence())
    assert (label, pts) == ("low first", 0.0)


def test_blue_rows_are_in_figure_order() -> None:
    assert [pts for _label, _cond, pts in BLUE_INITIAL_ROWS] == [6.0, 4.0, 2.0, 0.0]


def test_blue_rows_override_captured_initial_points() -> None:
    r = reference_score_exon_deletion(
        _blue(protein_fraction_removed=0.3, initial_points=6.0), gene_disease_validity=MOD
    )
    assert r.sub_code_points["PRD"] == 4.0
    assert any("first applicable row" in p for p in r.provenance)
    assert any("captured initial_points 6.0" in p for p in r.provenance)


def test_blue_without_table_inputs_uses_captured_initial_points() -> None:
    r = reference_score_exon_deletion(_blue(initial_points=2.0), gene_disease_validity=MOD)
    assert r.sub_code_points["PRD"] == 2.0


def test_other_branches_ignore_the_blue_table() -> None:
    a = ExonDeletionAssessment(
        prediction_outcome=ExonDeletionOutcome.SUBGENIC_NMD,
        predictive=ExonDeletionPredictiveEvidence(
            initial_points=6.0, protein_fraction_removed=0.05
        ),
        mechanism_exon_relevance=MechanismExonRelevanceEvidence(
            gencc_mechanism=GenccMechanism.ESTABLISHED, exon_relevance=ExonRelevance.ALL
        ),
    )
    assert reference_score_exon_deletion(a, gene_disease_validity=MOD).sub_code_points["PRD"] == 6.0


def test_blue_rows_match_the_code_list() -> None:
    """The blue rows are CDS_PRD_INIT's exon_deletion.blue table, row for row."""
    from svcv4_model.assessment import RULESETS

    table = RULESETS["svcv4:CDS_PRD_INIT:4.0"].params["path_tables"]["exon_deletion.blue"]
    assert [r["points"] for r in table] == [pts for _label, _cond, pts in BLUE_INITIAL_ROWS]
