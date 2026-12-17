"""Typed **configuration model** behind SVCv4 codes.

A code (e.g. ``svcv4:MIS_PRD_INIT``) is only a name; the *behaviour* behind
it — the numbers that turn evidence into points — lives in the ruleset's
``params``. This module gives those params a typed shape so the baseline
configuration can be validated, documented, and **modified** by a specialisation
(a derived specification in its own namespace, e.g. ``vcep-hl-svcv4``) without changing
the code itself.

The first configured family is the in-silico predictor initial-points code. Its
model is a dictionary keyed by predictor tool, each holding an ordered list of
``(points, score-interval)`` bands transcribed from SM 6, Figure 2. Each tool's
bands are **contiguous and cover 100%** of its ``[min, max]`` domain, so the code
behaves like a small API: given a tool and a score it returns exactly one point
value, or raises if the tool is unknown or the score is out of range.
"""

from __future__ import annotations

from enum import StrEnum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from svcv4_model.functional import MolecularMechanism
from svcv4_model.informative import Circularity, InformativeVariant, VariantClassification


class UnknownTool(ValueError):
    """Raised when a score is requested for a tool that is not configured."""


class ScoreOutOfRange(ValueError):
    """Raised when a score falls outside a tool's covered ``[min, max]`` domain."""


class ScoreBand(BaseModel):
    """One ``(points, score-interval)`` row of a predictor's calibration table.

    The interval is ``min``..``max``; ``None`` means unbounded (−∞ / +∞).
    ``min_incl`` / ``max_incl`` select closed ``[ ]`` vs open ``( )`` at each end.
    Bands default to the half-open form ``[min, max)`` — lower-inclusive,
    upper-exclusive — so that adjacent bands tile a tool's domain without gaps or
    overlaps (a boundary value belongs to exactly one band). A tool whose scale is
    inverted (ESM1b: higher score ⇒ more benign) is handled the same way — the
    intervals still tile the score axis, only the point labels run the other way.
    """

    model_config = ConfigDict(extra="forbid")

    points: float = Field(description="Initial evidence points for scores in this band.")
    min: float | None = Field(default=None, description="Lower bound; None = −∞.")
    max: float | None = Field(default=None, description="Upper bound; None = +∞.")
    min_incl: bool = Field(default=True, description="Lower bound inclusive ([) vs exclusive (().")
    max_incl: bool = Field(default=False, description="Upper bound inclusive (]) vs exclusive ()).")

    def contains(self, score: float) -> bool:
        lo_ok = self.min is None or score > self.min or (score == self.min and self.min_incl)
        hi_ok = self.max is None or score < self.max or (score == self.max and self.max_incl)
        return lo_ok and hi_ok

    @property
    def interval(self) -> str:
        lo = "-inf" if self.min is None else f"{self.min:g}"
        hi = "+inf" if self.max is None else f"{self.max:g}"
        return f"{'[' if self.min_incl else '('}{lo}, {hi}{']' if self.max_incl else ')'}"


class InsilicoPredictorConfig(BaseModel):
    """Configuration behind an ``insilico-predictor-assessment`` code.

    ``per_tool_bands[tool]`` is the ordered calibration table for one approved
    predictor. ``selectable_tools`` is the menu an analyst may choose from;
    ``selected_tool`` records the choice on an instance (``None`` on the baseline
    registry entry). A specialisation overrides a tool's bands, narrows
    ``selectable_tools``, or pins ``selected_tool`` — the code is unchanged.

    **The API.** ``evaluate(tool, score)`` is the code's call: the *inputs* are a
    configured tool name and a numeric score; the *output* is the point value of
    the band the score falls in. *Conditions*: the tool must be configured
    (else ``UnknownTool``) and the score must lie within the tool's covered
    ``[min, max]`` domain (else ``ScoreOutOfRange``). Each tool's bands are
    validated on construction to be contiguous and cover that domain 100%.
    """

    model_config = ConfigDict(extra="forbid")

    selectable_tools: list[str]
    per_tool_bands: dict[str, list[ScoreBand]] = Field(default_factory=dict)
    selected_tool: str | None = None

    @model_validator(mode="after")
    def _check_full_coverage(self) -> InsilicoPredictorConfig:
        """Every tool's bands must be contiguous and cover [min, max] with no gap/overlap."""
        for tool, bands in self.per_tool_bands.items():
            if not bands:  # a tool with no baseline bands (e.g. OTHER_CALIBRATED) is allowed
                continue
            ordered = sorted(bands, key=lambda b: float("-inf") if b.min is None else b.min)
            for lower, upper in zip(ordered, ordered[1:], strict=False):
                lo_max = float("inf") if lower.max is None else lower.max
                up_min = float("-inf") if upper.min is None else upper.min
                if lo_max != up_min:
                    raise ValueError(
                        f"{tool}: not contiguous — {lower.interval} then {upper.interval} "
                        f"(gap or overlap between bands)"
                    )
                if lower.max_incl == upper.min_incl:
                    kind = "double-covers" if lower.max_incl else "leaves a gap at"
                    raise ValueError(
                        f"{tool}: boundary {lo_max:g} {kind} — {lower.interval} vs {upper.interval}"
                    )
        return self

    def domain(self, tool: str) -> tuple[float | None, float | None]:
        """The covered ``(min, max)`` for ``tool`` (None = unbounded). Raises UnknownTool."""
        bands = self.per_tool_bands.get(tool)
        if not bands:
            raise UnknownTool(f"tool {tool!r} has no configured bands")
        ordered = sorted(bands, key=lambda b: float("-inf") if b.min is None else b.min)
        return ordered[0].min, ordered[-1].max

    def evaluate(self, tool: str, score: float) -> float:
        """Points for ``score`` under ``tool``. Raises UnknownTool / ScoreOutOfRange."""
        bands = self.per_tool_bands.get(tool)
        if not bands:
            if tool in self.selectable_tools:
                raise UnknownTool(
                    f"tool {tool!r} is selectable but has no configured bands "
                    "(a specialisation must supply them)"
                )
            raise UnknownTool(f"unknown tool {tool!r}; configured: {sorted(self.per_tool_bands)}")
        for band in bands:
            if band.contains(score):
                return band.points
        lo, hi = self.domain(tool)
        lo_s = "-inf" if lo is None else f"{lo:g}"
        hi_s = "+inf" if hi is None else f"{hi:g}"
        raise ScoreOutOfRange(f"{tool} score {score:g} outside covered domain [{lo_s}, {hi_s}]")

    def tools(self) -> list[str]:
        """The list of predictor tools valid for this configuration (the selectable menu)."""
        return list(self.selectable_tools)

    # backward-compatible alias
    def points_for(self, tool: str, score: float) -> float:
        """Alias for :meth:`evaluate`."""
        return self.evaluate(tool, score)


def insilico_config(params: dict) -> InsilicoPredictorConfig:
    """Read a ruleset's ``params`` dict back into the typed config."""
    return InsilicoPredictorConfig.model_validate(params)


class UnknownTier(ValueError):
    """Raised when a relevance tier is not in the configured matrix."""


class UnknownMechanism(ValueError):
    """Raised when a mechanism type or classification is not configured."""


class MissingInput(ValueError):
    """Raised when ``evaluate`` is called without a required argument."""


class RelevanceTier(BaseModel):
    """One row of the exon-relevance matrix — a tier and the fraction it applies."""

    model_config = ConfigDict(extra="forbid")

    tier: str = Field(description="Relevance tier, e.g. 'All' | 'Most' | 'Few'.")
    multiplier: float = Field(
        ge=0.0, le=1.0, description="Fraction the initial points are scaled by (0.0–1.0)."
    )
    criterion: str | None = Field(default=None, description="What the tier means, in words.")


class MechanismClassification(BaseModel):
    """One ``(classification, weight)`` value of a mechanism-classification type."""

    model_config = ConfigDict(extra="forbid")

    classification: str = Field(description="The classification value, e.g. 'Consistent'.")
    weight: float = Field(ge=0.0, le=1.0, description="Its weight, 0.0–1.0 (0–100%).")
    description: str | None = Field(default=None, description="What the value means, in words.")


class MechanismBand(BaseModel):
    """One mechanism-classification **type** — a named set of classifications + weights.

    A rule may configure several types (e.g. molecular mechanism, functional
    mechanism), each with its own value set. ``evaluate`` selects a type by name.
    """

    model_config = ConfigDict(extra="forbid")

    mechanism_type: str = Field(description="Name of this classification type.")
    classifications: list[MechanismClassification]

    def weight_for(self, classification: str) -> float:
        """Weight for ``classification`` (case-insensitive); raises UnknownMechanism."""
        for value in self.classifications:
            if value.classification.casefold() == classification.casefold():
                return value.weight
        known = ", ".join(v.classification for v in self.classifications)
        raise UnknownMechanism(
            f"unknown classification {classification!r} for mechanism type "
            f"{self.mechanism_type!r}; expected one of: {known}"
        )


