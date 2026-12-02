"""SVCv4 Single/Multi-Exon Duplication/Gain variants workflow (SM 14).

Duplications/gains of one or more exons, or of a whole gene, resolve to a parent code via a
decision tree (October 2026 draft):

- whole gene -> ``WHOLE_GENE`` (CDS_PRD 0.0, or -1.0 to -4.0 when the gene is shown not to be
  triplosensitive; expert evaluation for known triplosensitive genes);
- at least one breakpoint outside the CDS start and end -> ``BREAKPOINT_OUTSIDE_CDS`` (the
  green path: no table, the analyst assigns codes and points);
- both breakpoints inside the CDS -> molecularly proven tandem vs unproven gain, then NMD
  predicted (``TANDEM_NMD`` / ``TANDEM_NO_NMD`` / ``GAIN_NMD`` / ``GAIN_NO_NMD``).

Tandem-proven variants accrue more points than gains. The table branches run the shared
pipeline: predictive (PRD) adjusted by the SM 18 mechanism/exon matrix, functional (FXN,
SM 20; not considered on the gain paths), informative (INF, SM 19), parent total.
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field

from svcv4_model.functional import FunctionalAssayEvidence
from svcv4_model.informative import InformativeVariantsEvidence
from svcv4_model.mechanism import MechanismExonRelevanceEvidence
from svcv4_model.pfd import PfdParentCode


class ExonDuplicationOutcome(StrEnum):
    """Which duplication/gain path applies (SM 14, October 2026 draft).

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
    """Dosage evidence for a whole-gene duplication (SM 14; e.g. the ClinGen Dosage map).

    ``NO_EVIDENCE`` — no evidence of triplosensitivity (CDS_PRD 0.0).
    ``NOT_TRIPLOSENSITIVE`` — evidence the gene is not triplosensitive (CDS_PRD -1.0 to -4.0,
    analyst-assigned). ``KNOWN_TRIPLOSENSITIVE`` — e.g. PMP22, PLP1: individual expert
    evaluation.
    """

    NO_EVIDENCE = "NO_EVIDENCE"
    NOT_TRIPLOSENSITIVE = "NOT_TRIPLOSENSITIVE"
    KNOWN_TRIPLOSENSITIVE = "KNOWN_TRIPLOSENSITIVE"


class ExpertCode(StrEnum):
    """Codes an analyst may assign on the SM 14 expert paths (outside-CDS breakpoint; known
    triplosensitive whole gene). Same-breakpoint individuals are captured as Cases (CLN_*),
    not here.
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
    """One analyst-assigned code and its points on an SM 14 expert path."""

    model_config = ConfigDict(extra="forbid")

    code: ExpertCode = Field(description="The code assigned.")
    points: float = Field(description="The points the analyst assigned.")
    rationale: str | None = Field(default=None, description="Why these points were assigned.")


class ExonDuplicationPredictiveEvidence(BaseModel):
    """The duplication/gain predictive (PRD) step of a branch (SM 14).

    Tandem NMD starts at +6.0; gain NMD at +4.0; the tandem/gain no-NMD branches derive
    initial points from the fraction of ORF duplicated (upper orange) or protein disrupted
    (violet) or the criticality of the duplicated amino acids; the terminal-exon branches
    award no initial points (SM 18 not applicable). Positive points are reduced by the
    SM 18 matrix on the branches that award them.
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
    whole_gene: bool | None = Field(
        default=None, description="The duplication includes the whole gene."
    )
    both_breakpoints_inside_cds: bool | None = Field(
        default=None,
        description=(
            "Both breakpoints lie inside the start and end points of the CDS. False sends "
            "tandem and gain alike to the green (expert) path."
        ),
    )
    triplosensitivity: Triplosensitivity | None = Field(
        default=None, description="Dosage evidence for a whole-gene duplication."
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

    One entity for every path, parameterized by ``prediction_outcome`` (derivable from the
    predictive inputs, see ``exon_duplication_outcome``); reuses the SM 18/19/20 submodules and
    the shared ``PfdParentCode``. ``functional`` is left unset on the gain table paths
    (blue/violet), where SM 14 codes functional data as NA. The expert paths record
    ``expert_assigned`` codes instead of a table value.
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
        description=(
            "Analyst-assigned codes and points on the expert paths (breakpoint outside the CDS; "
            "known triplosensitive whole gene)."
        ),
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


def exon_duplication_outcome(
    predictive: ExonDuplicationPredictiveEvidence | None,
) -> ExonDuplicationOutcome | None:
    """Derive the SM 14 path from the predictive inputs (October 2026 draft), or None.

    Whole gene first; then the one split shared by tandem and gain: are **both breakpoints
    inside the CDS start and end points**? If not, the green expert path. If so, molecularly
    proven tandem vs unproven gain, then NMD predicted.
    """
    if predictive is None:
        return None
    if predictive.whole_gene:
        return ExonDuplicationOutcome.WHOLE_GENE
    inside = predictive.both_breakpoints_inside_cds
    if inside is None:
        return None
    if not inside:
        return ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS
    nmd = predictive.nmd_predicted
    if nmd is None:
        return None
    if predictive.molecularly_tandem:
        return ExonDuplicationOutcome.TANDEM_NMD if nmd else ExonDuplicationOutcome.TANDEM_NO_NMD
    return ExonDuplicationOutcome.GAIN_NMD if nmd else ExonDuplicationOutcome.GAIN_NO_NMD
