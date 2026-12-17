"""Reference (non-authoritative) scorer for regulatory and non-coding RNA gene variants (SM 17).

Covers the four scored SM 17 paths (November 2026 review version): promoter/UTR (violet, ``REG_``),
distal CRE (green, ``REG_`` by expert judgement), whole-gene ncRNA deletion (yellow, the SM 13
whole-gene ``NUL_`` path reused unchanged) and other ncRNA-gene variants (orange, ``NCG_``).
All run the shared NUL_/CDS_ pipeline; only the initial points and caps differ. The points
and caps are the code list's.
"""

from __future__ import annotations

from dataclasses import replace

from svcv4_model.assessment import RULESETS
from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.mechanism import GenccMechanism, MechanismExonRelevanceEvidence
from svcv4_model.regulatory_noncoding import (
    REG_PRD_INITIAL_CRITERIA,
    RegulatoryImpactCriterion,
    RegulatoryNoncodingAssessment,
    RegulatoryNoncodingOutcome,
    RegulatoryNoncodingPredictiveEvidence,
    first_regulatory_row,
)
from svcv4_model.scoring.pfd._common import BranchSpec, score_nul_cds_workflow
from svcv4_model.scoring.pfd.exon_deletion import WHOLE_GENE_BRANCH
from svcv4_model.scoring.result import ScoreResult

_O = RegulatoryNoncodingOutcome


def _params(code: str) -> dict:
    return RULESETS[f"svcv4:{code}:4.0"].params


def _rows(code: str, table: str) -> list[dict]:
    return _params(code)["path_tables"][table]


_REG_ROWS = _rows("REG_PRD_INIT", "regulatory.violet")
_NCG_ROWS = _rows("NCG_PRD_INIT", "noncoding_gene.orange")


def _branch(fam: str, rows: list[dict]) -> BranchSpec:
    """PRD runs 0 up to the family's top initial row (no row is negative); the held PRD+FXN
    and INF caps are the code list's."""
    return BranchSpec(
        fam,
        0.0,
        max(float(r["points"]) for r in rows),
        held_hi=float(_params(f"{fam}_PRD_FXN")["cap_max"]),
        inf_lo=float(_params(f"{fam}_INF")["cap_min"]),
        inf_hi=float(_params(f"{fam}_INF")["cap_max"]),
    )


# PRD+FXN is held at -8.0..+9.0 per the SM 17 figures (the text gives +10.0 in two places).
BRANCHES: dict[RegulatoryNoncodingOutcome, BranchSpec] = {
    _O.PROXIMAL_REGULATORY: _branch("REG", _REG_ROWS),
    _O.DISTAL_CRE: _branch("REG", _REG_ROWS),
    _O.NCRNA_WHOLE_GENE: WHOLE_GENE_BRANCH,
    _O.NCRNA_OTHER: _branch("NCG", _NCG_ROWS),
}

_WHOLE_GENE_INITIAL = float(_rows("NUL_PRD_INIT", "noncoding_gene.whole_gene")[0]["points"])
_VUS_LOW_UPPER = 2.0  # SM 1: VUS-Low is (-1, +2)
_GDV_MODERATE_PLUS = frozenset(
    {GeneDiseaseValidity.DEFINITIVE, GeneDiseaseValidity.STRONG, GeneDiseaseValidity.MODERATE}
)


def regulatory_initial_points(
    criteria: list[RegulatoryImpactCriterion],
) -> tuple[RegulatoryImpactCriterion | None, float]:
    """``(criterion, points)`` for the first SM 17 Figure 4 row that applies, top to bottom;
    ``(None, 0.0)`` when none does. The points are the code list's ``regulatory.violet`` rows.
    """
    i = first_regulatory_row(criteria)
    return REG_PRD_INITIAL_CRITERIA[i], float(_REG_ROWS[i]["points"])


