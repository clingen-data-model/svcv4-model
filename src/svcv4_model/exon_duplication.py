"""SVCv4 Single/Multi-Exon Duplication/Gain variants workflow (SM 14).

Duplications/gains of one or more exons resolve to a parent code via a decision tree: whole
gene (``WHOLE_GENE``, scored by the gene's triplosensitivity); then, for tandem and gain
alike, whether both breakpoints of the VBC lie inside the start and end points of the CDS.
If not, the green path (``BREAKPOINT_OUTSIDE_CDS``): no table, the analyst assigns codes and
points. If so, molecularly proven tandem vs an unproven copy-number gain, then NMD
predicted, give four table paths to NUL_ or CDS_. Tandem-proven variants accrue more points
than gains (only ~80% of subgenic gains are actually tandem). The table paths run the shared
pipeline — predictive (PRD) adjusted by the SM 18 mechanism/exon matrix, functional (FXN, SM
20; not considered on the gain paths), informative (INF, SM 19), parent total. This module
captures the analyst's inputs; the scoring is documented, not computed.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field

from svcv4_model.functional import FunctionalAssayEvidence
from svcv4_model.informative import InformativeVariantsEvidence
from svcv4_model.mechanism import MechanismExonRelevanceEvidence
from svcv4_model.pfd import PfdParentCode


class ExonDuplicationOutcome(StrEnum):
    """Which duplication/gain path applies (SM 14).

    ``BREAKPOINT_OUTSIDE_CDS`` is the green path, reached by tandem and unproven gains alike
    when at least one breakpoint lies outside the CDS start and end points.
    """

    TANDEM_NMD = "TANDEM_NMD"
    TANDEM_NO_NMD = "TANDEM_NO_NMD"
    GAIN_NMD = "GAIN_NMD"
    GAIN_NO_NMD = "GAIN_NO_NMD"
    BREAKPOINT_OUTSIDE_CDS = "BREAKPOINT_OUTSIDE_CDS"
    WHOLE_GENE = "WHOLE_GENE"


class Triplosensitivity(StrEnum):
    """Dosage evidence for a whole-gene duplication (SM 14; e.g. the ClinGen dosage map).

    ``NOT_TRIPLOSENSITIVE``: evidence the gene is not triplosensitive (CDS_PRD -1.0 to -4.0,
    by the analyst). ``KNOWN_TRIPLOSENSITIVE`` (e.g. PMP22, PLP1): an expert evaluates it.
    ``NO_EVIDENCE``: neither; SM 14 gives both CDS_PRD 0.0 and NA, open with the authors.
    """

    NO_EVIDENCE = "NO_EVIDENCE"
    NOT_TRIPLOSENSITIVE = "NOT_TRIPLOSENSITIVE"
    KNOWN_TRIPLOSENSITIVE = "KNOWN_TRIPLOSENSITIVE"


class ExpertCode(StrEnum):
    """Codes an analyst may assign on the SM 14 green path (a breakpoint outside the CDS).
    Individuals with the same breakpoints are captured as Cases (CLN_*), not here.
    """

    CDS_PRD = "CDS_PRD"
    NUL_PRD = "NUL_PRD"
    SPL_PRD = "SPL_PRD"
    SPL_SPA = "SPL_SPA"
    CDS_FXN = "CDS_FXN"
    NUL_FXN = "NUL_FXN"
    CDS_INF = "CDS_INF"
    NUL_INF = "NUL_INF"


class ExpertAssignedCode(BaseModel):
    """One analyst-assigned code and its points on the SM 14 green path."""

    model_config = ConfigDict(extra="forbid")

    code: ExpertCode = Field(description="The code assigned.")
    points: float = Field(description="The points the analyst assigned.")
    rationale: str | None = Field(default=None, description="Why these points were assigned.")


class ExonDuplicationPredictiveEvidence(BaseModel):
    """The duplication/gain predictive (PRD) step of a branch (SM 14).

    Tandem NMD starts at +6.0; gain NMD at +4.0; the tandem/gain no-NMD branches derive
    initial points from the fraction of ORF duplicated (upper orange) or protein disrupted
    (violet) or the criticality of the duplicated amino acids; the green path has no table.
    Positive points are reduced by the SM 18 matrix on the branches that award them.
    """

    model_config = ConfigDict(extra="forbid")

    basis: str | None = Field(
        default=None,
        description="Predictive basis (e.g. tandem NMD; % ORF duplicated; critical domain).",
    )
    initial_points: float | None = Field(
        default=None, description="Initial PRD points before the SM 18 adjustment."
    )
    molecularly_tandem: bool | None = Field(
        default=None,
        description="VBC molecularly proven tandem (vs an unproven copy-number gain).",
    )
    nmd_predicted: bool | None = Field(
        default=None,
        description="Introduced PTC >50 bp upstream of the last exon-intron boundary predicts NMD.",
    )
    both_breakpoints_in_cds: bool | None = Field(
        default=None,
        description=(
            "Both breakpoints of the VBC lie inside the start and end points of the CDS. "
            "False sends tandem and gain alike to the green path."
        ),
    )
    triplosensitivity: Triplosensitivity | None = Field(
        default=None,
        description=(
            "Whole-gene duplication: evidence the gene is or is not triplosensitive. With "
            "NOT_TRIPLOSENSITIVE, ``initial_points`` holds the analyst's -1.0 to -4.0."
        ),
    )
    orf_fraction_duplicated: float | None = Field(
        default=None,
        description="Fraction of ORF duplicated / protein disrupted (the >50%..<10% table).",
    )
    duplicated_domain_critical: bool | None = Field(
        default=None,
        description="Duplicated amino acids alter a proven critical disease-relevant domain.",
    )
    adjusted_points: float | None = Field(
        default=None, description="Coded PRD points after the SM 18 adjustment."
    )


class ExonDuplicationAssessment(BaseModel):
    """A single/multi-exon duplication/gain (NUL_/CDS_) assessment (SM 14).

    One entity for every path, parameterized by ``prediction_outcome``; reuses the SM 18/19/20
    submodules and the shared ``PfdParentCode`` (NUL/CDS). Permissive superset; the per-path
    pipeline and its caps are documented, not computed. ``functional`` is left unset on the
    gain table paths (blue/violet), where SM 14 codes functional data as NA. The green path
    records ``expert_assigned`` codes instead of a table value.
    """

    model_config = ConfigDict(extra="forbid")

    prediction_outcome: ExonDuplicationOutcome | None = Field(
        default=None, description="Which duplication path applies."
    )
    parent_code: PfdParentCode | None = Field(
        default=None, description="The resolved parent code (NUL or CDS per branch)."
    )
    predictive: ExonDuplicationPredictiveEvidence | None = Field(
        default=None, description="The PRD predictive step."
    )
    mechanism_exon_relevance: MechanismExonRelevanceEvidence | None = Field(
        default=None, description="SM 18 molecular-mechanism & exon-relevance inputs."
    )
    functional: FunctionalAssayEvidence | None = Field(
        default=None, description="SM 20 functional-assay evidence (FXN); NA on the gain paths."
    )
    informative: InformativeVariantsEvidence | None = Field(
        default=None, description="SM 19 informative-variants evidence (INF)."
    )
    expert_assigned: list[ExpertAssignedCode] = Field(
        default_factory=list,
        description="Analyst-assigned codes and points on the green path (no table).",
    )
    prd_points: float | None = Field(default=None, description="Coded PRD point value.")
    fxn_points: float | None = Field(default=None, description="Coded FXN point value.")
    inf_points: float | None = Field(default=None, description="Coded INF point value.")
    prd_fxn_combined: float | None = Field(
        default=None, description="Held PRD + FXN combined value (no distinct code)."
    )
    parent_total: float | None = Field(
        default=None, description="Capped parent-code total for this branch."
    )
