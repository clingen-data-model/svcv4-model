"""Reference (non-authoritative) scorer for the Exon Duplication/Gain workflow (SM 14)."""

from __future__ import annotations

from dataclasses import replace

from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.exon_duplication import (
    ExonDuplicationAssessment,
    ExonDuplicationOutcome,
    Triplosensitivity,
    exon_duplication_outcome,
)
from svcv4_model.scoring.pfd._common import BranchSpec, score_nul_cds_workflow
from svcv4_model.scoring.primitives import cap
from svcv4_model.scoring.result import ScoreResult

_BRANCH: dict[ExonDuplicationOutcome, BranchSpec] = {
    # tandem paths consume FXN (SM 20)
    ExonDuplicationOutcome.TANDEM_NMD: BranchSpec("NUL", 0.0, 6.0, held_hi=10.0),
    ExonDuplicationOutcome.TANDEM_NO_NMD: BranchSpec("CDS", 0.0, 3.0, held_hi=9.0),
    # gain paths: FXN is NA (not considered)
    ExonDuplicationOutcome.GAIN_NMD: BranchSpec(
        "NUL", 0.0, 4.0, fxn_na=True, parent_lo=-1.0, parent_hi=6.0, inf_hi=6.0
    ),
    ExonDuplicationOutcome.GAIN_NO_NMD: BranchSpec(
        "CDS", 0.0, 2.0, fxn_na=True, parent_lo=-1.0, parent_hi=6.0, inf_hi=6.0
    ),
    # whole gene: CDS_PRD 0.0, or -1.0 to -4.0 when not triplosensitive (no SM 18 on negatives);
    # FXN via CDS_FXN, INF via CDS_INF. SM 14 states no held/parent caps, so the generic ones apply.
    ExonDuplicationOutcome.WHOLE_GENE: BranchSpec("CDS", -4.0, 0.0),
    # BREAKPOINT_OUTSIDE_CDS is expert-assigned (handled in the wrapper)
}
_NOT_TRIPLO_LO, _NOT_TRIPLO_HI = -4.0, -1.0
# SM 14 states no caps on the expert paths; the generic PFD parent range holds the sum.
_EXPERT_PARENT_LO, _EXPERT_PARENT_HI = -8.0, 10.0


def _score_expert(assessment: ExonDuplicationAssessment, label: str) -> ScoreResult:
    """SM 14 expert path: record the analyst-assigned codes and points (no table, no 0.0 ceiling).

    The parent code is the captured ``parent_code``, else the one family every assigned code
    belongs to; mixed families without a captured parent are flagged (an open question for the
    authors, as are the caps).
    """
    prov = [
        f"{label}: expert-assigned path (SM 14 gives no table; the analyst assigns codes and "
        "points, erring toward zero). Caps are not stated; the generic parent range "
        f"[{_EXPERT_PARENT_LO}, {_EXPERT_PARENT_HI}] holds the sum."
    ]
    codes = assessment.expert_assigned
    families = {c.code.value.split("_")[0] for c in codes}
    if assessment.parent_code is not None:
        parent: str | None = assessment.parent_code.value
    elif len(families) == 1:
        parent = next(iter(families))
    else:
        parent = None
    if not codes:
        prov.append(f"{label}: _ND (no expert_assigned codes captured)")
        return ScoreResult(parent_code=parent, provenance=prov, authoritative=False)
    if parent is None:
        prov.append(
            f"{label}: codes span families {sorted(families)} and no parent_code is captured; "
            "set parent_code (whether one VBC may mix families is an open question)."
        )
    sub: dict[str, float] = {}
    for c in codes:
        sub[c.code.value] = sub.get(c.code.value, 0.0) + c.points
    raw = sum(sub.values())
    total = cap(raw, _EXPERT_PARENT_LO, _EXPERT_PARENT_HI)
    detail = ", ".join(f"{k}={v}" for k, v in sub.items())
    prov.append(f"{label}: {detail} -> parent_total {total}")
    return ScoreResult(
        parent_code=parent,
        sub_code_points=sub,
        parent_total=total,
        provenance=prov,
        authoritative=False,
    )


def _whole_gene_initial(
    assessment: ExonDuplicationAssessment, prov: list[str]
) -> ExonDuplicationAssessment:
    """Set the whole-gene CDS_PRD initial points from the triplosensitivity evidence."""
    pred = assessment.predictive
    triplo = pred.triplosensitivity if pred else None
    initial = pred.initial_points if pred else None
    if triplo == Triplosensitivity.NO_EVIDENCE:
        pts: float | None = 0.0
        prov.append("WHOLE_GENE: CDS_PRD 0.0 (no evidence of triplosensitivity; SM 14)")
    elif triplo == Triplosensitivity.NOT_TRIPLOSENSITIVE:
        if initial is None:
            pts = None
            prov.append(
                "WHOLE_GENE: not triplosensitive -> the analyst assigns CDS_PRD -1.0 to -4.0; "
                "no initial_points captured."
            )
        else:
            pts = cap(initial, _NOT_TRIPLO_LO, _NOT_TRIPLO_HI)
            note = "" if pts == initial else f" (captured {initial} held in range)"
            prov.append(
                f"WHOLE_GENE: not triplosensitive -> CDS_PRD {pts}, analyst-assigned in "
                f"-1.0 to -4.0{note}"
            )
    else:  # not captured
        pts = initial
        prov.append(f"WHOLE_GENE: triplosensitivity not captured; initial_points {initial}")
    if pred is None:
        return assessment
    return assessment.model_copy(
        update={"predictive": pred.model_copy(update={"initial_points": pts})}
    )


def reference_score_exon_duplication(
    assessment: ExonDuplicationAssessment,
    *,
    gene_disease_validity: GeneDiseaseValidity | None,
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) Exon Duplication/Gain point total (SM 14,
    October 2026 draft). CSpec is authoritative. ``gene_disease_validity`` is required (pass
    explicit None for a not-classified / below-Moderate MDE).

    The path is ``prediction_outcome``, or derived from the predictive inputs when not
    captured (keyed on "both breakpoints inside the CDS"). The gain table paths code functional
    data as NA. A breakpoint outside the CDS, or a known triplosensitive whole gene, is an
    expert path: the analyst-assigned codes and points are recorded. A whole-gene duplication
    scores CDS_PRD 0.0, or -1.0 to -4.0 when the gene is not triplosensitive.
    """
    outcome = assessment.prediction_outcome or exon_duplication_outcome(assessment.predictive)
    prov: list[str] = []
    if assessment.prediction_outcome is None and outcome is not None:
        prov.append(f"path {outcome.value} derived from the predictive inputs (SM 14)")
        assessment = assessment.model_copy(update={"prediction_outcome": outcome})
    if outcome == ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS:
        r = _score_expert(assessment, outcome.value)
    elif outcome == ExonDuplicationOutcome.WHOLE_GENE and (
        assessment.predictive is not None
        and assessment.predictive.triplosensitivity == Triplosensitivity.KNOWN_TRIPLOSENSITIVE
    ):
        r = _score_expert(assessment, "WHOLE_GENE (known triplosensitive)")
    else:
        if outcome == ExonDuplicationOutcome.WHOLE_GENE:
            assessment = _whole_gene_initial(assessment, prov)
        r = score_nul_cds_workflow(assessment, _BRANCH, gene_disease_validity=gene_disease_validity)
    if not prov:
        return r
    return replace(r, provenance=[*prov, *r.provenance])