def reference_score_regulatory_noncoding(
    assessment: RegulatoryNoncodingAssessment,
    *,
    gene_disease_validity: GeneDiseaseValidity | None,
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) SM 17 point total. CSpec is authoritative.

    - **Violet (REG):** initial points from the first applicable Figure 4 row (when
      ``regulatory_criteria`` is captured), else the captured ``initial_points``; never
      negative. Then the mechanism × region-relevance matrix (positive points only), FXN,
      the held PRD+FXN (cap -8..+9), INF (cap ±8), parent cap -8..+10.
    - **Green (distal CRE):** NA unless the CRE–gene link is validated and gene–disease
      validity is Moderate or stronger; then the expert's points run the violet pipeline.
    - **Yellow (whole-gene ncRNA deletion):** the SM 13 whole-gene NUL_ path: +10.0 ×
      mechanism only.
    - **Orange (NCG):** +2.0 for an implicated critical motif, structure or region, else 0.0;
      no in-silico option; held PRD+FXN cap -8..+9, INF cap ±3, parent cap -8..+10.

    A mechanism inconsistent with the direction of effect scores 0% of the initial points.
    ``gene_disease_validity`` is required (pass explicit None for a below-Moderate MDE).
    """
    outcome = assessment.prediction_outcome
    if outcome == _O.DISTAL_CRE:
        reason = _distal_cre_gate(assessment, gene_disease_validity)
        if reason is not None:
            return ScoreResult(provenance=[reason])

    prov: list[str] = []
    a = _with_initial_points(assessment, prov)
    a = _with_effect_direction(a, prov)
    r = score_nul_cds_workflow(a, BRANCHES, gene_disease_validity=gene_disease_validity)

    notes: list[str] = []
    if r.parent_code in ("REG", "NCG"):
        if "PRD+FXN" in r.held_combined:
            notes.append(
                f"held PRD+FXN cap {BRANCHES[outcome].held_hi} is the SM 17 figure value; the "
                "text gives +10.0 in two places (open question)"
            )
        if r.parent_total is not None and r.parent_total >= _VUS_LOW_UPPER:
            notes.append(
                "NOTE: SM 17 guidance — most regulatory and non-coding variants should not "
                "exceed VUS-Low; this is guidance, not a cap"
            )
    if assessment.overlaps_coding_sequence:
        notes.append(
            "NOTE: the VBC overlaps coding sequence; score the coding path(s) too and keep the "
            "higher result (reference_keep_higher_pathogenicity)"
        )
    return replace(r, provenance=[*prov, *r.provenance, *notes])


def reference_keep_higher_pathogenicity(
    regulatory: ScoreResult, coding: ScoreResult
) -> ScoreResult:
    """Keep the higher of two path results for a VBC that overlaps coding sequence (SM 17).

    A path with no total never wins over a scored one; a tie keeps the coding path. The kept
    result's provenance records both totals.
    """

    def total(r: ScoreResult) -> float:
        return r.parent_total if r.parent_total is not None else float("-inf")

    kept = regulatory if total(regulatory) > total(coding) else coding
    note = (
        f"coding overlap (SM 17): {regulatory.parent_code} total {regulatory.parent_total} vs "
        f"{coding.parent_code} total {coding.parent_total}; kept {kept.parent_code} (the "
        "higher; a tie keeps the coding path)"
    )
    return replace(kept, provenance=[note, *kept.provenance])


def _distal_cre_gate(
    assessment: RegulatoryNoncodingAssessment, gdv: GeneDiseaseValidity | None
) -> str | None:
    if assessment.cre_gene_link_validated is not True:
        return (
            "REG: NA — distal CRE without a validated link to the target gene "
            f"(cre_gene_link_validated={assessment.cre_gene_link_validated})"
        )
    if gdv not in _GDV_MODERATE_PLUS:
        return f"REG: NA — distal CRE needs Moderate+ gene–disease validity (got {gdv})"
    return None


def _with_initial_points(
    assessment: RegulatoryNoncodingAssessment, prov: list[str]
) -> RegulatoryNoncodingAssessment:
    pred = assessment.predictive
    outcome = assessment.prediction_outcome
    if outcome is None:
        return assessment
    captured = pred.initial_points if pred else None
    pts: float | None = captured

    if outcome == _O.NCRNA_WHOLE_GENE:
        pts = _WHOLE_GENE_INITIAL
        prov.append(f"PRD initial: {pts} — whole-gene ncRNA deletion (SM 13 whole-gene path)")
    elif outcome == _O.NCRNA_OTHER:
        insilico = RegulatoryImpactCriterion.PREDICTED_DAMAGING
        if pred and pred.regulatory_criteria and insilico in pred.regulatory_criteria:
            prov.append("NOTE: in-silico prediction earns nothing for an ncRNA gene (SM 17)")
        if pred and pred.ncrna_critical_region_implicated is not None:
            row = _NCG_ROWS[0 if pred.ncrna_critical_region_implicated else 1]
            pts = float(row["points"])
            prov.append(
                f"PRD initial: {pts} — critical motif/structure/region implicated="
                f"{pred.ncrna_critical_region_implicated} (SM 17 Figure 12)"
            )
    elif pred and pred.regulatory_criteria is not None:  # violet / green
        criterion, pts = regulatory_initial_points(pred.regulatory_criteria)
        label = criterion.value if criterion else "no predicted or benign impact"
        prov.append(f"PRD initial: {pts} from the first applicable row ({label}; SM 17 Figure 4)")

    if pts is None:
        return assessment
    if pts < 0.0:
        prov.append(
            f"PRD initial {pts} → 0.0: regulatory/ncRNA predictive points are never negative"
        )
        pts = 0.0
    if captured is not None and captured != pts and outcome != _O.DISTAL_CRE:
        prov.append(f"NOTE: captured initial_points {captured} replaced by {pts}")
    base = pred if pred is not None else RegulatoryNoncodingPredictiveEvidence()
    return assessment.model_copy(
        update={"predictive": base.model_copy(update={"initial_points": pts})}
    )


def _with_effect_direction(
    assessment: RegulatoryNoncodingAssessment, prov: list[str]
) -> RegulatoryNoncodingAssessment:
    pred = assessment.predictive
    if pred is None or pred.mechanism_consistent_with_effect is not False:
        return assessment
    mer = assessment.mechanism_exon_relevance or MechanismExonRelevanceEvidence()
    prov.append("mechanism inconsistent with the direction of effect → the 0% column")
    return assessment.model_copy(
        update={
            "mechanism_exon_relevance": mer.model_copy(
                update={"gencc_mechanism": GenccMechanism.UNCERTAIN}
            )
        }
    )
