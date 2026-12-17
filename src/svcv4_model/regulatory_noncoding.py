"""SVCv4 PFD — Regulatory and Non-coding RNA Gene variants (``REG_`` / ``NCG_``, SM 17).

SM 17 (November 2026 review version) scores three groups of variants:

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


# SM 17 Figure 4, top to bottom; ``None`` is the last row (no or a benign predicted impact,
# or no prediction). The points are the code list's ``REG_PRD_INIT`` ``regulatory.violet``
# rows, in the same order.
REG_PRD_INITIAL_CRITERIA: tuple[RegulatoryImpactCriterion | None, ...] = (
    RegulatoryImpactCriterion.TSS_AND_500BP_UPSTREAM,
    RegulatoryImpactCriterion.PARTIAL_PROMOTER_UTR_OR_ELEMENT,
    RegulatoryImpactCriterion.CRITICAL_MOTIF,
    RegulatoryImpactCriterion.UPSTREAM_AUG_CREATED,
    RegulatoryImpactCriterion.PREDICTED_DAMAGING,
    None,
)


def first_regulatory_row(criteria: Iterable[RegulatoryImpactCriterion]) -> int:
    """Index of the FIRST Figure 4 row that applies, top to bottom.

    The order the criteria were captured in does not matter. When none applies, the last row
    (no or a benign predicted impact, or no prediction) applies.
    """
    met = set(criteria)
    return next(i for i, c in enumerate(REG_PRD_INITIAL_CRITERIA) if c is None or c in met)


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
