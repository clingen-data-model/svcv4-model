"""Reference (non-authoritative) scorer for the Missense splice path (SM 6, SPL_)."""

from __future__ import annotations

from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.missense import MissenseSpliceAssessment
from svcv4_model.scoring.pfd._spl_common import SplBranchSpec, score_spl_workflow
from svcv4_model.scoring.result import ScoreResult
from svcv4_model.splice import SplicePredictionOutcome

# SPA scales the PRD *up* here, so orange carries an explicit -1..+6 first held cap
# (SM 6, Oct 2026 draft; the floor was 0).
_ORANGE = SplBranchSpec(-1.0, 3.0, prd_spa_lo=-1.0, prd_spa_hi=6.0)

# The October 2026 SM 6 draft corrects the blue/violet parent caps to match SM 11/12:
# blue UNCERTAIN SPL_ -8..+10 (was -8..0); violet UNLIKELY SPL_FXN, held PRD+SPA+FXN and
# SPL_ all -8..0 (SPL_ was -8..+8).
_BRANCH: dict[SplicePredictionOutcome, SplBranchSpec] = {
    SplicePredictionOutcome.NMD_PREDICTED: SplBranchSpec(0.0, 3.0, prd_spa_lo=0.0, prd_spa_hi=6.0),
    SplicePredictionOutcome.FRAMESHIFT_NO_NMD: _ORANGE,
    SplicePredictionOutcome.SPLICE_NO_FRAMESHIFT: _ORANGE,
    SplicePredictionOutcome.UNCERTAIN: SplBranchSpec(0.0, 0.0, prd_spa_lo=-2.0, prd_spa_hi=2.0),
    SplicePredictionOutcome.UNLIKELY: SplBranchSpec(
        -1.0,
        0.0,
        prd_spa_lo=-3.0,
        prd_spa_hi=0.0,
        fxn_hi=0.0,
        prd_spa_fxn_hi=0.0,
        inf_hi=0.0,
        parent_hi=0.0,
    ),
}


def reference_score_missense_splice(
    assessment: MissenseSpliceAssessment,
    *,
    gene_disease_validity: GeneDiseaseValidity | None,
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) Missense splice-path (SPL_) total (SM 6).

    CSpec is authoritative. ``gene_disease_validity`` is required (the splice PRD uses SM 18).
    SPA is consumed raw (it scales the PRD *up* here). The violet path is benignity-only.
    """
    return score_spl_workflow(assessment, _BRANCH, gene_disease_validity=gene_disease_validity)
