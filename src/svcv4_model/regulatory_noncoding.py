"""SVCv4 PFD — Regulatory and Non-coding RNA Gene variants (``REG_`` / ``NCG_``, SM 17).

SM 17 (October 2026 draft) scores three groups of variants:

- variants in a **promoter** or **UTR** (the violet path) and in a **distal cis-regulatory
  element** (the green path, expert-judged) → ``REG_``;
- variants inside a **non-coding RNA gene** → ``NCG_`` (the orange path), except a
  **whole-gene deletion** of the ncRNA gene, which reuses the SM 13 whole-gene ``NUL_`` path
  unchanged (the yellow path).

Variants that overlap coding sequence are scored on the coding path(s) **and** here, and the
higher result is kept. Splice-affecting variants in UTR introns or ncRNA genes go to the
splice workflows (SM 11 / SM 12); multi-gene deletions go to the CNV standards. Those exits
are not scored here.

One entity covers the four scored paths, parameterized by ``prediction_outcome``. It mirrors
the NUL_/CDS_ assessment shape and reuses the SM 18/19/20 submodules.
"""

from __future__ import annotations

from collections.abc import Iterable
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field

from svcv4_model.functional import FunctionalAssayEvidence
from svcv4_model.informative import InformativeVariantsEvidence
from svcv4_model.mechanism import MechanismExonRelevanceEvidence
from svcv4_model.pfd import PfdParentCode


class RegulatoryNoncodingOutcome(StrEnum):
    """Which SM 17 path applies to the VBC.

    ``PROXIMAL_REGULATORY`` (violet): promoter of a coding or ncRNA gene, or a UTR → ``REG_``.
    ``DISTAL_CRE`` (green): an enhancer, repressor or insulator → ``REG_`` by expert judgement,
    gated on a validated CRE–gene link and Moderate+ gene–disease validity.
    ``NCRNA_WHOLE_GENE`` (yellow): whole-gene deletion of an ncRNA gene → ``NUL_`` (SM 13).
    ``NCRNA_OTHER`` (orange): any other ncRNA-gene variant → ``NCG_``.
    """

    PROXIMAL_REGULATORY = "PROXIMAL_REGULATORY"
    DISTAL_CRE = "DISTAL_CRE"
    NCRNA_WHOLE_GENE = "NCRNA_WHOLE_GENE"
    NCRNA_OTHER = "NCRNA_OTHER"


_PARENT: dict[RegulatoryNoncodingOutcome, PfdParentCode] = {
    RegulatoryNoncodingOutcome.PROXIMAL_REGULATORY: PfdParentCode.REG,
    RegulatoryNoncodingOutcome.DISTAL_CRE: PfdParentCode.REG,
    RegulatoryNoncodingOutcome.NCRNA_WHOLE_GENE: PfdParentCode.NUL,
    RegulatoryNoncodingOutcome.NCRNA_OTHER: PfdParentCode.NCG,
}


def regulatory_noncoding_parent_code(outcome: RegulatoryNoncodingOutcome) -> PfdParentCode:
    """The parent code a path resolves to: REG (violet, green), NUL (yellow), NCG (orange)."""
    return _PARENT[outcome]


class RegulatoryImpactCriterion(StrEnum):
    """A ``REG_PRD`` initial-points criterion (SM 17 Figure 4), in figure order.

    The figure's last row (no predicted impact, benign impact, or no prediction → 0.0) applies
    when none of these does, so it has no member.
    """

    TSS_AND_500BP_UPSTREAM = "TSS_AND_500BP_UPSTREAM"
    PARTIAL_PROMOTER_UTR_OR_ELEMENT = "PARTIAL_PROMOTER_UTR_OR_ELEMENT"
    CRITICAL_MOTIF = "CRITICAL_MOTIF"
    UPSTREAM_AUG_CREATED = "UPSTREAM_AUG_CREATED"
    PREDICTED_DAMAGING = "PREDICTED_DAMAGING"


# SM 17 Figure 4 (October 2026 draft), top to bottom; the first criterion that applies scores.
REG_PRD_INITIAL_ROWS: tuple[tuple[RegulatoryImpactCriterion | None, str, float], ...] = (
    (
        RegulatoryImpactCriterion.TSS_AND_500BP_UPSTREAM,
        "Removes/alters the transcription start site and extends at least 500 bp upstream",
        6.0,
    ),
    (
        RegulatoryImpactCriterion.PARTIAL_PROMOTER_UTR_OR_ELEMENT,
        "Removes/alters part of the promoter, or an entire UTR or element experimentally "
        "implicated in the molecular mechanism",
        4.0,
    ),
    (
        RegulatoryImpactCriterion.CRITICAL_MOTIF,
        "Removes/alters an experimentally confirmed critical motif (e.g. polyadenylation "
        "signal, TF-binding motif)",
        2.0,
    ),
    (
        RegulatoryImpactCriterion.UPSTREAM_AUG_CREATED,
        "Creates an upstream AUG in the 5' UTR",
        2.0,
    ),
    (
        RegulatoryImpactCriterion.PREDICTED_DAMAGING,
        "A predictive tool suggests a damaging impact",
        1.0,
    ),
    (None, "A predictive tool suggests no or a benign impact, or no prediction is available", 0.0),
)