class ExonRelevanceConfig(BaseModel):
    """Configuration behind an ``exon-relevance-assessment`` code.

    The code outputs a **multiplier** (not points): the initial predictive points
    are scaled by how many disease-relevant transcripts contain the exon(s)
    harbouring the VBC (``tier_multipliers``), optionally combined with a
    gene-disease **mechanism classification** weight (``mechanism_bands`` — zero or
    more classification *types*, each a set of classifications with 0–100% weights).

    **The API.** ``evaluate(initial_points, tier, mechanism_type, mechanism_class)``:

    - *Input 1* is the initial points being adjusted.
    - If ``only_positive`` is set and ``initial_points <= 0`` → returns ``1.0``
      (no impact — benign/neutral points pass through); no other input is needed.
    - Otherwise, when tiers are configured, ``tier`` is required (``MissingInput`` if
      absent) and gives the tier fraction; a mechanism-only config has no tiers.
    - If any ``mechanism_bands`` are configured, ``mechanism_type`` and
      ``mechanism_class`` are also required, and the output is
      ``tier_fraction × mechanism_weight``; otherwise it is just ``tier_fraction``.
    - ``exon_overrides`` replace the tier fraction (SM 18): ``known_irrelevant`` when
      the exon is known not to be disease-relevant, ``established_pathogenic`` when
      it harbours expert-classified or well-established P variants. Known-irrelevant
      wins when both apply.

    A specialisation re-weights the tiers, sets ``only_positive``, or adds /
    re-weights mechanism types — the code is unchanged.
    """

    model_config = ConfigDict(extra="forbid")

    tier_multipliers: list[RelevanceTier] = Field(
        default_factory=list,
        description="The transcript-relevance tiers. Empty for a mechanism-only step "
        "(PRD_MECH), which needs no tier.",
    )
    only_positive: bool = Field(
        default=False,
        description="If True, the weighting applies only to positive initial points; "
        "non-positive points return a 1.0 (no-impact) factor.",
    )
    mechanism_bands: list[MechanismBand] = Field(default_factory=list)
    exon_overrides: dict[Literal["known_irrelevant", "established_pathogenic"], float] = Field(
        default_factory=dict,
        description="Tier fractions that replace the tier when the exon is known not to be "
        "disease-relevant (known_irrelevant) or harbours established P variants "
        "(established_pathogenic). Empty for a step with no exon axis.",
    )

    @property
    def has_mechanism(self) -> bool:
        """True when at least one mechanism-classification type is configured."""
        return bool(self.mechanism_bands)

    def tiers(self) -> list[str]:
        """The valid relevance tiers, in order (e.g. ['All', 'Most', 'Few'])."""
        return [t.tier for t in self.tier_multipliers]

    def mechanism_types(self) -> list[str]:
        """The valid mechanism-classification types (empty if none configured)."""
        return [b.mechanism_type for b in self.mechanism_bands]

    def classifications(self, mechanism_type: str) -> list[str]:
        """The valid classification values for a mechanism type; raises UnknownMechanism."""
        for band in self.mechanism_bands:
            if band.mechanism_type.casefold() == mechanism_type.casefold():
                return [c.classification for c in band.classifications]
        known = ", ".join(b.mechanism_type for b in self.mechanism_bands) or "(none configured)"
        raise UnknownMechanism(f"unknown mechanism type {mechanism_type!r}; configured: {known}")

    def multiplier_for(self, tier: str) -> float:
        """The fraction for ``tier`` (case-insensitive); raises UnknownTier."""
        for row in self.tier_multipliers:
            if row.tier.casefold() == tier.casefold():
                return row.multiplier
        known = ", ".join(r.tier for r in self.tier_multipliers)
        raise UnknownTier(f"unknown relevance tier {tier!r}; expected one of: {known}")

    def mechanism_weight(self, mechanism_type: str, classification: str) -> float:
        """Weight for a ``(type, classification)`` pair; raises UnknownMechanism."""
        for band in self.mechanism_bands:
            if band.mechanism_type.casefold() == mechanism_type.casefold():
                return band.weight_for(classification)
        known = ", ".join(b.mechanism_type for b in self.mechanism_bands) or "(none configured)"
        raise UnknownMechanism(f"unknown mechanism type {mechanism_type!r}; configured: {known}")

    def evaluate(
        self,
        initial_points: float,
        tier: str | None = None,
        mechanism_type: str | None = None,
        mechanism_class: str | None = None,
        *,
        exon_known_irrelevant: bool = False,
        exon_has_established_pathogenic: bool = False,
    ) -> float:
        """The exon-relevance weighting factor to apply to ``initial_points``.

        See the class docstring for the input/condition contract.
        """
        if self.only_positive and initial_points <= 0:
            return 1.0
        factor = 1.0
        overrides = self.exon_overrides
        if exon_known_irrelevant and "known_irrelevant" in overrides:
            factor = overrides["known_irrelevant"]
        elif exon_has_established_pathogenic and "established_pathogenic" in overrides:
            factor = overrides["established_pathogenic"]
        elif self.tier_multipliers:
            if tier is None:
                raise MissingInput("tier is required to compute the exon-relevance weighting")
            factor = self.multiplier_for(tier)
        if self.mechanism_bands:
            if mechanism_type is None or mechanism_class is None:
                raise MissingInput(
                    "a mechanism type is configured — mechanism_type and "
                    "mechanism_class are both required"
                )
            factor *= self.mechanism_weight(mechanism_type, mechanism_class)
        return factor


def exon_relevance_config(params: dict) -> ExonRelevanceConfig:
    """Read a ruleset's ``params`` dict back into the typed config."""
    return ExonRelevanceConfig.model_validate(params)


def ladder(*rows: tuple[float, float | None]) -> list[ScoreBand]:
    """Build contiguous, 100%-covering bands from ``(points, lower_bound)`` rows.

    Rows are given in ascending score order; ``lower_bound=None`` marks the
    bottom band (−∞). Each band spans ``[lower, next_lower)`` (half-open,
    lower-inclusive); the top band runs to ``+∞``. So the whole real line is
    tiled with no gaps or overlaps. The cut points are the SM 6 Fig 2 band
    lower thresholds; a score of exactly a cut belongs to the higher band.
    """
    out: list[ScoreBand] = []
    for i, (points, lower) in enumerate(rows):
        upper = rows[i + 1][1] if i + 1 < len(rows) else None
        out.append(ScoreBand(points=points, min=lower, max=upper))
    return out


# --------------------------------------------------------------------------- #
# Master configuration for svcv4:MIS_PRD_INIT:4.0
#
# Transcribed from SM 6, Figure 2 ("Initial evidence points for missense variants
# based on in-silico prediction"), as contiguous bands (each band's lower = the
# figure's stated band-start; upper = the next band's start). Four tools reach
# −3.0, three reach −4.0 for benignity; every tool reaches +4.0. Rows are in
# ascending SCORE order — so ESM1b (inverted: higher score ⇒ more benign) runs
# from +4 up to −3. All tools span −∞…+∞, so any real score maps to a band.
# --------------------------------------------------------------------------- #

MIS_PRD_INIT_V4 = InsilicoPredictorConfig(
    selectable_tools=[
        "AlphaMissense",
        "BayesDel",
        "ESM1b",
        "MutPred2",
        "REVEL",
        "VARITY_R",
        "VEST4",
        "OTHER_CALIBRATED",
    ],
    per_tool_bands={
        # ---- reach −3.0 ----
        "AlphaMissense": ladder(
            (-3, None),
            (-2, 0.071),
            (-1, 0.100),
            (0, 0.170),
            (1, 0.792),
            (2, 0.906),
            (3, 0.972),
            (4, 0.990),
        ),
        "BayesDel": ladder(
            (-3, None),
            (-2, -0.519),
            (-1, -0.359),
            (0, -0.179),
            (1, 0.130),
            (2, 0.270),
            (3, 0.410),
            (4, 0.50),
        ),
        # ESM1b inverted — ascending score runs from most-pathogenic (+4) to benign (−3).
        "ESM1b": ladder(
            (4, None),
            (3, -23.9),
            (2, -13.9),
            (1, -12.1),
            (0, -10.6),
            (-1, -6.3),
            (-2, -3.1),
            (-3, 8.8),
        ),
        "VEST4": ladder(
            (-3, None),
            (-2, 0.078),
            (-1, 0.303),
            (0, 0.450),
            (1, 0.764),
            (2, 0.861),
            (3, 0.909),
            (4, 0.965),
        ),
        # ---- reach −4.0 ----
        "MutPred2": ladder(
            (-4, None),
            (-3, 0.011),
            (-2, 0.032),
            (-1, 0.198),
            (0, 0.392),
            (1, 0.737),
            (2, 0.829),
            (3, 0.895),
            (4, 0.932),
        ),
        "REVEL": ladder(
            (-4, None),
            (-3, 0.017),
            (-2, 0.053),
            (-1, 0.184),
            (0, 0.291),
            (1, 0.644),
            (2, 0.773),
            (3, 0.879),
            (4, 0.932),
        ),
        "VARITY_R": ladder(
            (-4, None),
            (-3, 0.037),
            (-2, 0.064),  # SM 6 Fig 2, Oct 2026 draft (was 0.063)
            (-1, 0.117),
            (0, 0.252),
            (1, 0.675),
            (2, 0.842),
            (3, 0.915),
            (4, 0.965),  # SM 6 Fig 2, Oct 2026 draft (was 0.966)
        ),
        # OTHER_CALIBRATED carries no baseline bands — a specialisation supplies them.
    },
)


