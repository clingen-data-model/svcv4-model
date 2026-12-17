"""SVCv4 Case model — the case-level clinical-observation and
locus-specificity (CLN/LOC) evidence payload.

A ``Case`` is the structured payload behind a ``clinical_observation``
Evidence Item: the superset of all attributes a curator captures from the
literature to represent a single human clinical observation supporting (or
opposing) variant pathogenicity.

The model is intentionally **permissive** — every field is optional. Which
fields are required / optional / conditional / not-applicable per CLN/LOC
workflow is expressed by the declarative applicability matrix
(``schemas/applicability/case_applicability.yaml``), NOT by this type. See
``docs/superpowers/specs/2026-06-11-case-model-design.md``.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field

from svcv4_model.mechanism import ExonRelevance


class Workflow(StrEnum):
    """The evidence-assessment workflows.

    Five clinical (``CLN_*``) workflows plus two locus-based (``LOC_*``)
    workflows. ``CLN_ALT_SAME`` (alternate cause in the same gene) and ``CLN_ALT_OTHER``
    (in another gene) generalize to ``CLN_ALT``; they are kept separate here because
    their applicability rules diverge.
    """

    CLN_AFF = "CLN_AFF"
    CLN_DNV = "CLN_DNV"
    CLN_ALT_SAME = "CLN_ALT_SAME"
    CLN_ALT_OTHER = "CLN_ALT_OTHER"
    CLN_UAF = "CLN_UAF"
    LOC_PHE = "LOC_PHE"
    LOC_SEG = "LOC_SEG"


class MOI(StrEnum):
    """Mode of inheritance. CLN_ALT_SAME does not yet support AR/XLR.

    ``MT`` is mitochondrial inheritance. SM 4 scores it on CLN_AFF Table 1 and excludes it
    from de novo evidence (CLN_DNV).
    """

    AD = "AD"
    AR = "AR"
    XLD = "XLD"
    XLR = "XLR"
    SD = "SD"
    MT = "MT"


class VbcRegion(StrEnum):
    """Where the VBC sits relative to the coding sequence (SM 4 CLN_DNV).

    ``CODING`` is coding or adjacent intronic: within the −16 position at the splice acceptor
    and the +5 position at the splice donor. ``NON_CODING`` is anything beyond those
    positions, where de novo events are more frequent; SM 4 Table 3 gives it its own row.
    """

    CODING = "CODING"
    NON_CODING = "NON_CODING"


class GeneDiseaseValidity(StrEnum):
    """ClinGen gene-disease validity classification for the gene↔MDE pair.

    A classification-level *precondition*, not a per-workflow evidence input:
    it gates which final classification tiers are reachable (Limited blocks
    P/LP; Disputed/Refuted block reporting) and, per SVCv4 Supplementary
    Material 18, whether the molecular-mechanism multiplier may be applied at
    all (usable only at MODERATE or higher; LIMITED or below is treated as an
    'Uncertain' mechanism and zeroed). Gating is documented, not enforced this
    phase.

    ``NOT_CLASSIFIED`` means ClinGen has no gene-disease validity classification
    for this gene↔MDE pair — distinct from the field being absent (``None``),
    which means the value was not captured at all.
    """

    DEFINITIVE = "DEFINITIVE"
    STRONG = "STRONG"
    MODERATE = "MODERATE"
    LIMITED = "LIMITED"
    DISPUTED = "DISPUTED"
    REFUTED = "REFUTED"
    NOT_CLASSIFIED = "NOT_CLASSIFIED"


class CoOccurrenceLikelihood(StrEnum):
    """gnomAD co-occurrence likelihood that the VBC and the in-trans variant are
    two independent rare heterozygous variants, used to place a biallelic
    ``CLN_AFF`` proband in the correct scoring-table row (SVCv4 Supplementary
    Material 4). Computed as (in-trans + unphased counts) / gnomAD v2 exome
    total; SM 4 buckets it as <0.0001 or >0.0001-0.01.

    ``NOT_ASSESSED`` means the analyst did not/could not compute it — distinct
    from the field being absent (``None``), which means it was not captured.
    """

    LT_0_0001 = "LT_0_0001"
    BETWEEN_0_0001_0_01 = "BETWEEN_0_0001_0_01"
    NOT_ASSESSED = "NOT_ASSESSED"


class Sex(StrEnum):
    """Proband sex: Male / Female / Unknown / Trans."""

    M = "M"
    F = "F"
    U = "U"
    T = "T"


class PhenoSpecificity(StrEnum):
    """Phenotype specificity for the gene."""

    SPECIFIC = "SPECIFIC"
    CONSISTENT = "CONSISTENT"
    INCONSISTENT = "INCONSISTENT"


class PhenoSeverity(StrEnum):
    """Phenotype severity relative to expectation.

    ``BIALLELIC_LT_EXPECTED`` is not applicable to the ALT Gene workflow
    (see the applicability matrix's ``enum_exclude`` rule).
    """

    MONO_GT_OR_BIALLELIC_EQ_EXPECTED = "MONO_GT_OR_BIALLELIC_EQ_EXPECTED"
    MONO_EQ_EXPECTED = "MONO_EQ_EXPECTED"
    BIALLELIC_LT_EXPECTED = "BIALLELIC_LT_EXPECTED"


class AgeMatchedPenetrance(StrEnum):
    """Age-matched penetrance bands."""

    LT_80 = "LT_80"
    PCT_80_100 = "PCT_80_100"
    NEAR_100 = "NEAR_100"


class Zygosity(StrEnum):
    """Zygosity of a variant in the case."""

    HOM = "HOM"
    HET = "HET"
    HEMI = "HEMI"


class Phase(StrEnum):
    """Phase of a variant in reference to the VBC."""

    TRANS = "TRANS"
    CIS = "CIS"
    UNKNOWN = "UNKNOWN"


class PhaseConfidence(StrEnum):
    """Confidence in a phase determination."""

    HIGH = "HIGH"
    MED = "MED"
    LOW = "LOW"


class AgeUnit(StrEnum):
    """Unit for an :class:`Age` value or bounds."""

    DAY = "DAY"
    WEEK = "WEEK"
    MONTH = "MONTH"
    YEAR = "YEAR"


class AgeQualifier(StrEnum):
    """How to read an :class:`Age`: a point value, a bound, or a range."""

    EXACT = "EXACT"
    GT = "GT"
    LT = "LT"
    APPROX = "APPROX"
    RANGE = "RANGE"


class TriState(StrEnum):
    """Tri-state truth value.

    ``TRUE``/``FALSE`` — the curator established the value. ``UNKNOWN`` —
    the curator looked and could not determine it. A ``null`` field (absent)
    means the value was **not captured at all**; ``UNKNOWN`` and ``null`` are
    semantically distinct.
    """

    TRUE = "TRUE"
    FALSE = "FALSE"
    UNKNOWN = "UNKNOWN"


class Age(BaseModel):
    """A structured age covering point values, bounds, and ranges."""

    model_config = ConfigDict(extra="forbid")

    value: float | None = Field(default=None, description="Point value (with EXACT/GT/LT/APPROX).")
    min: float | None = Field(default=None, description="Lower bound (with RANGE).")
    max: float | None = Field(default=None, description="Upper bound (with RANGE).")
    unit: AgeUnit | None = Field(default=None, description="Unit for value/min/max.")
    qualifier: AgeQualifier | None = Field(
        default=None, description="How to interpret the value(s)."
    )
    raw: str | None = Field(default=None, description="Original curator text, preserved verbatim.")


class Phenotype(BaseModel):
    """A phenotype as a ``{name, code}`` pair; either may stand alone."""

    model_config = ConfigDict(extra="forbid")

    code: str | None = Field(
        default=None,
        description="HPO id/code, preferred (e.g. `HP:0001250`).",
    )
    name: str | None = Field(
        default=None,
        description=(
            "Label of the coded entry when a code is given; otherwise a "
            "free-text term the curator could not confidently match to HPO."
        ),
    )


class CaseTesting(BaseModel):
    """Genetic testing performed for the proband/case."""

    model_config = ConfigDict(extra="forbid")

    method: str | None = Field(
        default=None,
        description="Test method(s), e.g. Sanger, Exome, Genome, Cyto; CSV allowed for multiple.",
    )
    diagnostic_yield_for_phenotypes: str | None = Field(
        default=None,
        description=(
            "Diagnostic yield for the phenotype(s): the band as the LOC_PHE line records it "
            "(one of the five SM 5 rows, e.g. `51 to 67%`), or a figure such as `90%`. "
            "Supporting evidence is captured as notes only this phase, not as structured values."
        ),
    )
    covers_all_genes_relevant_to_mde: TriState | None = Field(
        default=None,
        description="Whether the test covered all genes relevant to the MDE.",
    )
    non_genetic_etiology_excluded: TriState | None = Field(
        default=None,
        description=(
            "Whether a non-genetic etiology for the proband's phenotype has "
            "been excluded — a CLN_AFF refinement factor (SM 4), sibling to "
            "covers_all_genes_relevant_to_mde."
        ),
    )


class CaseRelative(BaseModel):
    """A relative of the proband, captured for segregation (LOC_SEG)."""

    model_config = ConfigDict(extra="forbid")

    parent_of_proband: TriState | None = Field(
        default=None, description="Whether this relative is a parent of the proband."
    )
    sex: Sex | None = Field(default=None, description="Relative sex; required if X-linked.")
    age: Age | None = Field(default=None)
    phenotypes: list[Phenotype] = Field(
        default_factory=list, description="0..many phenotypes for the relative."
    )
    affected_w_mde: TriState | None = Field(
        default=None, description="Whether the relative is affected with the MDE."
    )
    severe_phenotype: TriState | None = Field(
        default=None,
        description=(
            "Whether the relative has a severe phenotype. Required for semi-dominant "
            "and X-linked when affected. Distinct from `pheno_severity`."
        ),
    )
    vbc_exists: TriState | None = Field(
        default=None, description="Whether the VBC is present in the relative."
    )
    vbc_zygosity: Zygosity | None = Field(
        default=None, description="Zygosity of the VBC in the relative."
    )
    cmp_het_variant_exists: TriState | None = Field(
        default=None, description="Whether a compound-het variant exists in the relative."
    )


class Gene(BaseModel):
    """A gene reference (symbol/id/transcript); ``mde_associated_gene`` flags
    whether it is the MDE-associated gene (set when it differs from the VBC gene).
    """

    model_config = ConfigDict(extra="forbid")

    symbol: str | None = Field(default=None, description="Gene symbol.")
    id: str | None = Field(default=None, description="Gene identifier (e.g. HGNC / NCBI id).")
    mde_associated_gene: str | None = Field(
        default=None,
        description="MDE-associated gene, required when the gene differs from the VBC gene.",
    )
    transcript: str | None = Field(
        default=None, description="Transcript reference (e.g. RefSeq accession)."
    )


class Vbc(BaseModel):
    """Variant Being Considered — the curation-level reference to the variant
    under evaluation, shared across workflows as a parameter (id + gene).

    Curation-level counterpart to the formal VA-Spec ``inputs.VBC``; the two
    reconcile in a later phase.
    """

    model_config = ConfigDict(extra="forbid")

    id: str | None = Field(default=None, description="Identifier for the variant being considered.")
    gene: Gene | None = Field(default=None, description="The gene the VBC is in.")
    region: VbcRegion | None = Field(
        default=None,
        description=(
            "Coding (incl. adjacent intronic, within −16 acceptor / +5 donor) or non-coding. "
            "Selects the SM 4 Table 3 non-coding de novo row. None = not captured."
        ),
    )
    exon_in_relevant_transcripts: ExonRelevance | None = Field(
        default=None,
        description=(
            "Whether the exon(s) containing the VBC are present in ALL, MOST or FEW of the "
            "clinically relevant transcripts. Gates SM 4 Tables 1-3: full points for ALL, "
            "halved for MOST, the row does not apply otherwise. None = not captured."
        ),
    )
    cancer_hotspot_report_count: int | None = Field(
        default=None,
        ge=0,
        description=(
            "How many times the VBC is reported in a cancer hotspot database (somatic). "
            "Feeds the SM 4 Table 1 hotspot row: >=10 +2.0, 2-9 +1.0. None = not captured."
        ),
    )


class Mde(BaseModel):
    """Mendelian Disease Entity — the curation-level disease reference the VBC is
    assessed against, shared across workflows as a parameter.

    Curation-level counterpart to the formal VA-Spec ``inputs.MDE``.
    """

    model_config = ConfigDict(extra="forbid")

    curie: str | None = Field(
        default=None, description="Disease CURIE (e.g. `MONDO:0007254`, `OMIM:114480`)."
    )
    label: str | None = Field(default=None, description="Human-readable disease label.")
    de_novo_rate_percent: float | None = Field(
        default=None,
        ge=0.0,
        le=100.0,
        description=(
            "The MDE's overall de novo rate: the percentage of cases shown to be de novo. "
            "Bins the SM 4 Table 3 points for a de novo with unconfirmed parentage. "
            "None = unknown."
        ),
    )


class CompoundHetVariant(BaseModel):
    """The second variant in a biallelic evaluation against a het VBC.

    Included only when ``vbc_zygosity`` is ``HET`` and there is another variant
    in the same gene that is also HET and in *trans*. Because those conditions
    are the inclusion criteria, zygosity (HET) and phase (TRANS) are implied and
    are not captured here.
    """

    model_config = ConfigDict(extra="forbid")

    id: str | None = Field(default=None)
    phase_confidence: PhaseConfidence | None = Field(
        default=None, description="Confidence that the variant is in trans with the VBC."
    )
    classification: str | None = Field(
        default=None, description="Variant classification (placeholder string this phase)."
    )
    co_occurrence_likelihood: CoOccurrenceLikelihood | None = Field(
        default=None,
        description=(
            "gnomAD co-occurrence likelihood bucket for the VBC + in-trans "
            "variant pairing (biallelic CLN_AFF, SM 4 Table 2). Captured; "
            "row-selection/scoring is documented, not computed."
        ),
    )


class AdditionalVariant(BaseModel):
    """An additional variant in the case (CLN_ALT_SAME/CLN_ALT_OTHER, or AFF when present)."""

    model_config = ConfigDict(extra="forbid")

    id: str | None = Field(default=None)
    gene: Gene | None = Field(default=None)
    zygosity: Zygosity | None = Field(default=None)
    phase_in_ref_to_vbc: Phase | None = Field(
        default=None, description="Captured only if the additional variant shares the VBC gene."
    )
    phase_confidence: PhaseConfidence | None = Field(
        default=None, description="Captured only if phase is captured (HIGH / MED / LOW)."
    )
    classification: str | None = Field(
        default=None,
        description=(
            "Variant classification; must be P/LP for the CLN_ALT_SAME and CLN_ALT_OTHER workflows."
        ),
    )


class Case(BaseModel):
    """The case data structure: a reusable, permissive superset of the case-level
    information a curator captures for a single human observation.

    A ``Case`` is shared across the workflows that consume case information to
    determine applicability and score human-observation evidence. Every field is
    optional here; which fields are required/optional/conditional/not-applicable
    per workflow is expressed by the applicability matrix, not by this type.

    ``moi`` and ``pop_frq_points`` are **not** part of the Case — they are
    workflow parameters (see :class:`WorkflowParameters`).
    """

    model_config = ConfigDict(extra="forbid")

    id: str | None = Field(
        default=None, description="Proband identifier, used to match individuals across workflows."
    )
    family_id: str | None = Field(
        default=None, description="Family identifier, used to match relatives across workflows."
    )
    sex: Sex | None = Field(default=None)
    age: Age | None = Field(default=None)
    phenotypes: list[Phenotype] = Field(
        default_factory=list,
        description="0..many phenotypes; capture at least what is relevant to the case.",
    )
    pheno_specificity_for_mde: PhenoSpecificity | None = Field(
        default=None,
        description="How closely the phenotype(s) match what is expected for the MDE.",
    )
    gene_specificity_for_phenotypes: str | None = Field(
        default=None,
        description=(
            "How specific the phenotype(s) are to the gene, e.g. `100%`, `50%` "
            "(roughly the inverse of the number of genes causing the phenotype(s))."
        ),
    )
    testing: CaseTesting | None = Field(default=None)
    pheno_severity: PhenoSeverity | None = Field(default=None)
    age_matched_penetrance: AgeMatchedPenetrance | None = Field(default=None)
    confirmed_parental_relationship: TriState | None = Field(
        default=None, description="Whether the parental relationship was confirmed."
    )
    vbc_exists: TriState | None = Field(
        default=None, description="Whether the VBC is present in the proband."
    )
    vbc_zygosity: Zygosity | None = Field(
        default=None, description="Zygosity of the VBC in the proband."
    )
    compound_het_variant: CompoundHetVariant | None = Field(default=None)
    additional_variant_exists: TriState | None = Field(
        default=None, description="Whether an additional variant exists in the case."
    )
    additional_variants: list[AdditionalVariant] = Field(
        default_factory=list,
        description="Additional variant(s); populated only if `additional_variant_exists` is TRUE.",
    )
    relatives: list[CaseRelative] = Field(
        default_factory=list,
        description="0..many relatives; captured singularly or in bulk for segregation.",
    )


class WorkflowParameters(BaseModel):
    """Parameters required by the workflows but not part of the Case data
    structure. These feed the (forthcoming) workflow matrix that determines
    applicability and scoring; they are captured alongside a Case, not within it.
    """

    model_config = ConfigDict(extra="forbid")

    vbc: Vbc | None = Field(default=None, description="The variant being considered.")
    mde: Mde | None = Field(default=None, description="The disease the VBC is assessed against.")
    moi: MOI | None = Field(default=None, description="Mode of inheritance.")
    pop_frq_points: float | None = Field(
        default=None, ge=-1.0, description="Population-frequency points (must be >= -1.0)."
    )
    gene_disease_validity: GeneDiseaseValidity | None = Field(
        default=None,
        description=(
            "ClinGen gene-disease validity for the gene↔MDE pair — a "
            "classification-level precondition (see the enum docstring). "
            "Captured here; gating is documented, not enforced this phase."
        ),
    )