# SM 17 Figure 12 (October 2026 draft): no in-silico option for ncRNA genes.
NCG_PRD_INITIAL_ROWS: tuple[tuple[bool | None, str, float], ...] = (
    (
        True,
        "Removes/alters a critical motif, structure or region experimentally implicated in the "
        "molecular mechanism",
        2.0,
    ),
    (None, "Role of the region is unknown or uncertain", 0.0),
)


def regulatory_initial_points(
    criteria: Iterable[RegulatoryImpactCriterion],
) -> tuple[RegulatoryImpactCriterion | None, float]:
    """Return ``(criterion, points)`` for the FIRST Figure 4 row that applies, top to bottom.

    The order the criteria were captured in does not matter. When none applies, the last row
    scores: ``(None, 0.0)``.
    """
    met = set(criteria)
    for criterion, _label, pts in REG_PRD_INITIAL_ROWS:
        if criterion is None or criterion in met:
            return criterion, pts
    return None, 0.0  # pragma: no cover - the last row always applies


class RegulatoryNoncodingPredictiveEvidence(BaseModel):
    """The PRD predictive step of an SM 17 assessment (permissive superset)."""

    model_config = ConfigDict(extra="forbid")

    basis: str | None = Field(
        default=None, description="Free-text basis for the predictive evidence."
    )
    regulatory_criteria: list[RegulatoryImpactCriterion] | None = Field(
        default=None,
        description=(
            "The REG_PRD Figure 4 criteria the VBC meets (any order). The first that applies, "
            "top to bottom, sets the initial points; an empty list means none applies (0.0). "
            "None = not captured."
        ),
    )
    ncrna_critical_region_implicated: bool | None = Field(
        default=None,
        description=(
            "NCG_PRD: the VBC removes/alters a critical motif, structure or region of the RNA "
            "experimentally implicated in the molecular mechanism (+2.0); False = role unknown "
            "(0.0)."
        ),
    )
    mechanism_consistent_with_effect: bool | None = Field(
        default=None,
        description=(
            "The MDE mechanism is consistent with the VBC's predicted or measured direction of "
            "effect (e.g. reduced expression scored against a loss-of-function mechanism). "
            "False → the 'Uncertain or Inconsistent' column (0%)."
        ),
    )
    initial_points: float | None = Field(
        default=None,
        description=(
            "Initial points when the criteria are not captured, or the expert's value on the "
            "distal-CRE path."
        ),
    )
    adjusted_points: float | None = Field(
        default=None, description="Points after the mechanism × region-relevance matrix."
    )


class RegulatoryNoncodingAssessment(BaseModel):
    """A regulatory / non-coding RNA gene (REG_/NCG_, or NUL_ whole gene) assessment (SM 17).

    ``mechanism_exon_relevance.exon_relevance`` holds the **region** relevance on the REG
    paths: whether the promoter or UTR exon is relevant to All/Most/Few disease-relevant
    transcripts.
    """

    model_config = ConfigDict(extra="forbid")

    prediction_outcome: RegulatoryNoncodingOutcome | None = Field(
        default=None, description="Which SM 17 path applies."
    )
    parent_code: PfdParentCode | None = Field(
        default=None, description="The resolved parent code (REG, NCG, or NUL for the whole gene)."
    )
    predictive: RegulatoryNoncodingPredictiveEvidence | None = Field(
        default=None, description="The PRD predictive step."
    )
    mechanism_exon_relevance: MechanismExonRelevanceEvidence | None = Field(
        default=None, description="SM 18 mechanism and (region / exon) relevance inputs."
    )
    functional: FunctionalAssayEvidence | None = Field(
        default=None, description="SM 20 functional-assay evidence (FXN)."
    )
    informative: InformativeVariantsEvidence | None = Field(
        default=None, description="SM 19 informative-variants evidence (INF)."
    )
    cre_gene_link_validated: bool | None = Field(
        default=None,
        description=(
            "Distal CRE gate: the CRE has a well-established or experimentally validated link "
            "to the target gene."
        ),
    )
    overlaps_coding_sequence: bool | None = Field(
        default=None,
        description=(
            "The VBC also includes coding sequence: score the coding path(s) as well and keep "
            "the higher result."
        ),
    )
    prd_points: float | None = Field(default=None, description="Coded PRD point value.")
    fxn_points: float | None = Field(default=None, description="Coded FXN point value.")
    inf_points: float | None = Field(default=None, description="Coded INF point value.")
    prd_fxn_combined: float | None = Field(
        default=None, description="Held PRD + FXN combined value (no distinct code)."
    )
    parent_total: float | None = Field(
        default=None, description="Capped parent-code total for this path."
    )