# --------------------------------------------------------------------------- #
# Initial points by path (svcv4:NUL_PRD_INIT, CDS_PRD_INIT, REG_PRD_INIT and
# NCG_PRD_INIT, 4.0)
#
# Each NUL or CDS path of SM 8, 9, 10 and 13-16, and each REG or NCG path of SM 17,
# has an ordered initial-points table:
# the analyst reads it top to bottom and the first row that applies gives the points.
# Paths are keyed `<workflow>.<path>`, the path named by its SM figure colour
# (`nonsense.orange`, `exon_duplication.upper_orange`) or its branch
# (`frameshift.nsd`, `inframe_indel.repeat`).
# --------------------------------------------------------------------------- #


class PathRow(BaseModel):
    """One row of an initial-points table: when it applies and what it awards.

    A row awards fixed ``points``, or a range the analyst scores within
    (``points_min`` .. ``points_max``), or is ``expert``: no table value, the analyst
    assigns codes and points.
    """

    model_config = ConfigDict(extra="forbid")

    when: str
    points: float | None = None
    points_min: float | None = None
    points_max: float | None = None
    expert: bool = False

    @model_validator(mode="after")
    def _one_kind_of_value(self) -> PathRow:
        ranged = self.points_min is not None or self.points_max is not None
        kinds = [self.points is not None, ranged, self.expert]
        if sum(kinds) != 1:
            raise ValueError(f"row {self.when!r}: give points, a points range, or expert")
        if ranged and (
            self.points_min is None or self.points_max is None or self.points_min > self.points_max
        ):
            raise ValueError(f"row {self.when!r}: a points range needs points_min <= points_max")
        return self

    def span(self) -> tuple[float, float] | None:
        """The row's ``(min, max)`` points, or None for an expert row."""
        if self.points is not None:
            return self.points, self.points
        if self.points_min is not None and self.points_max is not None:
            return self.points_min, self.points_max
        return None


class IndelPredictorConfig(BaseModel):
    """The in-silico indel predictor read on the SM 10 non-repeat path.

    The analyst uses one lab-approved tool from ``selectable_tools``. A calibrated
    tool awards up to ``calibrated_max``; an uncalibrated one awards
    ``uncalibrated_points`` by its call.
    """

    model_config = ConfigDict(extra="forbid")

    selectable_tools: list[str]
    calibrated_max: float
    uncalibrated_points: dict[str, float]


class InitialPointsConfig(BaseModel):
    """Configuration behind an initial-points-by-path code (``NUL_PRD_INIT``,
    ``CDS_PRD_INIT``, ``REG_PRD_INIT``, ``NCG_PRD_INIT``).

    ``path_tables[path]`` is the ordered table for one path; the first row that
    applies gives the points. ``indel_predictor`` configures the in-silico indel
    predictor some rows read (CDS only).
    """

    model_config = ConfigDict(extra="forbid")

    path_tables: dict[str, list[PathRow]]
    indel_predictor: IndelPredictorConfig | None = None

    def span(self) -> tuple[float, float]:
        """The lowest and highest points any table row awards."""
        spans = [s for rows in self.path_tables.values() for r in rows if (s := r.span())]
        return min(s[0] for s in spans), max(s[1] for s in spans)


class ScoreRange(BaseModel):
    """A closed points range ``[min, max]``."""

    model_config = ConfigDict(extra="forbid")

    min: float
    max: float


def _rows(*rows: tuple[float, str]) -> list[PathRow]:
    return [PathRow(points=p, when=w) for p, w in rows]


# SM 8 Fig 5, SM 9 Fig 6 (orange), SM 8 Fig 9 and SM 9 Fig 9 (violet), SM 15 Fig 5 and
# SM 13 Fig 14 (alternative start not proven): the fraction of the protein lost, or the
# criticality of the lost amino acids (SM 7).
_FRACTION_LOST = (
    (6.0, ">50% of the protein lost, or an entire critical domain"),
    (4.0, ">25% lost, or a portion of a critical domain"),
    (2.0, ">10% lost, or a functional region with some evidence"),
    (0.0, "<10% lost, or a region of unknown function"),
)
_ALT_START_FUNCTIONAL = "the protein from the alternative start is shown to function normally"
# SM 9 Fig 15 (extension) and SM 16 Fig 5: functional evidence from similar variants
# and the length of the extension.
_EXTENSION = (
    (4.0, "similar variants shown to cause loss of function"),
    (3.0, "some evidence similar variants interfere with function, and an extension of >=30 aa"),
    (2.0, "some evidence similar variants interfere with function, or an extension of >=30 aa"),
    (0.0, "neither"),
)

NUL_PRD_INIT_V4 = InitialPointsConfig(
    path_tables={
        "nonsense.yellow": _rows((6.0, "NMD predicted, no alternative start rescue")),
        "frameshift.yellow": _rows((6.0, "NMD predicted, no alternative start rescue")),
        "frameshift.nsd": _rows((4.0, "non-stop decay predicted")),
        "exon_deletion.whole_gene": _rows((10.0, "the whole gene is deleted")),
        # SM 17 Figure 9: a whole non-coding RNA gene deletion, as SM 13's whole-gene path
        "noncoding_gene.whole_gene": _rows((10.0, "the whole gene is deleted, no other gene")),
        "exon_deletion.orange": _rows((6.0, "first coding exon kept, NMD predicted")),
        "exon_deletion.green": _rows((6.0, "first coding exon deleted, no alternative start")),
        "exon_duplication.yellow": _rows(
            (6.0, "proven tandem, both breakpoints in the CDS, NMD predicted")
        ),
        "exon_duplication.blue": _rows(
            (4.0, "not proven tandem, both breakpoints in the CDS, NMD predicted")
        ),
        "start_lost.yellow": _rows(
            (6.0, "no alternative start, or P/LP PTC variants between it and the VBC")
        ),
        "stop_lost.yellow": _rows((4.0, "non-stop decay predicted")),
    }
)

CDS_PRD_INIT_V4 = InitialPointsConfig(
    path_tables={
        "nonsense.orange": _rows((-1.0, _ALT_START_FUNCTIONAL), *_FRACTION_LOST),
        "frameshift.orange": _rows((-1.0, _ALT_START_FUNCTIONAL), *_FRACTION_LOST),
        "nonsense.violet": _rows(*_FRACTION_LOST),
        "frameshift.violet": _rows(*_FRACTION_LOST),
        "frameshift.extension": _rows(*_EXTENSION),
        "stop_lost.orange": _rows(*_EXTENSION),
        "inframe_indel.repeat": _rows(
            (0.0, "repeat length stable in large control sets, or a novel length"),
            (-1.0, "repeat length polymorphic in controls"),
        ),
        "inframe_indel.non_repeat": _rows(
            (6.0, ">50% of the protein removed, or an entire critical domain"),
            (4.0, ">25% removed, or a portion of a critical domain"),
            (2.0, ">10% removed, or a calibrated indel predictor supports it (up to +2.0)"),
            (1.0, "an uncalibrated indel predictor calls it damaging"),
            (0.0, "<10% removed; the uncalibrated predictor is indeterminate or not used"),
            (-1.0, "an uncalibrated indel predictor calls it benign"),
        ),
        # SM 13 Fig 8: the figure's -1.0 and 0.0 rows are with the authors (Q76)
        "exon_deletion.violet": _rows(*_FRACTION_LOST),
        "exon_deletion.blue": _rows(*_FRACTION_LOST),
        # SM 13 Fig 17, SM 15 Fig 8: the figures' 0.0 row is with the authors (Q77)
        "exon_deletion.grey": _rows((-1.0, _ALT_START_FUNCTIONAL)),
        "start_lost.violet": _rows((-1.0, _ALT_START_FUNCTIONAL)),
        "start_lost.orange": _rows(*_FRACTION_LOST),
        "exon_duplication.upper_orange": _rows(
            (3.0, ">50% of the ORF duplicated, or an entire critical domain"),
            (2.0, ">25% duplicated, or a portion of a critical domain"),
            (1.0, ">10% duplicated"),
            (0.0, "<10% duplicated"),
        ),
        "exon_duplication.violet": _rows(
            (2.0, ">50% of the protein disrupted, or an entire critical domain"),
            (1.0, ">10% disrupted"),
            (0.0, "<10% disrupted, or the role of the amino acids unknown"),
            (0.0, "low analyst confidence"),
        ),
        # SM 14 text; whether no triplosensitivity evidence is 0.0 or NA is with the
        # authors (Q78)
        "exon_duplication.whole_gene": [
            PathRow(
                when="evidence the gene is not triplosensitive (analyst, by strength)",
                points_min=-4.0,
                points_max=-1.0,
            ),
            PathRow(when="the gene is known to be triplosensitive", expert=True),
        ],
    },
    indel_predictor=IndelPredictorConfig(
        selectable_tools=[
            "CADD",
            "CAPICE",
            "PROVEAN",
            "FATHMM-indel",
            "MutationTaster2021",
            "MutPred-Indel",
            "SIFT-indel",
            "VEST-indel",
            "VVP",
        ],
        calibrated_max=2.0,
        uncalibrated_points={"damaging": 1.0, "indeterminate_or_none": 0.0, "benign": -1.0},
    ),
)

