"""Reference (non-authoritative) scorer for the Single/Multi-Exon Deletion workflow (SM 13)."""

from __future__ import annotations

from dataclasses import replace

from svcv4_model.assessment import RULESETS
from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.exon_deletion import (
    BLUE_INITIAL_ROWS,
    ExonDeletionAssessment,
    ExonDeletionOutcome,
    ExonDeletionPredictiveEvidence,
    first_applicable_row,
)
from svcv4_model.scoring.pfd._common import BranchSpec, score_nul_cds_workflow
from svcv4_model.scoring.result import ScoreResult

_BRANCH: dict[ExonDeletionOutcome, BranchSpec] = {
    # whole-gene: +10, mechanism-only SM 18 (exon-relevance axis removed)
    ExonDeletionOutcome.WHOLE_GENE: BranchSpec(
        "NUL", 0.0, 10.0, held_hi=10.0, sm18_mechanism_only=True
    ),
    ExonDeletionOutcome.SUBGENIC_NMD: BranchSpec("NUL", 0.0, 6.0, held_hi=10.0),
    ExonDeletionOutcome.SUBGENIC_NO_NMD: BranchSpec("CDS", 0.0, 6.0, held_hi=9.0),
    ExonDeletionOutcome.START_CODON_NO_ALT_START: BranchSpec("NUL", 0.0, 6.0, held_hi=10.0),
    ExonDeletionOutcome.START_CODON_ALT_START_UNPROVEN: BranchSpec("CDS", 0.0, 6.0, held_hi=9.0),
    # grey: PRD -1.0 (SM 18 no-op), benignity-only held/parent/INF ceilings = 0
    ExonDeletionOutcome.START_CODON_ALT_START_FUNCTIONAL: BranchSpec(
        "CDS", -1.0, 0.0, held_hi=0.0, parent_hi=0.0, inf_hi=0.0
    ),
}

# The whole-gene NUL_ path, reused unchanged for a whole-gene ncRNA deletion (SM 17).
WHOLE_GENE_BRANCH = _BRANCH[ExonDeletionOutcome.WHOLE_GENE]


def reference_score_exon_deletion(
    assessment: ExonDeletionAssessment,
    *,
    gene_disease_validity: GeneDiseaseValidity | None,
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) Exon Deletion point total (SM 13, six branches).
    CSpec is authoritative. ``gene_disease_validity`` is required (pass explicit None for a
    not-classified / below-Moderate MDE). The whole-gene branch applies SM 18 mechanism-only
    (exon-relevance removed); the grey functional-alt-start branch is benignity-only. On the
    blue branch the initial points come from the FIRST applicable row of the SM 13 table (read
    top to bottom), when the protein fraction or critical-domain impact is captured.
    """
    prov: list[str] = []
    if assessment.prediction_outcome == ExonDeletionOutcome.START_CODON_ALT_START_UNPROVEN:
        assessment = _blue_initial_points(assessment, prov)
    r = score_nul_cds_workflow(assessment, _BRANCH, gene_disease_validity=gene_disease_validity)
    if not prov:
        return r
    return replace(r, provenance=[*prov, *r.provenance])


def _has_table_inputs(p: ExonDeletionPredictiveEvidence) -> bool:
    return p.protein_fraction_removed is not None or p.critical_domain_impact is not None


def _blue_initial_points(
    assessment: ExonDeletionAssessment, prov: list[str]
) -> ExonDeletionAssessment:
    """Blue path: derive the initial points from the first applicable SM 13 Figure 14 row.

    Used when the table inputs (protein fraction, critical-domain impact) are captured; the
    derived value replaces any captured ``initial_points``. Without the inputs the captured
    ``initial_points`` stand.
    """
    pred = assessment.predictive
    if pred is None or not _has_table_inputs(pred):
        return assessment
    hit = first_applicable_row(BLUE_INITIAL_ROWS, pred)
    if hit is None:  # pragma: no cover - the last blue row always applies
        return assessment
    label, _ = hit
    # the points are the code list's: CDS_PRD_INIT's exon_deletion.blue rows, in the same order
    row = [r[0] for r in BLUE_INITIAL_ROWS].index(label)
    pts = float(
        RULESETS["svcv4:CDS_PRD_INIT:4.0"].params["path_tables"]["exon_deletion.blue"][row][
            "points"
        ]
    )
    prov.append(f"PRD initial (blue): {pts} from the first applicable row ({label}; SM 13)")
    if pred.initial_points is not None and pred.initial_points != pts:
        prov.append(f"NOTE: captured initial_points {pred.initial_points} replaced by {pts}")
    return assessment.model_copy(
        update={"predictive": pred.model_copy(update={"initial_points": pts})}
    )
