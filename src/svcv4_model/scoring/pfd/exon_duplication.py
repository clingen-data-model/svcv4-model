"""Reference (non-authoritative) scorer for the Exon Duplication/Gain workflow (SM 14)."""

from __future__ import annotations

from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.exon_duplication import ExonDuplicationAssessment, ExonDuplicationOutcome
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
    # BREAKPOINT_OUTSIDE_CDS is analyst-assigned and WHOLE_GENE_NA all NA (both in the wrapper)
}
# SM 14 states no caps on the green path; the generic PFD parent range holds the sum.
_EXPERT_PARENT_LO, _EXPERT_PARENT_HI = -8.0, 10.0


def _score_expert(assessment: ExonDuplicationAssessment) -> ScoreResult:
    """SM 14 green path: record the analyst-assigned codes and points (no table, no 0.0 ceiling).

    The parent code is the captured ``parent_code``, else the one family every assigned code
    belongs to; mixed families without a captured parent are flagged.
    """
    label = ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS.value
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
            "set parent_code."
        )
    sub: dict[str, float] = {}
    for c in codes:
        sub[c.code.value] = sub.get(c.code.value, 0.0) + c.points
    total = cap(sum(sub.values()), _EXPERT_PARENT_LO, _EXPERT_PARENT_HI)
    detail = ", ".join(f"{k}={v}" for k, v in sub.items())
    prov.append(f"{label}: {detail} -> parent_total {total}")
    return ScoreResult(
        parent_code=parent,
        sub_code_points=sub,
        parent_total=total,
        provenance=prov,
        authoritative=False,
    )


def reference_score_exon_duplication(
    assessment: ExonDuplicationAssessment,
    *,
    gene_disease_validity: GeneDiseaseValidity | None,
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) Exon Duplication/Gain point total (SM 14).
    CSpec is authoritative. ``gene_disease_validity`` is required (pass explicit None for a
    not-classified / below-Moderate MDE). The gain table paths code functional data as NA
    (FXN skipped); a breakpoint outside the CDS is the green path, where the analyst-assigned
    codes and points are recorded; whole-gene duplication is CDS_NA (all steps not
    applicable).
    """
    if assessment.prediction_outcome == ExonDuplicationOutcome.WHOLE_GENE_NA:
        return ScoreResult(
            parent_code="CDS",
            parent_total=None,
            provenance=["WHOLE_GENE_NA: CDS_NA (evaluated, determined not applicable)"],
            authoritative=False,
        )
    if assessment.prediction_outcome == ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS:
        return _score_expert(assessment)
    return score_nul_cds_workflow(assessment, _BRANCH, gene_disease_validity=gene_disease_validity)