# SM 17 Figure 4 (violet: promoter or UTR), first row that applies. The distal CRE
# (green) path has no table: an expert adapts the violet rows (Figure 7).
REG_PRD_INIT_V4 = InitialPointsConfig(
    path_tables={
        "regulatory.violet": _rows(
            (6.0, "removes or alters the transcription start site and >=500 nt upstream"),
            (
                4.0,
                "removes or alters part of the promoter, or an entire UTR or element "
                "experimentally implicated in the mechanism",
            ),
            (2.0, "removes or alters an experimentally confirmed critical motif"),
            (2.0, "creates an upstream AUG in the 5' UTR"),
            (1.0, "a predictor suggests a damaging impact (at most +1.0, never negative)"),
            (0.0, "none of the above"),
        ),
        "regulatory.green": [
            PathRow(when="distal CRE: an expert adapts the violet rows", expert=True)
        ],
    }
)

# SM 17 Figure 12 (orange: other variants in a non-coding RNA gene). No predictor row.
NCG_PRD_INIT_V4 = InitialPointsConfig(
    path_tables={
        "noncoding_gene.orange": _rows(
            (2.0, "in a critical motif, structure or region implicated in the mechanism"),
            (0.0, "the region's role is unknown or uncertain"),
        ),
    }
)

# Per-path _PRD caps narrower than the code's own range (manuscript Table 3 footnote).
NUL_PRD_PATH_CAPS_V4: dict[str, tuple[float, float]] = dict.fromkeys(
    ("frameshift.nsd", "exon_duplication.blue", "stop_lost.yellow"), (0.0, 4.0)
)
CDS_PRD_PATH_CAPS_V4: dict[str, tuple[float, float]] = {
    "inframe_indel.repeat": (-1.0, 0.0),
    "exon_duplication.upper_orange": (0.0, 3.0),
    "exon_duplication.violet": (0.0, 2.0),
    "frameshift.extension": (0.0, 4.0),
    "stop_lost.orange": (0.0, 4.0),
}


# --------------------------------------------------------------------------- #
# Master configuration for the shared PRD step codes (svcv4:PRD_MECH_EXON_REL,
# PRD_EXON_REL and PRD_MECH, 4.0)
#
# The tier → fraction matrix from SM 18 (and SM 6, Figure 2, right box). The
# exon(s) containing the VBC (and affected region, if applicable) are present in
# All / Most / Few disease-relevant transcripts. SM 18 defines the tiers on
# disease-relevant transcripts; the SM 6 box still says "clinically-relevant".
# --------------------------------------------------------------------------- #

EXON_RELEVANCE_TIERS = [
    RelevanceTier(
        tier="All",
        multiplier=1.0,
        criterion="exon(s) present in ALL disease-relevant transcripts",
    ),
    RelevanceTier(
        tier="Most",
        multiplier=0.5,
        criterion="present in MOST disease-relevant transcripts",
    ),
    RelevanceTier(
        tier="Few",
        multiplier=0.0,
        criterion=(
            "present in FEW / no disease-relevant transcripts, or the exon is in neither "
            "MANE Select nor MANE Plus Clinical (Few only)"
        ),
    ),
]


def mechanism_band(mechanism_type: str, *pairs: tuple[str, float]) -> MechanismBand:
    """Build a **reusable** mechanism band from ``(classification, weight)`` pairs.

    Define a band once and pass it into any number of exon-relevance configs::

        LOF = mechanism_band("LOF", ("Established", 1.0), ("Likely", 0.5), ...)
        cfg = ExonRelevanceConfig(tier_multipliers=..., mechanism_bands=[LOF])
    """
    return MechanismBand(
        mechanism_type=mechanism_type,
        classifications=[MechanismClassification(classification=c, weight=w) for c, w in pairs],
    )


# Baseline configs for the three shared PRD steps. PRD_MECH_EXON_REL crosses the tier
# matrix with one mechanism band (the SM 18 Figure 1 grid, used by NUL, CDS, SPL, REG
# and NCG); PRD_EXON_REL is the tier matrix alone (missense, whose predictors already
# capture mechanism); PRD_MECH is the mechanism band alone (whole-gene paths).

# One reusable mechanism-classification TYPE, "LOF" (loss-of-function): how well
# the established gene-disease molecular mechanism supports LoF for this VBC.
LOF_MECHANISM_BAND = MechanismBand(
    mechanism_type="LOF",
    classifications=[
        MechanismClassification(
            classification="Established",
            weight=1.0,
            description="LOF is the established gene-disease mechanism",
        ),
        MechanismClassification(
            classification="Likely",
            weight=0.5,
            description="LOF is the likely gene-disease mechanism",
        ),
        MechanismClassification(
            classification="Suspected",
            weight=0.25,
            description="LOF is a suspected gene-disease mechanism",
        ),
        MechanismClassification(
            classification="Uncertain or Not LOF",
            weight=0.0,
            description="mechanism uncertain, or not loss-of-function",
        ),
    ],
)


# SM 18: an exon known not to be disease-relevant multiplies by 0; an exon that
# harbours expert-classified or well-established P variants takes no reduction.
EXON_OVERRIDES: dict[Literal["known_irrelevant", "established_pathogenic"], float] = {
    "known_irrelevant": 0.0,
    "established_pathogenic": 1.0,
}


def exon_relevance_baseline(
    only_positive: bool, mechanism_bands: list[MechanismBand] | None = None
) -> ExonRelevanceConfig:
    """Baseline exon-relevance config: the SM 18 tier matrix and exon overrides, plus any
    reusable bands passed in."""
    return ExonRelevanceConfig(
        tier_multipliers=EXON_RELEVANCE_TIERS,
        only_positive=only_positive,
        mechanism_bands=list(mechanism_bands) if mechanism_bands else [],
        exon_overrides=dict(EXON_OVERRIDES),
    )


# Exon relevance only (missense): the tier matrix, no mechanism.
PRD_EXON_REL_V4 = exon_relevance_baseline(only_positive=True)

# A second mechanism TYPE for REG and NCG (SM 17 Figures 4 and 12): the MDE's mechanism
# must be consistent with the predicted direction of effect, not loss of function only
# (a VBC predicted to lower expression is weighed against loss of function, one predicted
# to raise it against gain or over-expression).
CONSISTENT_WITH_EFFECT_MECHANISM_BAND = MechanismBand(
    mechanism_type="CONSISTENT_WITH_EFFECT",
    classifications=[
        MechanismClassification(
            classification="Established",
            weight=1.0,
            description="a mechanism consistent with the predicted effect is established",
        ),
        MechanismClassification(
            classification="Likely",
            weight=0.5,
            description="a mechanism consistent with the predicted effect is likely",
        ),
        MechanismClassification(
            classification="Suspected",
            weight=0.25,
            description="a mechanism consistent with the predicted effect is suspected",
        ),
        MechanismClassification(
            classification="Uncertain or Inconsistent",
            weight=0.0,
            description="mechanism uncertain, or inconsistent with the predicted effect",
        ),
    ],
)

# Mechanism and exon relevance (the SM 18 grid): tier fraction × mechanism weight, so
# Most × Suspected is 0.5 × 0.25 = 0.125. The printed copies in SM 6 and 8-16 show 0
# for that cell; which one is meant is open with the SM authors. NUL, CDS and SPL read
# the LOF band; REG and NCG read CONSISTENT_WITH_EFFECT.
PRD_MECH_EXON_REL_V4 = exon_relevance_baseline(
    only_positive=True,
    mechanism_bands=[LOF_MECHANISM_BAND, CONSISTENT_WITH_EFFECT_MECHANISM_BAND],
)

# Mechanism only (whole-gene paths): the mechanism band, no tiers.
PRD_MECH_V4 = ExonRelevanceConfig(only_positive=True, mechanism_bands=[LOF_MECHANISM_BAND])


# --------------------------------------------------------------------------- #
# Informative-variants configuration (svcv4:*_INF:4.0) — SM 19 gates
#
# An informative variant is a distinct, classified variant other than the VBC (on an
# equivalent transcript) in the window the VBC's path sets: for MIS_INF, the SAME
# CODON with a DIFFERENT nucleotide change (SM 6 Fig 4); for the other families, the
# path's own window (same exon with NMD predicted, the same splice site, the same
# region or motif, and so on). Each variant is placed into ONE scoring group by its
# clinical significance and, for missense, its amino-acid relation to the VBC
# (same/distinct) and the Grantham difference (vbc_grantham_distance − grantham_distance).
# A group scores (count × points_per_variant) + a one-time definitive bonus when it
# holds at least one definitively-classified variant (Path for the clinically-
# significant groups, Benign for the not-significant groups). Group sums add and cap
# (±8, NCG_INF ±3; some paths narrower). No qualifying informative variants →
# evaluate returns None and the code reads *_INF_ND.
# --------------------------------------------------------------------------- #

