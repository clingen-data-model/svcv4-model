"""SVCv4 PFD shared submodule — Informative Variants (SM 19).

Observations of variants *other than the VBC* that inform the VBC's
classification. This module captures the structured inputs; the SM 19 scoring
(see docs/reference/rules/pfd.md) is documented, not computed. A curation-level
payload for a PFD evidence item, like ``MechanismExonRelevanceEvidence``.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field

from svcv4_model.functional import MolecularMechanism


class VariantClassification(StrEnum):
    """A variant's pathogenicity classification. Introduced for informative
    variants (SM 19), whose scoring keys on P/LP vs B/LB. Not (yet) applied to
    the placeholder ``classification`` strings on other Case sub-models.
    """

    PATHOGENIC = "PATHOGENIC"
    LIKELY_PATHOGENIC = "LIKELY_PATHOGENIC"
    VUS = "VUS"
    LIKELY_BENIGN = "LIKELY_BENIGN"
    BENIGN = "BENIGN"


class SimilarityBasis(StrEnum):
    """Why a variant is informative for the VBC (SM 19) — variant-type dependent."""

    SIMILAR_POSITION = "SIMILAR_POSITION"
    SAME_EXON = "SAME_EXON"
    SIMILAR_EFFECT = "SIMILAR_EFFECT"
    GENE_DELETION = "GENE_DELETION"


class AminoAcidRelation(StrEnum):
    """An informative missense variant's amino-acid change relative to the VBC (SM 19)."""

    SAME = "same"  # same amino-acid change as the VBC (a distinct nucleotide)
    DISTINCT = "distinct"  # a different amino-acid change


class Circularity(StrEnum):
    """Whether an informative variant's classification rests on the VBC (SM 19)."""

    NONE_FOUND = "none found"  # checked: the classification doesn't use the VBC
    FOUND = "found"  # checked: the classification uses the VBC
    COULD_NOT_BE_CHECKED = "could not be checked"  # the source doesn't show what it used


class InformativeVariant(BaseModel):
    """A single distinct variant (not the VBC) informative for the VBC's
    classification. Only distinct variants count; observation counts are
    irrelevant (SM 19).
    """

    model_config = ConfigDict(extra="forbid")

    id: str | None = Field(default=None, description="Identifier for the informative variant.")
    classification: VariantClassification | None = Field(
        default=None,
        description="The informative variant's own pathogenicity classification.",
    )
    similarity_basis: SimilarityBasis | None = Field(
        default=None,
        description="Why it is informative for the VBC (position/exon/effect/deletion).",
    )
    aa: AminoAcidRelation | None = Field(
        default=None,
        description="Amino-acid change relative to the VBC: same or distinct (SM 19 missense).",
    )
    grantham_distance: float | None = Field(
        default=None,
        description=(
            "Grantham distance of this variant's amino-acid change. On distinct-AA groups "
            "the difference vbc_grantham_distance − this (passed via evaluate) selects the group."
        ),
    )
    transcript: str | None = Field(
        default=None,
        description=(
            "Transcript on which the change is expressed; SM 19 presumes the VBC and "
            "informative variant are compared on equivalent transcript sequences."
        ),
    )
    distinct_evidence_from_vbc: bool | None = Field(
        default=None,
        description=(
            "Whether it reached its classification via different evidence codes/"
            "weights than the VBC. SM 19 recommends it; the baseline requires it."
        ),
    )
    star_rating: int | None = Field(
        default=None,
        description=(
            "ClinVar review star rating, for external classifications (usable "
            "only at 3-4 stars with no circularity found)."
        ),
    )
    circularity: Circularity | None = Field(
        default=None,
        description=(
            "Whether this variant's classification rests on the VBC: none found, found, "
            "or could not be checked. Only none found passes the gate."
        ),
    )
    classified_under_svcv4: bool | None = Field(
        default=None,
        description=(
            "Classified under SVCv4 standards. SM 19 accepts such a variant, or a ClinVar "
            "three- or four-star one."
        ),
    )
    classified_on_prediction_alone: bool | None = Field(
        default=None,
        description=(
            "The classification rests on predictive data alone. An LP so classified "
            "does not count (SM 19)."
        ),
    )
    mde_mechanism: MolecularMechanism | None = Field(
        default=None,
        description=(
            "Molecular mechanism of the MDE this variant is classified against. A variant "
            "from a gain-of-function MDE does not count for a VBC in a loss-of-function "
            "MDE (SM 19)."
        ),
    )
    in_path_window: bool | None = Field(
        default=None,
        description=(
            "Whether the variant lies in the window the VBC's path sets (e.g. the same "
            "codon for missense, the same exon with NMD predicted for a nonsense VBC). "
            "False excludes it."
        ),
    )
    attributes: dict[str, str] = Field(
        default_factory=dict,
        description=(
            "Path-matching attributes for SM 19 INF scoring — the criteria the "
            "variant satisfies relative to the VBC. Missense uses `aa` (same|"
            "distinct amino-acid change) and `grantham_vs_vbc` (le|ge); other "
            "families use their own keys."
        ),
    )


class InformativeVariantsEvidence(BaseModel):
    """SM 19 informative-variants inputs for a PFD assessment.

    Captured; the scoring (+2.0 first distinct P / +1.0 each additional, cap
    ±8; mirror negatives for B/LB) is documented, not computed.
    """

    model_config = ConfigDict(extra="forbid")

    variants: list[InformativeVariant] = Field(
        default_factory=list,
        description="0..many distinct informative variants (observation counts do not matter).",
    )