CLINICALLY_SIGNIFICANT = {
    VariantClassification.PATHOGENIC,
    VariantClassification.LIKELY_PATHOGENIC,
}
NOT_CLINICALLY_SIGNIFICANT = {
    VariantClassification.BENIGN,
    VariantClassification.LIKELY_BENIGN,
}


def _clinical_significance(cls: VariantClassification | None) -> str | None:
    """'significant' (P/LP), 'not_significant' (B/LB), or None (Uncertain/VUS)."""
    if cls in CLINICALLY_SIGNIFICANT:
        return "significant"
    if cls in NOT_CLINICALLY_SIGNIFICANT:
        return "not_significant"
    return None


# most-clinically-significant order (Path first) for de-duplicating a variant
_CLIN_RANK = {
    VariantClassification.PATHOGENIC: 0,
    VariantClassification.LIKELY_PATHOGENIC: 1,
    VariantClassification.VUS: 2,
    VariantClassification.LIKELY_BENIGN: 3,
    VariantClassification.BENIGN: 4,
}


class InfGroup(BaseModel):
    """One informative-variant scoring group (SM 19).

    A variant joins the FIRST group whose criteria it meets: ``clinical``
    (significant P/LP · not_significant B/LB · any), ``aa`` (same · distinct · any),
    and ``grantham`` — the sign of ``vbc_grantham_distance − grantham_distance``
    (``non_negative`` ≥ 0, INF no more severe than the VBC · ``non_positive`` ≤ 0,
    INF at least as severe as the VBC · any). The group scores
    ``count × points_per_variant``, plus ``definitive_bonus`` once if any member
    carries ``definitive_classification`` (Path or Benign — the 'established' call).
    """

    model_config = ConfigDict(extra="forbid")

    name: str
    clinical: Literal["significant", "not_significant", "any"] = "any"
    aa: Literal["same", "distinct", "any"] = "any"
    grantham: Literal["non_negative", "non_positive", "any"] = "any"
    points_per_variant: float = 0.0
    definitive_bonus: float = 0.0
    definitive_classification: VariantClassification | None = None


class InformativeVariantsConfig(BaseModel):
    """Configuration behind an ``informative-variants-assessment`` code (SM 19).

    ``groups`` is the ordered set of scoring groups — the per-family, modifiable
    axis. Duplicate classifications of one variant collapse to the highest-ranked,
    most clinically-significant call. Group sums add and cap to ``[cap_min, cap_max]``,
    or to the path's own cap in ``path_caps``.

    Eligibility (SM 19). A variant counts only if its review ranking is at least
    ``min_star_rating`` (3 = expert panel / 3-star) or, with
    ``accept_svcv4_classified``, it was classified under SVCv4 standards. The two
    ``require_*`` gates need the analyst's confirmation (distinct evidence from the
    VBC; VBC not used for the variant's classification). The ``exclude_*`` gates drop
    a variant only when the fact is captured: an LP classified on prediction alone; a
    variant from a gain-of-function MDE when the VBC's MDE is loss-of-function. A
    variant outside its path window (``in_path_window`` False) never counts. On a
    path in ``benign_only_paths`` only B/LB variants count.

    **API.** ``evaluate(variants, vbc_grantham_distance=None)`` → points, or **None** when
    no qualifying informative variants were found (the code reads ``*_INF_ND``).
    ``classify(variant, vbc_grantham_distance)`` → the group name (or None).
    """

    model_config = ConfigDict(extra="forbid")

    groups: list[InfGroup]
    cap_min: float = -8.0
    cap_max: float = 8.0
    path_caps: dict[str, tuple[float, float]] = Field(
        default_factory=dict,
        description="Paths that cap these points more narrowly, as [min, max].",
    )
    benign_only_paths: list[str] = Field(
        default_factory=list,
        description="Paths on which only B/LB informative variants count.",
    )
    min_star_rating: int = 3
    accept_svcv4_classified: bool = True
    require_distinct_evidence: bool = True
    require_circularity_check: bool = True
    exclude_lp_prediction_only: bool = True
    exclude_gof_mde_for_lof_vbc: bool = True
    motif_points: float = 0.0

    def group_names(self) -> list[str]:
        """The configured scoring groups, in match order."""
        return [g.name for g in self.groups]

    def _passes_gates(
        self, v: InformativeVariant, vbc_mde_mechanism: MolecularMechanism | None = None
    ) -> bool:
        star_ok = v.star_rating is not None and v.star_rating >= self.min_star_rating
        if not (star_ok or (self.accept_svcv4_classified and v.classified_under_svcv4)):
            return False
        if self.require_distinct_evidence and not v.distinct_evidence_from_vbc:
            return False
        if self.require_circularity_check and v.circularity != Circularity.NONE_FOUND:
            return False
        if (
            self.exclude_lp_prediction_only
            and v.classification == VariantClassification.LIKELY_PATHOGENIC
            and v.classified_on_prediction_alone
        ):
            return False
        if (
            self.exclude_gof_mde_for_lof_vbc
            and vbc_mde_mechanism == MolecularMechanism.LOSS_OF_FUNCTION
            and v.mde_mechanism in GAIN_MECHANISMS
        ):
            return False
        return v.in_path_window is not False

    def _dedup(self, variants: list[InformativeVariant]) -> list[InformativeVariant]:
        """One call per variant id: highest star, then most clinically significant."""

        def key(v: InformativeVariant) -> tuple[float, int]:
            star = v.star_rating if v.star_rating is not None else -1
            return (star, -_CLIN_RANK.get(v.classification, -99))

        best: dict[str, InformativeVariant] = {}
        passthrough: list[InformativeVariant] = []
        for v in variants:
            if v.id is None:
                passthrough.append(v)
            elif v.id not in best or key(v) > key(best[v.id]):
                best[v.id] = v
        return list(best.values()) + passthrough

    @staticmethod
    def _grantham_ok(cond: str, diff: float | None) -> bool:
        if cond == "any":
            return True
        if diff is None:
            return False
        return diff >= 0 if cond == "non_negative" else diff <= 0

    def classify(
        self, v: InformativeVariant, vbc_grantham_distance: float | None = None
    ) -> str | None:
        """The name of the first group this variant matches, or None."""
        clin = _clinical_significance(v.classification)
        aa = v.aa.value if v.aa is not None else None
        diff = (
            None
            if (v.grantham_distance is None or vbc_grantham_distance is None)
            else vbc_grantham_distance - v.grantham_distance
        )
        for g in self.groups:
            if g.clinical != "any" and clin != g.clinical:
                continue
            if g.aa != "any" and aa != g.aa:
                continue
            if not self._grantham_ok(g.grantham, diff):
                continue
            return g.name
        return None

    def evaluate(
        self,
        variants: list[InformativeVariant],
        vbc_grantham_distance: float | None = None,
        motif_qualifying: bool = False,
        vbc_mde_mechanism: MolecularMechanism | None = None,
        path: str | None = None,
    ) -> float | None:
        """Informative-variants points, or None (``*_INF_ND``) if none qualify.

        ``vbc_mde_mechanism`` is the mechanism of the VBC's MDE, for the gain-of-function
        exclusion. ``path`` is the VBC's path through its workflow; a path in
        ``path_caps`` takes that cap, and on a path in ``benign_only_paths`` P/LP
        variants do not count.

        ``motif_qualifying`` (SM 7 / SM 19): the VBC sits in a robustly-defined
        deleterious motif (Gly-X-Y collagen triple helix, C2H2 DNA-binding Cys/His,
        …). When set, ``motif_points`` (default 0) is awarded **once** as a virtual
        clinically-significant informative variant — but only if there are **no**
        clinically-significant informative variants (it substitutes for a missing
        one) **and no** benign informative variant (which suppresses it).
        """
        kept = [v for v in self._dedup(variants) if self._passes_gates(v, vbc_mde_mechanism)]
        if path in self.benign_only_paths:
            kept = [v for v in kept if _clinical_significance(v.classification) != "significant"]

        members: dict[str, list[InformativeVariant]] = {}
        for v in kept:
            name = self.classify(v, vbc_grantham_distance)
            if name is not None:
                members.setdefault(name, []).append(v)

        total = 0.0
        for g in self.groups:
            group = members.get(g.name, [])
            if not group:
                continue
            score = len(group) * g.points_per_variant
            if g.definitive_classification is not None and any(
                v.classification == g.definitive_classification for v in group
            ):
                score += g.definitive_bonus
            total += score

        motif_awarded = False
        if motif_qualifying and self.motif_points:
            sig = {_clinical_significance(v.classification) for v in kept}
            if "significant" not in sig and "not_significant" not in sig:
                total += self.motif_points
                motif_awarded = True

        if not kept and not motif_awarded:
            return None  # no qualifying informative variants (and no motif) → _ND
        lo, hi = self.path_caps.get(path or "", (self.cap_min, self.cap_max))
        return max(lo, min(hi, total))


# Gain-type mechanisms: a variant from such an MDE is not informative for a VBC whose
# MDE is loss-of-function (SM 19).
GAIN_MECHANISMS = frozenset(
    {MolecularMechanism.INCREASED_FUNCTION, MolecularMechanism.TOXIC_GAIN_OF_FUNCTION}
)


def informative_config(params: dict) -> InformativeVariantsConfig:
    """Read a ruleset's ``params`` dict back into the typed config."""
    return InformativeVariantsConfig.model_validate(params)


# --- MIS_INF: the missense groups (SM 6 Fig 4; SM 19 gates) ----------------- #
# aa = same|distinct amino-acid change vs the VBC (same codon, different nt).
# grantham diff = vbc_grantham_distance − grantham_distance (distinct-AA groups only).
_P = VariantClassification.PATHOGENIC
_B = VariantClassification.BENIGN
MIS_INF_V4 = InformativeVariantsConfig(
    min_star_rating=3,
    motif_points=1.0,  # SM 6/7 (Oct 2026 drafts): robust deleterious motif, +1 once (was +2)
    groups=[
        InfGroup(  # a) clinically significant, same AA
            name="a_clin_sig_same_aa",
            clinical="significant",
            aa="same",
            points_per_variant=2.0,
            definitive_bonus=2.0,
            definitive_classification=_P,
        ),
        InfGroup(  # b) clinically significant, distinct AA, VBC−INF >= 0
            name="b_clin_sig_distinct_aa_nonneg_grantham",
            clinical="significant",
            aa="distinct",
            grantham="non_negative",
            points_per_variant=1.0,
            definitive_bonus=1.0,
            definitive_classification=_P,
        ),
        InfGroup(  # c) not clinically significant, distinct AA, VBC−INF <= 0 (INF >= VBC)
            name="c_not_sig_distinct_aa_nonpos_grantham",
            clinical="not_significant",
            aa="distinct",
            grantham="non_positive",
            points_per_variant=-1.0,
            definitive_bonus=-1.0,
            definitive_classification=_B,
        ),
        InfGroup(  # d) not clinically significant, same AA
            name="d_not_sig_same_aa",
            clinical="not_significant",
            aa="same",
            points_per_variant=-2.0,
            definitive_bonus=-2.0,
            definitive_classification=_B,
        ),
        InfGroup(name="e_other"),  # e) all other informative variants -> 0
    ],
)


def _inf_generic(**caps: Any) -> InformativeVariantsConfig:
    """The NUL/CDS/SPL/REG/NCG config: clinically-significant / not-significant /
    other groups on the SM 19 schedule.

    +2.0 for the first P, or +1.0 for the first LP; +1.0 for each further P/LP. That is
    +1.0 per variant plus a one-time +1.0 when any is P (3 P = +4.0). Mirrored for B/LB
    (−2.0 / −1.0 / −1.0). VUS earn 0. ``caps`` sets ``cap_min``/``cap_max``, ``path_caps``
    and ``benign_only_paths`` for a family."""
    return InformativeVariantsConfig(
        groups=[
            InfGroup(
                name="clinically_significant",
                clinical="significant",
                points_per_variant=1.0,
                definitive_bonus=1.0,
                definitive_classification=_P,
            ),
            InfGroup(
                name="not_clinically_significant",
                clinical="not_significant",
                points_per_variant=-1.0,
                definitive_bonus=-1.0,
                definitive_classification=_B,
            ),
            InfGroup(name="other"),
        ],
        **caps,
    )


# Paths that cap INF more narrowly than the family (the manuscript Table 3 footnote
# allows this). On a benignity-only path, only B/LB variants count. Paths are keyed
# `<workflow>.<path>`, the path named by its SM figure colour (`exon_duplication.blue`).
NUL_INF_V4 = _inf_generic(path_caps={"exon_duplication.blue": (-8.0, 6.0)})  # SM 14
CDS_INF_V4 = _inf_generic(
    path_caps={
        "exon_deletion.grey": (-8.0, 0.0),  # SM 13
        "start_lost.violet": (-8.0, 0.0),  # SM 15
        "exon_duplication.violet": (-8.0, 6.0),  # SM 14
    },
    benign_only_paths=["exon_deletion.grey", "start_lost.violet"],
)
SPL_INF_V4 = _inf_generic(
    path_caps={
        "missense.violet": (-8.0, 0.0),  # SM 6 Fig 22
        "canonical_splice.violet": (-8.0, 0.0),  # SM 11
        "intronic_synonymous.lilac": (-8.0, 0.0),  # SM 12
    },
    benign_only_paths=["missense.violet", "canonical_splice.violet", "intronic_synonymous.lilac"],
)
# SM 17: REG_INF caps at ±8 (B/LB count when the motif disruption is the same or
# greater); NCG_INF caps at ±3.
REG_INF_V4 = _inf_generic()
NCG_INF_V4 = _inf_generic(cap_min=-3.0, cap_max=3.0)


# --------------------------------------------------------------------------- #
# Held sums and family caps (manuscript Table 3; SM 6, 8-17).
#
# The held sums (x_PRD_FXN, SPL_PRD_SPA, SPL_PRD_SPA_FXN) have no SVCv4 evidence code
# of their own; the code list names them so the held value can be recorded. Each
# carries its cap as params, with the paths that cap more narrowly (the Table 3
# footnote allows this). Paths are keyed `<workflow>.<path>`, as the INF path caps.
# --------------------------------------------------------------------------- #

_Range = tuple[float, float]


class CapConfig(BaseModel):
    """The cap on a held sum: ``[cap_min, cap_max]``, or the path's own in ``path_caps``."""

    model_config = ConfigDict(extra="forbid")

    cap_min: float
    cap_max: float
    path_caps: dict[str, _Range] = Field(
        default_factory=dict,
        description="Paths that cap these points more narrowly, as [min, max].",
    )

    @model_validator(mode="after")
    def _paths_within_the_cap(self) -> CapConfig:
        if self.cap_min > self.cap_max:
            raise ValueError("cap_min must not exceed cap_max")
        for path, (lo, hi) in self.path_caps.items():
            if not self.cap_min <= lo <= hi <= self.cap_max:
                raise ValueError(f"path cap {path} [{lo}, {hi}] is outside the cap")
        return self

    def bounds(self, path: str | None = None) -> _Range:
        """The cap that applies on ``path`` (the code's own cap when the path has none)."""
        return self.path_caps.get(path or "", (self.cap_min, self.cap_max))

    def cap(self, points: float, path: str | None = None) -> float:
        """``points`` held within the cap that applies on ``path``."""
        lo, hi = self.bounds(path)
        return min(max(points, lo), hi)


def cap_config(params: dict) -> CapConfig:
    """Read a ruleset's ``params`` dict back into the typed config."""
    return CapConfig.model_validate(params)


def _splice_paths(*paths: str) -> list[str]:
    """``<workflow>.<path>`` for each SM 6, SM 11 and SM 12 splice path given; SM 12
    names its violet path lilac."""
    out = []
    for wf in ("missense", "canonical_splice", "intronic_synonymous"):
        for p in paths:
            out.append(f"{wf}.{'lilac' if wf == 'intronic_synonymous' and p == 'violet' else p}")
    return out


_SPLICE_VIOLET = _splice_paths("violet")

MIS_PRD_FXN_V4 = CapConfig(cap_min=-8.0, cap_max=6.0)  # SM 6, SM 20 Fig 1
NUL_PRD_FXN_V4 = CapConfig(
    cap_min=-8.0,
    cap_max=10.0,
    path_caps={
        "frameshift.nsd": (-8.0, 9.0),  # SM 9, the second NUL path
        "stop_lost.yellow": (-8.0, 9.0),  # SM 16
    },
)
CDS_PRD_FXN_V4 = CapConfig(
    cap_min=-8.0,
    cap_max=9.0,
    path_caps={
        "inframe_indel.repeat": (-8.0, 8.0),  # SM 10
        "exon_deletion.grey": (-8.0, 0.0),  # SM 13
        "start_lost.violet": (-8.0, 0.0),  # SM 15, alternative start shown functional
    },
)
# SM 17 Figs 5 and 13 (the text gives +10 in places; the figures govern).
REG_PRD_FXN_V4 = CapConfig(cap_min=-8.0, cap_max=9.0)
NCG_PRD_FXN_V4 = CapConfig(cap_min=-8.0, cap_max=9.0)
# Held SPL_PRD + SPL_SPA: yellow 0..+6, orange -1..+6, blue -2..+2, violet -3..0
# (SM 6 text; SM 11 Figs 1, 3; SM 12 text).
SPL_PRD_SPA_V4 = CapConfig(
    cap_min=-6.0,
    cap_max=6.0,
    path_caps={
        **dict.fromkeys(_splice_paths("yellow"), (0.0, 6.0)),
        **dict.fromkeys(_splice_paths("upper_orange", "lower_orange"), (-1.0, 6.0)),
        **dict.fromkeys(_splice_paths("blue"), (-2.0, 2.0)),
        **dict.fromkeys(_SPLICE_VIOLET, (-3.0, 0.0)),
    },
)
SPL_PRD_SPA_FXN_V4 = CapConfig(
    cap_min=-8.0, cap_max=9.0, path_caps=dict.fromkeys(_SPLICE_VIOLET, (-8.0, 0.0))
)

# Family roll-ups: the range is on the pattern (Table 3); these paths cap more narrowly.
NUL_PATH_CAPS_V4: dict[str, _Range] = {"exon_duplication.blue": (-1.0, 6.0)}  # SM 14
CDS_PATH_CAPS_V4: dict[str, _Range] = {
    "exon_deletion.grey": (-8.0, 0.0),  # SM 13
    "start_lost.violet": (-8.0, 0.0),  # SM 15
    "exon_duplication.violet": (-1.0, 6.0),  # SM 14
}
SPL_PATH_CAPS_V4: dict[str, _Range] = dict.fromkeys(_SPLICE_VIOLET, (-8.0, 0.0))


# --------------------------------------------------------------------------- #
# Splice prediction and splice assay (svcv4:SPL_PRD_INIT, SPL_SPA; SM 6, 11, 12)
# --------------------------------------------------------------------------- #


class SpliceAiBand(StrEnum):
    """The SpliceAI routing band that selects a splice path."""

    LIKELY = "LIKELY"  # yellow / orange by the predicted consequence
    INDETERMINATE = "INDETERMINATE"  # blue
    UNLIKELY = "UNLIKELY"  # violet (lilac in SM 12)


class SpliceRoutingConfig(BaseModel):
    """SpliceAI thresholds behind the splice path choice (SM 6, 11, 12).

    The SMs give ">0.2" likely, ">0.1 and <0.2" indeterminate and "<0.1" unlikely, so
    exactly 0.1 and 0.2 fall in no band. The model treats both as indeterminate
    (``edges``); this is an open question.
    """

    model_config = ConfigDict(extra="forbid")

    predictor: str = "SpliceAI"
    likely_above: float = 0.2
    unlikely_below: float = 0.1
    edges: Literal["indeterminate"] = "indeterminate"

    def band(self, score: float | None) -> SpliceAiBand | None:
        """The band for a SpliceAI delta score (None when no score is captured)."""
        if score is None:
            return None
        if score > self.likely_above:
            return SpliceAiBand.LIKELY
        if score < self.unlikely_below:
            return SpliceAiBand.UNLIKELY
        return SpliceAiBand.INDETERMINATE


class SpliceRow(BaseModel):
    """One row of a splice path table: when it applies and what it gives.

    A row gives fixed ``points``, or a fraction of the path's SPL_PRD points
    (``prd_fraction``; SPL_SPA only), or says the path should be reconsidered
    (``reconsider``): the result contradicts the prediction.
    """

    model_config = ConfigDict(extra="forbid")

    when: str
    points: float | None = None
    prd_fraction: float | None = None
    reconsider: bool = False

    @model_validator(mode="after")
    def _one_kind_of_value(self) -> SpliceRow:
        kinds = [self.points is not None, self.prd_fraction is not None, self.reconsider]
        if sum(kinds) != 1:
            raise ValueError(f"row {self.when!r}: give points, a PRD fraction, or reconsider")
        return self

    def value(self, prd_points: float = 0.0) -> float | None:
        """The row's points (None for a reconsider row)."""
        if self.points is not None:
            return self.points
        if self.prd_fraction is not None:
            return self.prd_fraction * prd_points
        return None


def _srows(*rows: tuple[float, str]) -> list[SpliceRow]:
    return [SpliceRow(points=p, when=w) for p, w in rows]


class SplicePredictionConfig(BaseModel):
    """Configuration behind ``SPL_PRD_INIT``: the routing thresholds that pick a splice
    path, and each path's ordered initial-points table (the first row that applies)."""

    model_config = ConfigDict(extra="forbid")

    splice_routing: SpliceRoutingConfig = Field(default_factory=SpliceRoutingConfig)
    path_tables: dict[str, list[SpliceRow]]


def splice_prediction_config(params: dict) -> SplicePredictionConfig:
    """Read a ruleset's ``params`` dict back into the typed config."""
    return SplicePredictionConfig.model_validate(params)


_ALT_START = (-1.0, "an alternative in-frame start downstream has shown protein function")


def _orange(top: float) -> tuple[tuple[float, str], ...]:
    """The orange rows after the alternative start, from ``top`` (+6 or +3) down."""
    step = top / 3
    return (
        (top, ">50% of the protein removed or altered, or an entire critical domain"),
        (2 * step, ">25% removed or altered, or a portion of a critical domain"),
        (step, ">10% removed or altered, or a region with some evidence in the mechanism"),
    )


def _lower_orange_tail(damaging: float) -> tuple[tuple[float, str], ...]:
    """The lower-orange rows for <=10% of the protein: an in-frame deletion predictor.
    The damaging award is an open question (SM 6 and SM 11 text and figures differ);
    the figures' values are used."""
    return (
        (damaging, "<=10% removed or altered, and an in-frame predictor calls it damaging"),
        (0.0, "<=10% removed or altered, and no in-frame predictor score or indeterminate"),
        (-0.5, "<=10% removed or altered, and an in-frame predictor calls it benign"),
    )


_UNDER_TEN = (0.0, "<10% removed or altered, or the region's role is unknown")


def _prd_tables(wf: str, yellow: float, damaging: float) -> dict[str, list[SpliceRow]]:
    violet = "lilac" if wf == "intronic_synonymous" else "violet"
    return {
        f"{wf}.yellow": _srows((yellow, "frameshift with NMD predicted")),
        f"{wf}.upper_orange": _srows(_ALT_START, *_orange(yellow), _UNDER_TEN),
        f"{wf}.lower_orange": _srows(_ALT_START, *_orange(yellow), *_lower_orange_tail(damaging)),
        f"{wf}.blue": _srows((0.0, "splice effect indeterminate")),
        f"{wf}.{violet}": _srows((-1.0, "splice effect unlikely")),
    }


# SM 6 Figs 6, 10, 14, 15, 19; SM 11 Figs 2, 6, 10, 11, 15; SM 12 Figs 2, 6, 10.
SPL_PRD_INIT_V4 = SplicePredictionConfig(
    path_tables={
        **_prd_tables("missense", 3.0, 0.5),
        **_prd_tables("canonical_splice", 6.0, 1.0),
        **_prd_tables("intronic_synonymous", 3.0, 0.5),
    }
)


class SpliceAssayConfig(BaseModel):
    """Configuration behind ``SPL_SPA`` (SM 6, 11, 12).

    ``path_tables[path]`` is the path's ordered table: fixed points, a fraction of the
    path's SPL_PRD points, or reconsider the path. On ``construct_only_paths`` only
    controlled experiments (a minigene or an edited construct) count; elsewhere patient
    RNA counts too. On ``zero_when_prd_not_positive`` paths the assay gives 0.0 when
    SPL_PRD is 0.0 or below. ``calibrated_override``: a calibrated assay may adjust
    the table. A result that differs from the predicted product sends the analyst
    back to the path choice.
    """

    model_config = ConfigDict(extra="forbid")

    path_tables: dict[str, list[SpliceRow]]
    construct_only_paths: list[str] = Field(default_factory=list)
    zero_when_prd_not_positive: list[str] = Field(default_factory=list)
    calibrated_override: bool = True
    near_complete: str = (
        "100% aberrant product in vitro, or 50% in a patient sample with a second, "
        "transcriptionally functional allele"
    )


def splice_assay_config(params: dict) -> SpliceAssayConfig:
    """Read a ruleset's ``params`` dict back into the typed config."""
    return SpliceAssayConfig.model_validate(params)


def _spa_tables(wf: str, fractions: tuple[float, float, float]) -> dict[str, list[SpliceRow]]:
    violet = "lilac" if wf == "intronic_synonymous" else "violet"
    near, substantial, low = fractions
    likely = [
        SpliceRow(when="near-complete or complete aberrant product", prd_fraction=near),
        SpliceRow(when="substantial aberrant product", prd_fraction=substantial),
        SpliceRow(when="incomplete or no aberrant product", prd_fraction=low),
    ]
    return {
        f"{wf}.yellow": likely,
        f"{wf}.upper_orange": likely,
        f"{wf}.lower_orange": likely,
        f"{wf}.blue": _srows(
            (2.0, "clear presence of an aberrant product"),
            (1.0, "some, not fully convincing, evidence of an aberrant product"),
            (0.0, "inconclusive"),
            (-1.0, "some, not fully convincing, evidence of no aberrant product"),
            (-2.0, "clear absence of an aberrant product"),
        ),
        # SM 11 Fig 16 reads "no significant presence" for -2.0; the figure governs
        f"{wf}.{violet}": [
            SpliceRow(when="near-complete or complete aberrant product", reconsider=True),
            *_srows(
                (0.0, "low-level aberrant splicing"),
                (-2.0, "no significant aberrant product"),
            ),
        ],
    }


# SM 11 Figs 3, 7, 12, 16 (canonical yellow/orange reduce SPL_PRD); SM 6 Figs 7, 11,
# 16, 20 and SM 12 Figs 3, 7, 12, 16 (yellow/orange add to it).
SPL_SPA_V4 = SpliceAssayConfig(
    path_tables={
        **_spa_tables("missense", (1.0, 0.5, 0.0)),
        **_spa_tables("canonical_splice", (0.0, -0.25, -1.0)),
        **_spa_tables("intronic_synonymous", (1.0, 0.5, 0.0)),
    },
    # SM 6 violet allows patient RNA, with a caution (an open question)
    construct_only_paths=[
        "missense.blue",
        "canonical_splice.blue",
        "canonical_splice.violet",
        "intronic_synonymous.lilac",
    ],
    zero_when_prd_not_positive=["canonical_splice.upper_orange", "canonical_splice.lower_orange"],
)


# --------------------------------------------------------------------------- #
# Functional assays (svcv4:MIS_FXN, NUL_FXN, CDS_FXN, SPL_FXN, REG_FXN, NCG_FXN; SM 20)
# --------------------------------------------------------------------------- #

# SM 20 Tables 1 and 2: points for a test variant in the pathogenic (Table 1) or
# benign (Table 2) control range of a small experiment with no false positives or
# negatives. Row = number of benign controls (0-10); column = number of pathogenic
# controls (0-10).
_TABLE_1 = [
    [0.0] * 11,
    [0.0] * 11,
    [0.0, 0.0, 0.0] + [1.0] * 8,
    [0.0, 0.0] + [1.0] * 9,
    [0.0] + [1.0] * 6 + [2.0] * 4,
    [0.0, 1.0, 1.0] + [2.0] * 8,
    [0.0, 1.0] + [2.0] * 9,
    [0.0, 1.0] + [2.0] * 9,
    [0.0] + [2.0] * 10,
    [0.0] + [2.0] * 8 + [3.0] * 2,
    [0.0] + [2.0] * 4 + [3.0] * 6,
]
_TABLE_2 = [
    [0.0] * 11,
    [0.0] * 4 + [-1.0] * 4 + [-2.0] * 3,
    [0.0] * 3 + [-1.0] * 3 + [-2.0] * 5,
    [0.0] * 2 + [-1.0] * 3 + [-2.0] * 6,
    [0.0] * 2 + [-1.0] * 3 + [-2.0] * 6,
    [0.0] * 2 + [-1.0] * 3 + [-2.0] * 5 + [-3.0],
    [0.0] * 2 + [-1.0] * 3 + [-2.0] * 5 + [-3.0],
    [0.0] * 2 + [-1.0] * 2 + [-2.0] * 6 + [-3.0],
    [0.0] * 2 + [-1.0] * 2 + [-2.0] * 6 + [-3.0],
    [0.0] * 2 + [-1.0] * 2 + [-2.0] * 5 + [-3.0] * 2,
    [0.0] * 2 + [-1.0] * 2 + [-2.0] * 5 + [-3.0] * 2,
]


class AnimalModelRow(BaseModel):
    """One row of SM 20 Table 3 (engineered animal models)."""

    model_config = ConfigDict(extra="forbid")

    phenotype: str
    inheritance: str
    similarity: str
    points: float


class OrthologIdentity(BaseModel):
    """Protein identity bands for a species' ortholog (SM 20); percent identity."""

    model_config = ConfigDict(extra="forbid")

    high_above: float
    low_below: float | None = None


class FxnPathLimit(BaseModel):
    """What a path allows on an x_FXN line: a narrower points range, only some assay
    readouts, or nothing (``not_applicable``: the line is x_FXN_NA)."""

    model_config = ConfigDict(extra="forbid")

    min: float | None = None
    max: float | None = None
    readouts: list[str] = Field(default_factory=list)
    not_applicable: bool = False


class FunctionalAssayConfig(BaseModel):
    """Configuration behind a ``functional-assay-assessment`` code (SM 20).

    Gates (SM 20 Fig 1): no data is ND; an assay whose mechanism is not consistent with
    the MDE's pathogenic variants, or that cannot measure the VBC's molecular
    consequence, is NA. Strength comes from ``strength_sources``; small experiments
    with no false results read ``control_tables`` (indexed [benign controls][pathogenic
    controls]). Engineered animal models read ``animal_model_points`` (points only with
    high protein-level similarity; ``ortholog_identity`` bands). Several assays combine
    by ``combining``. ``excluded_assays`` names assays recorded elsewhere; patient
    samples count here only when ``patient_sample_min_unrelated`` or more unrelated
    carriers show the same abnormality. ``path_limits`` narrows the line on some paths.
    """

    model_config = ConfigDict(extra="forbid")

    strength_sources: list[str]
    control_tables: dict[Literal["pathogenicity", "benignity"], list[list[float]]]
    animal_model_points: list[AnimalModelRow]
    ortholog_identity: dict[str, OrthologIdentity]
    combining: dict[str, str]
    excluded_assays: dict[str, str]
    patient_sample_min_unrelated: int = 3
    path_limits: dict[str, FxnPathLimit] = Field(default_factory=dict)

    @model_validator(mode="after")
    def _tables_are_eleven_by_eleven(self) -> FunctionalAssayConfig:
        for name, grid in self.control_tables.items():
            if len(grid) != 11 or any(len(row) != 11 for row in grid):
                raise ValueError(f"control table {name} must be 11 x 11 (0-10 controls)")
        return self

    def control_points(
        self, direction: Literal["pathogenicity", "benignity"], benign: int, pathogenic: int
    ) -> float | None:
        """Table 1 or 2 points for the control counts; None beyond 10 controls."""
        if not (0 <= benign <= 10 and 0 <= pathogenic <= 10):
            return None
        return self.control_tables[direction][benign][pathogenic]

    def ortholog_band(self, species: str, identity_percent: float) -> str | None:
        """``high`` / ``low`` / ``intermediate`` for a species with bands, else None."""
        band = self.ortholog_identity.get(species)
        if band is None:
            return None
        if identity_percent > band.high_above:
            return "high"
        if band.low_below is not None and identity_percent < band.low_below:
            return "low"
        return "intermediate"


def functional_config(params: dict) -> FunctionalAssayConfig:
    """Read a ruleset's ``params`` dict back into the typed config."""
    return FunctionalAssayConfig.model_validate(params)


_SAME_MDE, _DISTINCT_MDE = "same as the human MDE", "distinct from the human MDE"
FXN_V4 = FunctionalAssayConfig(
    strength_sources=[
        "likelihood ratio (Brnich et al.)",
        "MaveMD calibration",
        "SM 20 Tables 1-2 (small experiments with no false results)",
        "other published calibration",
    ],
    control_tables={"pathogenicity": _TABLE_1, "benignity": _TABLE_2},
    animal_model_points=[
        AnimalModelRow(
            phenotype="high replication", inheritance=_SAME_MDE, similarity="high", points=4.0
        ),
        AnimalModelRow(
            phenotype="high replication", inheritance=_DISTINCT_MDE, similarity="high", points=3.0
        ),
        AnimalModelRow(
            phenotype="key features", inheritance=_SAME_MDE, similarity="high", points=2.0
        ),
        AnimalModelRow(
            phenotype="key features", inheritance=_DISTINCT_MDE, similarity="high", points=1.0
        ),
        AnimalModelRow(
            phenotype="similar phenotype", inheritance=_SAME_MDE, similarity="high", points=1.0
        ),
        AnimalModelRow(
            phenotype="no consistency", inheritance="any", similarity="not high", points=0.0
        ),
    ],
    ortholog_identity={
        "mouse": OrthologIdentity(high_above=90.0, low_below=70.0),
        "zebrafish": OrthologIdentity(high_above=80.0),
    },
    combining={
        "same readout, same direction": "the strongest assay only",
        "same readout, opposite directions": "sum",
        "distinct functions": "the assay most relevant to the disease mechanism",
    },
    excluded_assays={"rna_splicing": "SPL_SPA", "patient_derived": "LOC_PHE"},
)
_PROTEIN_FUNCTION = FxnPathLimit(readouts=["the amino-acid change's effect on protein function"])
_NA = FxnPathLimit(not_applicable=True)
_BENIGN_ONLY = FxnPathLimit(min=-8.0, max=0.0)
MIS_FXN_V4 = FXN_V4
NUL_FXN_V4 = FXN_V4.model_copy(
    update={
        "path_limits": {
            "exon_duplication.blue": _NA,  # SM 14: consequences unique to each event
            "noncoding_gene.whole_gene": FxnPathLimit(
                readouts=["complete loss of the gene"]
            ),  # SM 17
        }
    }
)
CDS_FXN_V4 = FXN_V4.model_copy(
    update={
        "path_limits": {
            "exon_duplication.violet": _NA,  # SM 14
            "inframe_indel.repeat": _PROTEIN_FUNCTION,  # SM 10
            "inframe_indel.non_repeat": _PROTEIN_FUNCTION,  # SM 10
            "start_lost.violet": _BENIGN_ONLY,  # SM 15
        }
    }
)
# Violet (lilac): benignity only; a pathogenic result sends the analyst back to the path.
SPL_FXN_V4 = FXN_V4.model_copy(update={"path_limits": dict.fromkeys(_SPLICE_VIOLET, _BENIGN_ONLY)})
REG_FXN_V4 = FXN_V4
NCG_FXN_V4 = FXN_V4
