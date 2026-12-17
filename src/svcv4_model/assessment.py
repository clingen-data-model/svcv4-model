"""Assessment registry — SVCv4 rulesets as a hierarchical method.

Two layers, deliberately separated:

- ``AssessmentType`` — a **pattern** (the general *type* of assessment). Its name
  is the ``methodType`` on an evidence-line ``Statement``. A pattern is **reusable**:
  the same pattern (e.g. ``functional-assay-assessment``) appears in many pathways.
- ``Ruleset`` — a **specific, registered ruleset**: one node of a workflow pathway,
  with a unique id ``<namespace>:<CODE>:<version>`` named for its SVCv4 code, its
  own configured ``params``, and a ``parent`` (its place in the hierarchy). A
  registered ruleset is **never reused** — each pathway node is its own id, even when
  two nodes share a ``method_type`` pattern (they may carry different values).

Rulesets belong to a ``Specification`` — one release of a namespace. ``svcv4`` is
the reserved **master** namespace for SVCv4 Sequence Variant Classification (SVC),
with releases ``4.0``, ``4.1``, …; "SVCv4" is the human label
for that 4.x line. The master defines every code with its default rules, values and
points. A **derived** specification (``<group>-svcv4``, e.g. ``vcep-hl-svcv4``) has its own
version, independent of the master's, and is based on exactly one master release —
never on another derived one, so there are two levels at most. A derived specification is a
**lazy full copy** of its master release: it registers only its overrides, additions
and removed codes, and every other code resolves to the master node, re-namespaced.

The whole **SVCv4 method** is therefore the tree of master ``Ruleset`` nodes; a
derived specification overrides individual nodes by id (same ``method_type``, its own
namespace).
"""

from __future__ import annotations

import re
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from svcv4_model.config import (
    CDS_FXN_V4,
    CDS_INF_V4,
    CDS_PATH_CAPS_V4,
    CDS_PRD_FXN_V4,
    CDS_PRD_INIT_V4,
    CDS_PRD_PATH_CAPS_V4,
    MIS_FXN_V4,
    MIS_INF_V4,
    MIS_PRD_FXN_V4,
    MIS_PRD_INIT_V4,
    NCG_FXN_V4,
    NCG_INF_V4,
    NCG_PRD_FXN_V4,
    NCG_PRD_INIT_V4,
    NUL_FXN_V4,
    NUL_INF_V4,
    NUL_PATH_CAPS_V4,
    NUL_PRD_FXN_V4,
    NUL_PRD_INIT_V4,
    NUL_PRD_PATH_CAPS_V4,
    PRD_EXON_REL_V4,
    PRD_MECH_EXON_REL_V4,
    PRD_MECH_V4,
    REG_FXN_V4,
    REG_INF_V4,
    REG_PRD_FXN_V4,
    REG_PRD_INIT_V4,
    SPL_FXN_V4,
    SPL_INF_V4,
    SPL_PATH_CAPS_V4,
    SPL_PRD_INIT_V4,
    SPL_PRD_SPA_FXN_V4,
    SPL_PRD_SPA_V4,
    SPL_SPA_V4,
)

GROUP = Literal["rollup", "initial", "adjuster", "module"]
DATA_ROLE = Literal["input", "gate", "router", "provenance"]
OUTPUT_KIND = Literal["points", "multiplier"]

#: The coded results of a line with no score, each an ``evidenceOutcome`` in the ``SVCv4``
#: system. Each counts 0 (manuscript).
UNSCORED_OUTCOMES: dict[str, str] = {
    "ND": "no data: none is available now, though some could arise",
    "NA": "not applicable: not relevant to the variant and the MDE's mechanism",
    "NE": "not evaluated: not searched",
}

MASTER_NAMESPACE = "svcv4"
MASTER_VERSION = "4.0"
# lowercase group tokens joined by single hyphens, ending in -svcv4 (e.g. vcep-hl-svcv4)
_DERIVED_NAMESPACE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*-svcv4$")
_VERSION = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")


def _check_namespace(namespace: str) -> str:
    if namespace != MASTER_NAMESPACE and not _DERIVED_NAMESPACE.match(namespace):
        raise ValueError(
            f"namespace '{namespace}' must be '{MASTER_NAMESPACE}' (master) or "
            "'<group>-svcv4' with lowercase tokens, e.g. 'vcep-hl-svcv4' (derived)"
        )
    return namespace


def _check_version(version: str) -> str:
    if not _VERSION.match(version):
        raise ValueError(f"version '{version}' must be dotted numbers, e.g. '4.0'")
    return version


class DataItemSpec(BaseModel):
    """One evidence data item a pattern consumes.

    ``key`` is the data item's stable id. ``path`` says where the input lives in the
    bundle structure (spec §4.3), in one of four forms: ``<dataItemName>.<field>`` for a
    DataItem on the line, ``proposition.<qualifier>``, ``line:<CODE>.score`` for another
    line's score, or ``evidence:<recordType>.<field>`` for a record field read directly.
    The DataItem and evidence forms may name one nested key as a third part. ``path`` is
    the pattern's default; a code can override it (``Ruleset.paths``, see
    :func:`data_item_path`). A code can also read data items its pattern does not list
    (``Ruleset.data_items``, see :func:`node_data_items`).
    """

    model_config = ConfigDict(extra="forbid")

    key: str
    role: DATA_ROLE
    description: str | None = None
    example: str | None = None
    path: str | None = None


class AssessmentType(BaseModel):
    """A reusable assessment **pattern** — the value of ``specifiedBy.methodType``."""

    model_config = ConfigDict(extra="forbid")

    method_type: str = Field(description="Stable, descriptive pattern name.")
    title: str
    group: GROUP
    output_kind: OUTPUT_KIND
    score_min: float | None = None
    score_max: float | None = None
    data_items: list[DataItemSpec] = Field(default_factory=list)
    params: list[str] = Field(default_factory=list)
    description: str | None = None


class Specification(BaseModel):
    """One release of a namespace: the master SVCv4 specification or a derived one.

    The master (``svcv4``) has no ``base``. A derived specification names the master
    release it copies in ``base`` (``"svcv4:4.0"``); its own ``version`` is independent
    (``vcep-hl-svcv4`` 1.0, 1.1, … may all rest on ``svcv4:4.0``).
    """

    model_config = ConfigDict(extra="forbid")

    namespace: str = Field(description="`svcv4` (master) or `<group>-svcv4` (derived).")
    version: str = Field(
        description="This release's version, e.g. `4.0` (master) or `1.0` (derived)."
    )
    base: str | None = Field(
        default=None,
        description="Derived only: the master release copied, as `svcv4:<version>`.",
    )
    removed_codes: list[str] = Field(
        default_factory=list,
        description="Derived only: master codes dropped from the copy (with their subtrees).",
    )
    label: str | None = None
    description: str | None = None

    @field_validator("namespace")
    @classmethod
    def _namespace_shape(cls, v: str) -> str:
        return _check_namespace(v)

    @field_validator("version")
    @classmethod
    def _version_shape(cls, v: str) -> str:
        return _check_version(v)

    @model_validator(mode="after")
    def _two_levels(self) -> Specification:
        if self.namespace == MASTER_NAMESPACE:
            if self.base is not None or self.removed_codes:
                raise ValueError("the master specification has no base and removes no codes")
            return self
        if self.base is None:
            raise ValueError(f"derived specification {self.id} needs a base master release")
        base_ns, _, base_version = self.base.partition(":")
        if base_ns != MASTER_NAMESPACE or not _VERSION.match(base_version):
            raise ValueError(
                f"base '{self.base}' must be a master release 'svcv4:<version>' — "
                "a derived specification cannot be derived from another derived one"
            )
        return self

    @property
    def id(self) -> str:
        return f"{self.namespace}:{self.version}"


class Ruleset(BaseModel):
    """A specific registered ruleset — one node of a pathway. Its id is never reused."""

    model_config = ConfigDict(extra="forbid")

    id: str = Field(description="`<namespace>:<CODE>:<version>` — value of `specifiedBy.id`.")
    code: str = Field(description="The SVCv4 code this node produces, e.g. `PRD_EXON_REL`.")
    label: str = Field(description="Human method name for this exact pathway node.")
    method_type: str = Field(description="The AssessmentType (pattern) this instantiates.")
    namespace: str = Field(
        default=MASTER_NAMESPACE,
        description="`svcv4` (master) or a derived namespace, e.g. `vcep-hl-svcv4`.",
    )
    version: str = Field(default=MASTER_VERSION, description="The specification release.")
    parent: str | None = Field(default=None, description="Parent ruleset id (hierarchy).")
    used_under: list[str] = Field(
        default_factory=list,
        description="For a shared step, the ruleset ids of the lines it sits under in a "
        "bundle (e.g. each family's `_PRD`). Its `parent` is where it is registered.",
    )
    params: dict[str, Any] = Field(default_factory=dict)
    provisional: bool = Field(
        default=False,
        description="True when this node's CODE is a provisional SVCv4 code/subcode "
        "(a deeper method-level subcode, or a cell beneath a leaf code).",
    )
    description: str | None = None
    paths: dict[str, str] = Field(
        default_factory=dict,
        description="Per-code data-item paths, keyed by DataItemSpec.key; they replace the "
        "pattern's default path for this node.",
    )
    data_items: list[DataItemSpec] = Field(
        default_factory=list,
        description="Data items this node reads beyond its pattern's, e.g. the fields a "
        "case-count cell reads in its own family's structure. Keys differ from the pattern's.",
    )

    @field_validator("id")
    @classmethod
    def _id_shape(cls, v: str) -> str:
        parse_ruleset_id(v)
        return v

    @model_validator(mode="after")
    def _id_matches_fields(self) -> Ruleset:
        expected = make_ruleset_id(self.namespace, self.code, self.version)
        if self.id != expected:
            raise ValueError(f"ruleset id '{self.id}' disagrees with its fields ('{expected}')")
        return self


# --------------------------------------------------------------------------- #
# id helpers
# --------------------------------------------------------------------------- #


def make_ruleset_id(namespace: str, code: str, version: str = MASTER_VERSION) -> str:
    """Ruleset ids are ``<namespace>:<CODE>:<version>`` — ``svcv4:POP_FRQ:4.0`` (master),
    ``vcep-hl-svcv4:POP_FRQ:1.0`` (derived)."""
    return f"{namespace}:{code}:{version}"


def parse_ruleset_id(rid: str) -> tuple[str, str, str]:
    """Split ``<namespace>:<CODE>:<version>``; raises ``ValueError`` on a malformed id."""
    parts = rid.split(":")
    if len(parts) != 3 or not parts[1]:
        raise ValueError(f"ruleset id '{rid}' must be '<namespace>:<CODE>:<version>'")
    namespace, code, version = parts
    return _check_namespace(namespace), code, _check_version(version)


# --------------------------------------------------------------------------- #
# registries + helpers
# --------------------------------------------------------------------------- #

ASSESSMENT_TYPES: dict[str, AssessmentType] = {}
RULESETS: dict[str, Ruleset] = {}
SPECIFICATIONS: dict[str, Specification] = {}


def register_specification(
    namespace: str,
    version: str,
    *,
    base: str | None = None,
    removed_codes: list[str] | tuple[str, ...] = (),
    label: str | None = None,
    description: str | None = None,
) -> Specification:
    """Register one specification release. A derived release's ``base`` must already be
    a registered master release, and every removed code must exist in it."""
    spec = Specification(
        namespace=namespace,
        version=version,
        base=base,
        removed_codes=list(removed_codes),
        label=label,
        description=description,
    )
    if spec.id in SPECIFICATIONS:
        raise ValueError(f"specification already registered (no reuse): {spec.id}")
    if spec.base is not None:
        if spec.base not in SPECIFICATIONS:
            raise ValueError(f"base {spec.base} of {spec.id} is not a registered release")
        base_ns, _, base_version = spec.base.partition(":")
        for code in spec.removed_codes:
            if make_ruleset_id(base_ns, code, base_version) not in RULESETS:
                raise ValueError(f"cannot remove {code}: not a code of {spec.base}")
    SPECIFICATIONS[spec.id] = spec
    return spec


def _pat(
    method_type: str,
    title: str,
    group: GROUP,
    output_kind: OUTPUT_KIND,
    smin: float | None = None,
    smax: float | None = None,
    params: tuple[str, ...] = (),
    data_items: tuple[DataItemSpec, ...] = (),
) -> None:
    ASSESSMENT_TYPES[method_type] = AssessmentType(
        method_type=method_type,
        title=title,
        group=group,
        output_kind=output_kind,
        score_min=smin,
        score_max=smax,
        params=list(params),
        data_items=list(data_items),
    )


def data_item_path(node: Ruleset, di: DataItemSpec) -> str | None:
    """Where ``node`` reads data item ``di``: its own override, else the pattern default."""
    return node.paths.get(di.key, di.path)


def node_data_items(node: Ruleset) -> list[DataItemSpec]:
    """Every data item ``node`` reads: its pattern's, at the path this node reads each
    one from (:func:`data_item_path`), then its own (``Ruleset.data_items``)."""
    pattern = ASSESSMENT_TYPES[node.method_type]
    return [
        di.model_copy(update={"path": data_item_path(node, di)}) for di in pattern.data_items
    ] + list(node.data_items)


def _di(
    key: str, role: DATA_ROLE, example: str | None = None, path: str | None = None
) -> DataItemSpec:
    return DataItemSpec(key=key, role=role, example=example, path=path)


def ruleset(
    code: str,
    label: str,
    method_type: str,
    *,
    parent: str | None = None,
    namespace: str = MASTER_NAMESPACE,
    version: str | None = None,
    params: dict[str, Any] | None = None,
    provisional: bool = False,
    description: str | None = None,
    paths: dict[str, str] | None = None,
    data_items: list[DataItemSpec] | tuple[DataItemSpec, ...] | None = None,
    used_under: list[str] | tuple[str, ...] | None = None,
) -> Ruleset:
    """Register one ruleset node in a registered specification release.

    In a derived release, a code the master also defines is an **override**: it must
    keep the master's ``method_type`` and, when no ``parent`` is given, keeps the
    master's place in the tree. Any other code is an **addition**. Removed codes can
    be neither overridden nor used as a parent.

    ``version`` defaults to the master release only for the master namespace; a derived
    release's version is its own, so it must be given explicitly.

    ``paths`` overrides the pattern's default data-item path for this code, keyed by
    the data item's ``key`` (see :func:`data_item_path`). ``data_items`` adds data items
    the pattern does not list (see :func:`node_data_items`). A derived override keeps the
    master's ``paths`` and ``data_items`` unless it gives its own.

    ``used_under`` names the codes a shared step sits under in a bundle (each must be
    registered first); the step itself is registered once, under ``parent``.
    """
    if version is None:
        if namespace != MASTER_NAMESPACE:
            raise ValueError(f"{namespace}:{code} needs an explicit version (derived release)")
        version = MASTER_VERSION
    if method_type not in ASSESSMENT_TYPES:
        raise ValueError(f"unknown method_type '{method_type}' for {code}")
    spec = SPECIFICATIONS.get(make_spec_id(namespace, version))
    if spec is None:
        raise ValueError(f"specification {namespace}:{version} is not registered")
    rid = make_ruleset_id(namespace, code, version)
    keys = {di.key for di in ASSESSMENT_TYPES[method_type].data_items}
    unknown = sorted(set(paths or {}) - keys)
    if unknown:
        raise ValueError(f"{code}: paths for keys its pattern does not have: {unknown}")
    own = [di.key for di in data_items or ()]
    clash = sorted((set(own) & keys) | {k for k in own if own.count(k) > 1})
    if clash:
        raise ValueError(f"{code}: data items repeat a key: {clash}")
    if rid in RULESETS:
        raise ValueError(f"ruleset id already registered (no reuse): {rid}")
    if spec.base is not None:
        if _removed_in(spec, code):
            raise ValueError(f"{code} is removed in {spec.id}; it cannot be overridden")
        master = _master_node(spec, code)
        if master is not None:
            if master.method_type != method_type:
                raise ValueError(
                    f"override {rid} must keep the master method_type '{master.method_type}'"
                )
            if parent is None and master.parent is not None:
                parent = parse_ruleset_id(master.parent)[1]
            if paths is None:
                paths = master.paths
            if data_items is None:
                data_items = master.data_items
    parent_id = make_ruleset_id(namespace, parent, version) if parent else None
    if parent_id is not None:
        try:
            resolve(parent_id)
        except KeyError:
            raise ValueError(f"parent {parent_id} not registered before {rid}") from None
    used_ids = [make_ruleset_id(namespace, c, version) for c in used_under or ()]
    for uid in used_ids:
        try:
            resolve(uid)
        except KeyError:
            raise ValueError(f"used_under {uid} not registered before {rid}") from None
    r = Ruleset(
        id=rid,
        code=code,
        label=label,
        method_type=method_type,
        namespace=namespace,
        version=version,
        parent=parent_id,
        used_under=used_ids,
        params=params or {},
        provisional=provisional,
        description=description,
        paths=dict(paths or {}),
        data_items=list(data_items or ()),
    )
    RULESETS[rid] = r
    return r


def make_spec_id(namespace: str = MASTER_NAMESPACE, version: str = MASTER_VERSION) -> str:
    return f"{namespace}:{version}"


def _master_node(spec: Specification, code: str) -> Ruleset | None:
    """The master node a derived release copies for ``code`` (None if it has none)."""
    base_ns, _, base_version = (spec.base or "").partition(":")
    return RULESETS.get(make_ruleset_id(base_ns, code, base_version))


def _removed_in(spec: Specification, code: str) -> bool:
    """True when ``code`` or any of its master ancestors is removed in ``spec``."""
    node = _master_node(spec, code)
    if code in spec.removed_codes:
        return True
    while node is not None and node.parent is not None:
        node = RULESETS[node.parent]
        if node.code in spec.removed_codes:
            return True
    return False


def resolve(rid: str) -> Ruleset:
    """The ruleset behind an id. In a derived release, a code it does not override
    resolves to its master node, copied under the derived id (the lazy full copy).
    Raises ``KeyError`` for an unknown or removed code."""
    if rid in RULESETS:
        return RULESETS[rid]
    namespace, code, version = parse_ruleset_id(rid)
    spec = SPECIFICATIONS.get(make_spec_id(namespace, version))
    if spec is None or spec.base is None:
        raise KeyError(rid)
    if _removed_in(spec, code):
        raise KeyError(f"{rid} (removed in {spec.id})")
    master = _master_node(spec, code)
    if master is None:
        raise KeyError(rid)
    parent = (
        make_ruleset_id(namespace, parse_ruleset_id(master.parent)[1], version)
        if master.parent
        else None
    )
    used_under = [
        make_ruleset_id(namespace, parse_ruleset_id(u)[1], version) for u in master.used_under
    ]
    return master.model_copy(
        update={
            "id": rid,
            "namespace": namespace,
            "version": version,
            "parent": parent,
            "used_under": used_under,
        }
    )


def children(rid: str) -> list[Ruleset]:
    """The child nodes of ``rid``; in a derived release, overrides and additions
    first, then the master's remaining children as lazy copies."""
    kids = [r for r in RULESETS.values() if r.parent == rid]
    namespace, code, version = parse_ruleset_id(rid)
    spec = SPECIFICATIONS.get(make_spec_id(namespace, version))
    if spec is None or spec.base is None:
        return kids
    master = _master_node(spec, code)
    if master is None:
        return kids
    seen = {r.code for r in kids}
    for m in [r for r in RULESETS.values() if r.parent == master.id]:
        if m.code in seen:
            continue
        try:
            copy = resolve(make_ruleset_id(namespace, m.code, version))
        except KeyError:
            continue  # removed in this release
        if copy.parent == rid:  # an override may have moved elsewhere
            kids.append(copy)
    return kids


def roots(namespace: str = MASTER_NAMESPACE, version: str = MASTER_VERSION) -> list[Ruleset]:
    """The top-level nodes of a specification release."""
    spec = SPECIFICATIONS.get(make_spec_id(namespace, version))
    if spec is None or spec.base is None:
        return [
            r
            for r in RULESETS.values()
            if r.parent is None and r.namespace == namespace and r.version == version
        ]
    base_ns, _, base_version = spec.base.partition(":")
    found: dict[str, Ruleset] = {}
    for m in roots(base_ns, base_version):
        try:
            found[m.code] = resolve(make_ruleset_id(namespace, m.code, version))
        except KeyError:
            continue
    for r in RULESETS.values():
        if r.parent is None and r.namespace == namespace and r.version == version:
            found[r.code] = r
    return list(found.values())


# --------------------------------------------------------------------------- #
# patterns (methodType vocabulary)
# --------------------------------------------------------------------------- #

_pat(
    "svcv4-method-assessment",
    "SVCv4 classification method",
    "rollup",
    "points",
    params=("classification_bands", "gdv_max_classification", "high_frequency_stop"),
    data_items=(
        _di(
            "gene_disease_validity",
            "gate",
            "Moderate",
            path="evidence:geneDiseaseValidityRecord.classification",
        ),
        _di("pop_frq_points", "gate", "the POP_FRQ line's score", path="line:POP_FRQ.score"),
    ),
)
_pat("human-observational-data-assessment", "Human Observational Data (HOD)", "rollup", "points")
_pat(
    "predictive-functional-data-assessment",
    "Predictive & Functional Data (PRD)",
    "rollup",
    "points",
    -8.0,
    10.0,
    params=("route_map", "route_conditions", "entry_gates", "gate_values"),
    data_items=(
        _di(
            "entry_workflows",
            "router",
            "missense",
            path="variantConsequence.entryWorkflows",
        ),
        _di(
            "molecular_consequence",
            "input",
            "SO:0001583 (missense variant)",
            path="variantConsequence.molecularConsequence",
        ),
        *(
            _di(key, "gate", example, path=f"variantConsequence.{field}")
            for key, field, example in (
                ("frame_preserved", "framePreserved", "false for a frameshift"),
                ("met1_affected", "met1Affected", "true for a start-lost VBC"),
                ("nmd_predicted", "nmdPredicted", "true"),
                ("non_stop_decay_predicted", "nonStopDecayPredicted", "false"),
                ("rescue_predicted", "rescuePredicted", "false"),
                ("alternative_start", "alternativeStart", "none | predicted | functional"),
                ("whole_gene", "wholeGene", "false"),
                ("first_coding_exon_deleted", "firstCodingExonDeleted", "false"),
                ("molecularly_tandem", "molecularlyTandem", "true"),
                ("both_breakpoints_in_cds", "bothBreakpointsInCds", "true"),
                ("gene_type", "geneType", "protein-coding"),
                ("intron_position", "intronPosition", "-2"),
                ("canonical_dinucleotide", "canonicalDinucleotide", "AG"),
                (
                    "splice_impact_predicted",
                    "spliceImpactPredicted",
                    "likely | indeterminate | unlikely",
                ),
                ("region_type", "regionType", "promoter | UTR | UTR intron | distal CRE"),
                ("includes_coding_region", "includesCodingRegion", "false"),
                ("cre_target_link_established", "creTargetLinkEstablished", "true"),
                ("gdv_moderate_or_above", "gdvModerateOrAbove", "true"),
                ("single_gene_only", "singleGeneOnly", "true"),
            )
        ),
    ),
)
# HOD — names as specified by the SVCv4 team
_pat(
    "population-observation-assessment",
    "Population observations (POP)",
    "rollup",
    "points",
    -10.0,
    0.0,
)
_pat(
    "population-frequency-assessment",
    "Population allele frequency",
    "initial",
    "points",
    -6.0,
    0.0,
    ("fold_thresholds", "lower_edge_inclusive"),
    (
        _di("faf", "input", "gnomAD FAF 0.000072", path="alleleFrequency.faf"),
        _di("daft", "input", "0.0000118", path="daft.value"),
        _di("allele_count", "input", "1 (no FAF; scores 0.0)", path="alleleFrequency.alleleCount"),
        _di("allele_number", "gate", path="alleleFrequency.alleleNumber"),
    ),
)
_pat(
    "population-observation-homo-hemizygote-assessment",
    "Homozygote / hemizygote burden",
    "initial",
    "points",
    -4.0,
    0.0,
    ("per_obs_weight", "count_from"),
    (
        _di("homozygote_count", "input", path="homozygoteTally.count"),
        _di("hemizygote_count", "input", path="homozygoteTally.observations"),
        _di("moi", "input", path="proposition.modeOfInheritanceQualifier"),
        _di("hmz_eligible", "gate", path="homozygoteTally.affectedExpectedInDatabase"),
        _di(
            "age_matched_penetrance",
            "gate",
            path="homozygoteTally.ageMatchedPenetrance",
        ),
    ),
)
_pat("clinical-observation-assessment", "Clinical observations (CLN)", "rollup", "points")
# The counting codes CLN_AFF, CLN_UAF, CLN_ALT, CLN_DNV and LOC_SEG are rollups by tree
# position (Q4, 2026-12-03): each sums its case-type cells under a cap, and the count x
# points rule sits on the cells (`case-count-grouping-assessment`). The fields each cell
# reads are on the cells; a counting code keeps only the gates that apply to it as a whole.
_pat(
    "affected-observation-assessment",
    "Affected proband",
    "rollup",
    "points",
    0.0,
    None,
    ("mono_table", "biallelic_table", "transcript_gate"),
    (
        _di(
            "moi",
            "gate",
            "AD, XLD, MT and XLR males → Table 1; AR and XLR females → Table 2; SD both",
            path="proposition.modeOfInheritanceQualifier",
        ),
        _di("pop_frq_points", "gate", "the POP_FRQ line's score", path="line:POP_FRQ.score"),
        _di("exon_relevance", "gate", "All/Most/Few", path="transcriptRelevance.exonRelevanceTier"),
    ),
)
_pat(
    "unaffected-observation-assessment",
    "Unaffected carrier",
    "rollup",
    "points",
    None,
    0.0,
    ("point_table",),
    (_di("moi", "gate", path="proposition.modeOfInheritanceQualifier"),),
)
_pat(
    "affected-alternative-observation-assessment",
    "Alternative cause",
    "rollup",
    "points",
    None,
    0.0,
    ("point_table",),
    (
        _di(
            "moi",
            "gate",
            "NA for AR MDEs and MDEs with multiple genetic contributors",
            path="proposition.modeOfInheritanceQualifier",
        ),
    ),
)
_pat(
    "affected-denovo-observation-assessment",
    "De-novo occurrence",
    "rollup",
    "points",
    0.0,
    None,
    ("point_table", "transcript_gate", "moi_applicability"),
    (
        _di("moi", "gate", path="proposition.modeOfInheritanceQualifier"),
        _di("pop_frq_points", "gate", "the POP_FRQ line's score", path="line:POP_FRQ.score"),
        _di("exon_relevance", "gate", "All/Most/Few", path="transcriptRelevance.exonRelevanceTier"),
    ),
)
_pat(
    "case-control-observation-assessment",
    "Case-control study",
    "initial",
    "points",
    None,
    None,
    (
        "or_threshold_exclusive",
        "ci_must_exclude",
        "points",
        "min_case_variant_count",
        "min_case_count",
        "controls_matched",
    ),
    (
        _di("odds_ratio", "input", path="caseControlStudyResult.oddsRatio"),
        _di("or_ci_lower", "input", path="caseControlStudyResult.oddsRatioCiLower"),
        _di("or_ci_upper", "input", path="caseControlStudyResult.oddsRatioCiUpper"),
        _di("case_count", "input", path="caseControlStudyResult.caseCount"),
        _di("case_variant_count", "input", path="caseControlStudyResult.caseVariantCount"),
        _di("control_count", "input", path="caseControlStudyResult.controlCount"),
        _di("controls_matched", "input", path="caseControlStudyResult.controlsMatched"),
    ),
)
_pat("locus-specificity-assessment", "Locus specificity (LOC)", "rollup", "points", -4.0, 4.0)
_pat(
    "specific-phenotype-assessment",
    "Phenotype specificity",
    "initial",
    "points",
    0.0,
    4.0,
    ("specificity_table", "semantic_similarity_max"),
    (
        _di(
            "gene_specificity_for_phenotypes",
            "input",
            path="locusPhenotypeSpecificity.geneSpecificity",
        ),
        _di(
            "testing.diagnostic_yield_for_phenotypes",
            "input",
            "one of the five SM 5 rows, e.g. 51 to 67%",
            path="locusPhenotypeSpecificity.diagnosticYieldBand",
        ),
        _di("non_segregation", "gate", path="locusPhenotypeSpecificity.nonSegregationObserved"),
        _di("semantic_similarity", "input", path="locusPhenotypeSpecificity.semanticSimilarity"),
        _di(
            "patient_sample_assay",
            "input",
            "an RNA-seq outlier or a validated episignature",
            path="locusPhenotypeSpecificity.patientSampleAssay",
        ),
    ),
)
_pat(
    "segregation-with-disease-assessment",
    "Co-segregation",
    "rollup",
    "points",
    -4.0,
    4.0,
    ("seg_point_tiers", "nonseg_flip", "nonseg_flip_moi", "cap_max"),
    (
        _di("moi", "gate", path="proposition.modeOfInheritanceQualifier"),
        _di("non_segregation", "gate", path="segregationObservation.affectedStatus"),
        _di(
            "multiple_loci",
            "gate",
            "false for a single-locus trait (LOC_SEG NA)",
            path="segregationObservation.multipleLoci",
        ),
    ),
)

# PFD — rollups + MIS_PRD (named by the team) + shared/proposed patterns
_pat("missense-variant-assessment", "Missense variant (MIS)", "rollup", "points", -8.0, 9.0)
_pat(
    "null-variant-assessment",
    "Null / nonsense variant (NUL)",
    "rollup",
    "points",
    -8.0,
    10.0,
    ("path_caps",),
)
_pat(
    "single-aa-change-prediction-assessment",
    "Single-AA-change prediction (MIS_PRD)",
    "rollup",
    "points",
    -4.0,
    4.0,
)
_pat(
    "null-predictive-assessment",
    "Null predictive roll-up (NUL_PRD)",
    "rollup",
    "points",
    0.0,
    10.0,
    ("path_caps",),
)
# ---- Predictive-initial patterns (x_PRD_INIT) ---- #
# Each produces the initial predictive points, which the shared SM 18 step then scales.
_pat(
    "insilico-predictor-assessment",
    "In-silico predictor spectrum (tool-agnostic)",
    "initial",
    "points",
    -4.0,
    4.0,
    # the TOOL is not in the code; the ruleset params configure the selectable set
    # of tools and each tool's band→points ranges.
    ("selectable_tools", "per_tool_bands", "selected_tool"),
    (
        _di(
            "predictor",
            "input",
            "the tool's name, e.g. REVEL",
            path="inSilicoPrediction.predictor",
        ),
        _di("raw_score", "input", path="inSilicoPrediction.score"),
    ),
)
_pat(
    "exon-relevance-assessment",
    "Mechanism and exon relevance adjuster (PRD_MECH_EXON_REL, PRD_EXON_REL, PRD_MECH)",
    "adjuster",
    "multiplier",
    0.0,
    1.0,
    # tier matrix; only_positive (apply weighting to positive points only); zero or
    # more mechanism-classification types (e.g. LOF) each with weighted values; and the
    # exon overrides. Each code reads its own axes (_EXON_ITEMS, _MECH_ITEMS).
    ("tier_multipliers", "only_positive", "mechanism_bands", "exon_overrides"),
    (
        _di(
            "initial_points",
            "input",
            "the points being scaled",
            path="line:*_PRD_INIT.score",
        ),
    ),
)
# The exon axis of the shared SM 18 steps (PRD_EXON_REL, PRD_MECH_EXON_REL).
_EXON_ITEMS: tuple[DataItemSpec, ...] = (
    _di("exon_relevance", "input", "All/Most/Few", path="transcriptRelevance.exonRelevanceTier"),
    _di(
        "mane_status",
        "gate",
        "an exon in neither MANE Select nor MANE Plus Clinical takes Few",
        path="transcriptRelevance.maneStatus",
    ),
    _di(
        "exon_known_irrelevant",
        "gate",
        "true: the exon is known not to be disease-relevant (x0)",
        path="transcriptRelevance.exonKnownIrrelevant",
    ),
    _di(
        "exon_has_established_pathogenic",
        "gate",
        "true: expert-classified or well-established P variants in the exon (no reduction)",
        path="transcriptRelevance.establishedPathogenicInExon",
    ),
)
# The mechanism axis of the shared SM 18 steps (PRD_MECH, PRD_MECH_EXON_REL).
_MECH_ITEMS: tuple[DataItemSpec, ...] = (
    _di(
        "mechanism_type",
        "input",
        "e.g. loss of function",
        path="evidence:molecularMechanismRecord.mechanism",
    ),
    _di(
        "mechanism_class",
        "input",
        "the classification value for that type",
        path="transcriptRelevance.mechanismClass",
    ),
    _di(
        "gene_disease_validity",
        "gate",
        "Moderate or above; Limited or below takes the Uncertain weight (x0)",
        path="evidence:geneDiseaseValidityRecord.classification",
    ),
)
_pat(
    "splice-assay-assessment",
    "Splice assay",
    "module",
    "points",
    -6.0,
    3.0,
    (
        "path_tables",
        "construct_only_paths",
        "zero_when_prd_not_positive",
        "calibrated_override",
        "near_complete",
    ),
    (
        _di("aberrant_product_level", "input", path="spliceAssayResult.aberrantProductLevel"),
        _di(
            "sample_source",
            "gate",
            "patient | engineered; some paths take engineered constructs only",
            path="spliceAssayResult.sampleSource",
        ),
        _di(
            "concordant_with_prediction",
            "router",
            "false: the product differs from the prediction; reconsider the path",
            path="spliceAssayResult.concordantWithPrediction",
        ),
    ),
)
_pat(
    "functional-assay-assessment",
    "Functional assay (generic)",
    "module",
    "points",
    -8.0,
    8.0,
    (
        "calibration",
        "strength_sources",
        "control_tables",
        "animal_model_points",
        "ortholog_identity",
        "combining",
        "excluded_assays",
        "patient_sample_min_unrelated",
        "path_limits",
    ),
    (
        _di(
            "mechanism_consistent",
            "gate",
            "the assay measures a mechanism consistent with the MDE's pathogenic variants; "
            "false: NA",
            path="functionalAssayResult.fidelityToMechanism",
        ),
        _di(
            "measures_vbc_consequence",
            "gate",
            "the assay can measure the VBC's molecular consequence; false: NA",
            path="functionalAssayResult.measuresVbcConsequence",
        ),
        _di(
            "assay_type",
            "gate",
            "RNA splicing assays count under SPL_SPA, patient samples under LOC_PHE",
            path="functionalAssayResult.assayType",
        ),
        _di(
            "sample_source",
            "gate",
            "patient | engineered",
            path="functionalAssayResult.sampleSource",
        ),
        _di("assay_result", "input", path="functionalAssayResult.result"),
        _di(
            "calibrated_weight",
            "input",
            "OddsPath, MaveMD calibration, or SM 20 Tables 1-2",
            path="functionalAssayResult.calibratedStrength",
        ),
        _di(
            "controls",
            "input",
            "pathogenic and benign control counts",
            path="functionalAssayResult.controls",
        ),
        _di(
            "calibration_source",
            "input",
            "where the calibration comes from",
            path="functionalAssayResult.calibrationSource",
        ),
        _di("odds_path", "input", "e.g. 0.043", path="functionalAssayResult.oddsPath"),
        _di(
            "functional_score",
            "input",
            "the VBC's score in the assay",
            path="functionalAssayResult.functionalScore",
        ),
    ),
)
_pat(
    "informative-variants-assessment",
    "Informative variants (generic)",
    "module",
    "points",
    -8.0,
    8.0,
    (
        "groups",
        "min_star_rating",
        "accept_svcv4_classified",
        "require_distinct_evidence",
        "require_circularity_check",
        "exclude_lp_prediction_only",
        "exclude_gof_mde_for_lof_vbc",
        "cap_min",
        "cap_max",
        "path_caps",
        "benign_only_paths",
    ),
    (
        _di(
            "informative_variant",
            "input",
            "same position or effect, per path (SM 19)",
            path="informativeVariant.variant",
        ),
        _di(
            "classification",
            "input",
            "Path/LP (clin-sig) · B/LB (not-sig) · Uncertain",
            path="informativeVariant.classification",
        ),
        _di(
            "star_rating",
            "gate",
            "the variant's ClinVar review status, e.g. 3 stars",
            path="informativeVariant.reviewStatus",
        ),
        _di(
            "classified_under_svcv4",
            "gate",
            "classified under SVCv4 standards; counts without ClinVar stars",
            path="informativeVariant.classifiedUnderSvcv4",
        ),
        _di(
            "distinct_from_vbc",
            "gate",
            "classified on evidence other than the VBC's",
            path="informativeVariant.distinctFromVbc",
        ),
        _di(
            "circularity",
            "gate",
            "no circularity found: the VBC was not used for this variant's classification",
            path="informativeVariant.circularity",
        ),
        _di(
            "prediction_only",
            "gate",
            "classified on predictive data alone; such an LP does not count",
            path="informativeVariant.predictiveEvidenceOnly",
        ),
        _di(
            "mde_mechanism",
            "gate",
            "the variant's MDE mechanism; a gain-of-function MDE does not count for a "
            "loss-of-function VBC",
            path="informativeVariant.mdeMechanism",
        ),
        _di(
            "in_path_window",
            "gate",
            "in the window the VBC's path sets; false excludes it",
            path="informativeVariant.inPathWindow",
        ),
    ),
)
_pat(
    "coding-sequence-variant-assessment",
    "Coding-sequence variant (CDS)",
    "rollup",
    "points",
    -8.0,
    10.0,
    ("path_caps",),
)
_pat(
    "coding-sequence-prediction-assessment",
    "Coding-sequence prediction (CDS_PRD)",
    "rollup",
    "points",
    -4.0,
    6.0,
    ("path_caps",),
)
_pat(
    "splice-variant-assessment",
    "Splice variant (SPL)",
    "rollup",
    "points",
    -8.0,
    10.0,
    ("path_caps",),
)
_pat(
    "splice-predictive-assessment",
    "Splice predictive roll-up (SPL_PRD)",
    "rollup",
    "points",
    -1.0,
    6.0,
)


_pat(
    "predictive-functional-combination-assessment",
    "Predictive + functional combination cap (x_PRD_FXN)",
    "rollup",
    "points",
    # the cap differs by family and by path, so each combination code carries its own
    params=("cap_min", "cap_max", "path_caps"),
)
_pat(
    "predictive-spliceassay-combination-assessment",
    "Splice prediction + assay combination cap (SPL_PRD_SPA)",
    "rollup",
    "points",
    -6.0,
    6.0,
    ("cap_min", "cap_max", "path_caps"),
)


_pat(
    "case-count-grouping-assessment",
    "Case-count grouping (n x per-case)",
    "initial",
    "points",
    params=("per_case_points", "cap"),
    data_items=(
        _di(
            "case_group",
            "input",
            "the field that places a case in its cell",
            path="affectedCaseObservation.phenotypeSpecificity",
        ),
        _di(
            "count",
            "input",
            "n unrelated cases/observations in this group",
            path="affectedCaseObservation.case",
        ),
    ),
)
_pat(
    "initial-points-by-path-assessment",
    "Initial points by path (the first table row that applies)",
    "initial",
    "points",
    -1.0,
    6.0,
    # splice_routing: SPL_PRD_INIT only (the thresholds that pick a splice path)
    ("path_tables", "splice_routing"),
    (
        _di(
            "workflow_path",
            "input",
            "the path through the variant-type workflow",
            path="proteinConsequencePrediction.workflowPath",
        ),
    ),
)
_WORKFLOW_PATH = _di(
    "workflow_path",
    "input",
    "the path through the variant-type workflow",
    path="proteinConsequencePrediction.workflowPath",
)
_pat(
    "null-initial-points-assessment",
    "Initial points by path, null (the first table row that applies)",
    "initial",
    "points",
    0.0,
    10.0,
    ("path_tables",),
    (
        _WORKFLOW_PATH,
        _di("nmd_predicted", "input", path="proteinConsequencePrediction.nmdPredicted"),
        _di(
            "ptc_distance_to_last_junction",
            "input",
            "nt; positive when the stop is upstream of the last exon-exon junction",
            path="proteinConsequencePrediction.ptcDistanceToLastJunction",
        ),
        _di(
            "non_stop_decay_predicted",
            "input",
            path="proteinConsequencePrediction.nonStopDecayPredicted",
        ),
        _di(
            "alt_start_rescue_predicted",
            "input",
            "whether a downstream in-frame start is predicted to rescue the protein",
            path="proteinConsequencePrediction.alternativeStart.rescuePredicted",
        ),
        _di(
            "alt_start_blocking_variants",
            "input",
            "P/LP PTC variants between the VBC and the alternative start",
            path="proteinConsequencePrediction.alternativeStart.candidateBlockingVariants",
        ),
    ),
)
_pat(
    "coding-sequence-initial-points-assessment",
    "Initial points by path, coding sequence (the first table row that applies)",
    "initial",
    "points",
    -4.0,
    6.0,
    ("path_tables", "indel_predictor"),
    (
        _WORKFLOW_PATH,
        _di(
            "protein_fraction_altered",
            "input",
            "the fraction of the protein removed, duplicated or disrupted",
            path="proteinConsequencePrediction.proteinFractionAltered",
        ),
        _di(
            "critical_domain_impact",
            "input",
            "entire | portion | some evidence | unknown: how the change meets a critical domain "
            "(SM 7) or a region with some evidence in the mechanism",
            path="proteinConsequencePrediction.criticalDomainImpact",
        ),
        _di(
            "alt_start_functional",
            "input",
            "the protein from the alternative start is shown to function normally",
            path="proteinConsequencePrediction.alternativeStart.functional",
        ),
        _di(
            "extension_beyond_native_stop",
            "input",
            "the extension length in amino acids",
            path="proteinConsequencePrediction.extensionBeyondNativeStop",
        ),
        _di(
            "similar_variant_interference",
            "input",
            "functional evidence from similar variants",
            path="proteinConsequencePrediction.similarVariantInterference",
        ),
        _di(
            "repeat_units",
            "input",
            "repeat units on the VBC's allele",
            path="simpleSequenceRepeat.vbcRepeatUnits",
        ),
        _di(
            "repeat_polymorphic",
            "input",
            "repeat length polymorphic in large control sets",
            path="simpleSequenceRepeat.polymorphicInControls",
        ),
        _di(
            "repeat_length_guidance",
            "gate",
            "disease-specific repeat-length guidance exists (SM 10 leaves the VBC to it)",
            path="simpleSequenceRepeat.knownRepeatLengthAssociation",
        ),
        _di(
            "indel_predictor",
            "input",
            "e.g. MutationTaster2021",
            path="inSilicoPrediction.predictor",
        ),
        _di("indel_prediction_score", "input", path="inSilicoPrediction.score"),
        _di(
            "indel_prediction_band",
            "input",
            "damaging | indeterminate | benign",
            path="inSilicoPrediction.band",
        ),
        _di(
            "indel_predictor_calibration",
            "input",
            "present only when the tool is calibrated; sets the +2 row",
            path="inSilicoPrediction.calibration",
        ),
        _di(
            "triplosensitivity",
            "input",
            "not triplosensitive | known triplosensitive; absent: no evidence either way",
            path="proteinConsequencePrediction.triplosensitivity",
        ),
    ),
)
_pat("regulatory-variant-assessment", "Regulatory change (REG)", "rollup", "points", -8.0, 10.0)
_pat("noncoding-gene-variant-assessment", "Non-coding gene (NCG)", "rollup", "points", -8.0, 10.0)
# Manuscript Table 3 gives REG_PRD -1 to +6; no SM 17 Figure 4 row is negative.
_pat(
    "regulatory-prediction-assessment",
    "Regulatory prediction roll-up (REG_PRD)",
    "rollup",
    "points",
    -1.0,
    6.0,
)
_pat(
    "noncoding-gene-prediction-assessment",
    "Non-coding gene prediction roll-up (NCG_PRD)",
    "rollup",
    "points",
    0.0,
    2.0,
)


# --------------------------------------------------------------------------- #
# master rulesets (the SVCv4 method as a hierarchy) — parent-first
# --------------------------------------------------------------------------- #

register_specification(
    MASTER_NAMESPACE,
    MASTER_VERSION,
    label="SVCv4 (svcv4 4.0) master specification",
    description="Every SVCv4 code and subcode with its default rules, values and points.",
)

# PFD routing. `entryWorkflows` on the PFD line's `variantConsequence` names the
# variant-type workflow (the bundle labels below); the route map gives the families
# that workflow can reach. Where it names two, the workflow's own gates (recorded on
# `variantConsequence`, listed in PFD_ENTRY_GATES) pick one; missense assesses both
# MIS and SPL, and an in-frame indel with a likely splice effect both CDS and SPL,
# and each keeps one by the selection rule in PFD's description. PFD_ROUTE_CONDITIONS
# lists the families a workflow reaches only when its gates say so.
PFD_ROUTE_MAP: dict[str, list[str]] = {
    "missense": ["MIS", "SPL"],
    "nonsense": ["NUL", "CDS"],
    "frameshift": ["NUL", "CDS"],
    "in-frame indel": ["CDS", "SPL"],
    "canonical splice": ["SPL"],
    "intronic": ["SPL"],
    "synonymous": ["SPL"],
    "exon deletion": ["NUL", "CDS"],
    "exon duplication": ["NUL", "CDS", "SPL"],
    "start lost": ["NUL", "CDS"],
    "stop lost": ["NUL", "CDS"],
    # SM 17: a promoter, UTR or distal CRE VBC; a UTR intron VBC that is predicted to
    # affect splicing takes the splice workflows (SM 11, 12) instead.
    "regulatory": ["REG", "SPL"],
    # SM 17: a VBC in a non-coding RNA gene; a whole-gene deletion takes the NUL
    # whole-gene path, and one predicted to affect splicing the splice workflows.
    "non-coding gene": ["NCG", "NUL", "SPL"],
}
#: Fields every `variantConsequence` carries, whatever the entry type. `mitochondrial`
#: is true for a VBC in the mitochondrial genome: with no introns there, splicing and
#: NMD do not apply (SM 22).
VARIANT_CONSEQUENCE_CORE_FIELDS: tuple[str, ...] = (
    "genesAffected",
    "geneType",
    "mitochondrial",
    "transcript",
    "transcriptStatus",
    "molecularConsequence",
    "changeType",
    "location",
    "entryWorkflows",
    "sourceRecords",
)
#: The gate fields a `variantConsequence` carries for each entry type: the facts the
#: pathway pages branch on to pick the family and branch. Each gate maps to the
#: condition under which it is asked (values of other gates or core fields), or None
#: when always asked. `nmdPredicted` is not asked for a mitochondrial VBC (SM 22).
#: `geneType` is a gate of exon deletion and duplication: in a non-coding RNA gene they
#: enter as "non-coding gene" instead (SM 13, 14).
_NUCLEAR = {"mitochondrial": False}
PFD_ENTRY_GATES: dict[str, dict[str, dict[str, Any] | None]] = {
    "missense": {"spliceImpactPredicted": None, "met1Affected": None},
    "nonsense": {"nmdPredicted": _NUCLEAR, "rescuePredicted": {"nmdPredicted": True}},
    "frameshift": {
        "framePreserved": None,
        "nmdPredicted": _NUCLEAR,
        "nonStopDecayPredicted": None,
        "rescuePredicted": {"nmdPredicted": True},
    },
    "in-frame indel": {"framePreserved": None, "spliceImpactPredicted": None},
    "canonical splice": {
        "intronPosition": None,
        "canonicalDinucleotide": None,
        "spliceImpactPredicted": None,
    },
    "intronic": {"intronPosition": None, "spliceImpactPredicted": None},
    "synonymous": {"spliceImpactPredicted": None},
    "exon deletion": {
        "geneType": None,
        "wholeGene": None,
        "firstCodingExonDeleted": {"wholeGene": False},
        "nmdPredicted": {"firstCodingExonDeleted": False, **_NUCLEAR},
        "alternativeStart": {"firstCodingExonDeleted": True},
    },
    "exon duplication": {
        "geneType": None,
        "wholeGene": None,
        "molecularlyTandem": {"wholeGene": False},
        "bothBreakpointsInCds": {"wholeGene": False},
        "nmdPredicted": {"bothBreakpointsInCds": True, **_NUCLEAR},
    },
    "start lost": {"met1Affected": None, "alternativeStart": None},
    "stop lost": {"nonStopDecayPredicted": None},
    "regulatory": {
        "regionType": None,
        "spliceImpactPredicted": None,
        "includesCodingRegion": None,
        "creTargetLinkEstablished": {"regionType": "distal CRE"},
        "gdvModerateOrAbove": {"regionType": "distal CRE"},
    },
    "non-coding gene": {
        "wholeGene": None,
        "singleGeneOnly": None,
        "spliceImpactPredicted": {"wholeGene": False},
    },
}
#: The values a gate may take, where it is not true/false. `spliceImpactPredicted`
#: follows the splice predictors' three outcomes (SM 11, 12); `alternativeStart` the
#: three start-lost options of SM 15 (and SM 13's first-coding-exon paths).
PFD_GATE_VALUES: dict[str, tuple[str, ...]] = {
    "spliceImpactPredicted": ("likely", "indeterminate", "unlikely"),
    "alternativeStart": ("none", "predicted", "functional"),
    "regionType": ("promoter", "UTR", "UTR intron", "distal CRE"),
}


#: Families a workflow reaches only under a condition on its gate values: SM 10 sends an
#: in-frame indel to SPL when a splice effect is likely; SM 14 lets the analyst use SPL
#: codes on the expert path of a duplication with a breakpoint outside the CDS; SM 17
#: sends a regulatory or non-coding gene VBC to SPL when a splice effect is likely, and
#: a whole non-coding RNA gene deletion to NUL instead of NCG.
PFD_ROUTE_CONDITIONS: dict[str, dict[str, dict[str, Any]]] = {
    "in-frame indel": {"SPL": {"spliceImpactPredicted": "likely"}},
    "exon duplication": {"SPL": {"bothBreakpointsInCds": False}},
    "regulatory": {"SPL": {"spliceImpactPredicted": "likely"}},
    "non-coding gene": {
        "NCG": {"wholeGene": False},
        "NUL": {"wholeGene": True},
        "SPL": {"wholeGene": False, "spliceImpactPredicted": "likely"},
    },
}


def _holds(when: dict[str, Any], value: dict[str, Any]) -> bool:
    return all(value.get(k) == v for k, v in when.items())


def routed_families(entry: str, value: dict[str, Any]) -> list[str]:
    """The families a `variantConsequence` with this entry type can reach, given its gate
    values (a conditional family only when its condition holds). Raises ``KeyError`` for
    an entry type outside PFD_ROUTE_MAP."""
    when = PFD_ROUTE_CONDITIONS.get(entry, {})
    return [f for f in PFD_ROUTE_MAP[entry] if f not in when or _holds(when[f], value)]


def required_gates(entry: str, value: dict[str, Any]) -> list[str]:
    """The gate fields a `variantConsequence` with this entry type must carry, given the
    gate values it already has (a conditional gate is asked only when its condition
    holds). Raises ``KeyError`` for an entry type outside PFD_ROUTE_MAP."""
    gates = PFD_ENTRY_GATES[entry]
    return [field for field, when in gates.items() if when is None or _holds(when, value)]


# SVCV4 — the whole method: the top-level classification Statement's specifiedBy.
ruleset(
    "SVCV4",
    "SVCv4 classification",
    "svcv4-method-assessment",
    params={
        # SM 1: B and LB include their upper edge; VUS-mid and above their lower edge.
        # Rows are [class, min, max, min inclusive, max inclusive]; None is unbounded.
        "classification_bands": [
            ["B", None, -4.0, False, True],
            ["LB", -4.0, -1.0, False, True],
            ["VUS-low", -1.0, 2.0, False, False],
            ["VUS-mid", 2.0, 4.0, True, False],
            ["VUS-high", 4.0, 6.0, True, False],
            ["LP", 6.0, 10.0, True, False],
            ["P", 10.0, None, True, False],
        ],
        # Manuscript Table 2: the highest class each gene-disease validity allows;
        # None = not classified under SVCv4 ("variant in a gene of uncertain significance").
        "gdv_max_classification": {
            "DEFINITIVE": "P",
            "STRONG": "P",
            "MODERATE": "LP",
            "LIMITED": "VUS-high",
            "DISPUTED": None,
            "REFUTED": None,
            "NOT_CLASSIFIED": None,
        },
        # SM 3 Figure 1: at 15x the DAFT or more, POP_FRQ -6.0 and every other code NA,
        # unless another source calls the VBC P/LP. The prose makes the stop optional.
        "high_frequency_stop": {"min_fold": 15, "optional": True, "unless_plp_elsewhere": True},
    },
    description="The top-level SVCv4 classification of the VBC",
)
ruleset(
    "HOD",
    "Human observational data",
    "human-observational-data-assessment",
    parent="SVCV4",
    description="Human observational data",
)
ruleset(
    "PFD",
    "Predictive and Functional Data",
    "predictive-functional-data-assessment",
    parent="SVCV4",
    params={
        "route_map": PFD_ROUTE_MAP,
        "route_conditions": PFD_ROUTE_CONDITIONS,
        "entry_gates": PFD_ENTRY_GATES,
        "gate_values": PFD_GATE_VALUES,
    },
    description=(
        "Predictive and functional data. The VBC's variantConsequence routes it to one "
        "or more families, each is assessed, and the selected family line supplies "
        "the PFD score. For a missense VBC, MIS and SPL are both assessed and the higher "
        "total applies; a negative splice total or a tie keeps MIS. A missense VBC that "
        "changes the start codon is assessed as start lost. An in-frame indel "
        "with a likely splice effect is assessed on CDS and SPL by the same rule; a "
        "negative splice total or a tie keeps CDS. For a frameshift whose new stop lies "
        "past the native stop, the violet CDS path and the non-stop decay (NUL) or "
        "extension (CDS) path are both assessed and the higher applies; they are never "
        "summed. An exon duplication with a breakpoint outside the CDS has no table: the "
        "analyst may assign NUL, CDS or SPL codes. A VBC that reaches both coding "
        "sequence and a promoter or UTR is assessed on its coding workflow and on REG; "
        "the higher total applies. A whole-gene deletion of a non-coding RNA gene is "
        "assessed on NUL, and a regulatory or non-coding gene VBC with a likely splice "
        "effect on SPL instead (SM 17). Exon deletions and duplications in a non-coding "
        "RNA gene enter as non-coding gene; one that reaches more than one gene falls "
        "under the CNV standards. In the mitochondrial genome splicing and NMD do not "
        "apply: SPL is recorded NA and NMD is not asked (SM 22)."
    ),
)
# POP
ruleset(
    "POP",
    "Population observations",
    "population-observation-assessment",
    parent="HOD",
    description="Population data",
)
ruleset(
    "POP_FRQ",
    "Population Frequency",
    "population-frequency-assessment",
    parent="POP",
    params={
        "fold_thresholds": [[0, 1.5, 0.0], [1.5, 5, -1.0], [5, 15, -3.0], [15, None, -6.0]],
        "lower_edge_inclusive": True,
    },
    description="Population allele frequency: the VBC's FAF vs the DAFT",
)
ruleset(
    "POP_HMZ",
    "Population Observations of Homozygotes/Hemizygotes",
    "population-observation-homo-hemizygote-assessment",
    parent="POP",
    params={
        "per_obs_weight": {"AD": -1.0, "SD": -0.5, "AR": -0.5, "XLD": -0.5, "XLR": -0.5},
        "count_from": 2,
    },
    description="Homozygous or hemizygous occurrences in a population database",
)
# CLN
# SM 4 Tables 1 to 3: points only when the VBC's exon is in all clinically relevant
# transcripts, halved for most.
_TRANSCRIPT_GATE = {"All": 1.0, "Most": 0.5, "Few": 0.0}
ruleset(
    "CLN",
    "Clinical observations",
    "clinical-observation-assessment",
    parent="HOD",
    description=(
        "Sum of CLN_AFF, CLN_UAF, CLN_ALT, CLN_DNV, CLN_CCS; no cap. When CLN_CCS scores "
        "above 0, CLN_AFF, CLN_ALT and CLN_UAF are NA (CLN_DNV kept)."
    ),
)
ruleset(
    "CLN_AFF",
    "Affected, Unrelated Observations",
    "affected-observation-assessment",
    parent="CLN",
    params={"transcript_gate": _TRANSCRIPT_GATE},
    description="Affected individuals carrying the VBC",
)
ruleset(
    "CLN_UAF",
    "Unaffected Observations",
    "unaffected-observation-assessment",
    parent="CLN",
    description=(
        "Unrelated unaffected individuals carrying the VBC (one per family), within the age "
        "range of the penetrance estimate"
    ),
)
ruleset(
    "CLN_ALT",
    "Affected Observations with Alternate Cause of Disease",
    "affected-alternative-observation-assessment",
    parent="CLN",
    description=(
        "An alternate explanation for the proband's disease: another P/LP variant. "
        "Not used for recessive MDEs or MDEs with multiple genetic contributors"
    ),
)
ruleset(
    "CLN_DNV",
    "Affected Observations with De Novo Variant Occurrence",
    "affected-denovo-observation-assessment",
    parent="CLN",
    params={
        "transcript_gate": _TRANSCRIPT_GATE,
        # SM 4: AR uses only the consistent row; mitochondrial MDEs never score.
        "moi_applicability": {
            "confirmed": ["AD", "SD", "AR", "XLD", "XLR"],
            "unconfirmed": ["AD", "SD", "XLD", "XLR-male"],
            "excluded": ["MT"],
        },
    },
    description="Affected individuals in whom the VBC occurred de novo",
)
ruleset(
    "CLN_CCS",
    "Case-Control Studies",
    "case-control-observation-assessment",
    parent="CLN",
    params={
        "or_threshold_exclusive": 5.0,
        "ci_must_exclude": 1.0,
        "points": 4.0,
        "min_case_variant_count": 5,
        "min_case_count": 100,
        "controls_matched": True,
    },
    description=(
        "Case-control studies comparing the variant in affected cases and in controls; "
        "cap to be set (Table 3 TBD)"
    ),
)
# LOC
ruleset(
    "LOC",
    "Locus specificity",
    "locus-specificity-assessment",
    parent="HOD",
    description="Locus specificity",
)
ruleset(
    "LOC_PHE",
    "Observation of Specific Phenotype",
    "specific-phenotype-assessment",
    parent="LOC",
    params={
        "specificity_table": [
            [82, None, 4.0],
            [68, 81, 3.0],
            [51, 67, 2.0],
            [33, 50, 1.0],
            [None, 33, 0.0],
        ],
        "semantic_similarity_max": 2.0,
    },
    description="Phenotype specificity, by diagnostic yield",
)
ruleset(
    "LOC_SEG",
    "Segregation of variant with disease",
    "segregation-with-disease-assessment",
    parent="LOC",
    params={
        "seg_point_tiers": {
            "LOC_SEG_AD_AFF_HET": 1.0,
            "LOC_SEG_AD_UNAFF_WT": 1.0,
            "LOC_SEG_AR_AFF_BIAL": 2.0,
            "LOC_SEG_AR_UNAFF_NONBIAL": 0.4,
            "LOC_SEG_SD_SEVERE_BIAL": 2.0,
            "LOC_SEG_SD_AFF_HET": 1.0,
            "LOC_SEG_SD_UNAFF_WT": 1.0,
            "LOC_SEG_XL_*": 1.0,
        },
        "nonseg_flip": -4.0,
        "nonseg_flip_moi": ["AD", "AR-homozygous", "XLD", "XLR"],
        "cap_max": 4.0,
    },
    description="Whether the VBC co-segregates with the MDE across a family",
)

# --- HOD sub-assessments: group similar cases -> n x per-case multiplier (SM 3/4/5) ---
# The case-type cells beneath a counting code. Each cell counts its cases and scores
# them (count x points); the counting code sums its cells under a cap.
# Per-code data-item paths for the shared cell patterns: the DataItem a cell reads
# depends on its family. Families not listed use the pattern default.
_CASE_COUNT_PATHS: dict[str, dict[str, str]] = {
    "CLN_DNV": {
        "case_group": "deNovoCaseObservation.phenotypeSpecificity",
        "count": "deNovoCaseObservation.case",
    },
    "CLN_UAF": {
        "case_group": "unaffectedIndividualObservation.ageMatchedPenetrance",
        "count": "unaffectedIndividualObservation.case",
    },
    "CLN_ALT": {
        "case_group": "alternativeCauseObservation.expectedIfBothContribute",
        "count": "alternativeCauseObservation.case",
    },
    "LOC_SEG": {
        "case_group": "segregationObservation.affectedStatus",
        "count": "segregationObservation.case",
    },
    "MIS_INF": {
        "case_group": "informativeVariant.classification",
        "count": "informativeVariant.variant",
    },
    "NUL_INF": {
        "case_group": "informativeVariant.classification",
        "count": "informativeVariant.variant",
    },
    "CDS_INF": {
        "case_group": "informativeVariant.classification",
        "count": "informativeVariant.variant",
    },
    "SPL_INF": {
        "case_group": "informativeVariant.classification",
        "count": "informativeVariant.variant",
    },
    "REG_INF": {
        "case_group": "informativeVariant.classification",
        "count": "informativeVariant.variant",
    },
    "NCG_INF": {
        "case_group": "informativeVariant.classification",
        "count": "informativeVariant.variant",
    },
}
# Fields a family's cells read beyond the group and the count. They were listed on the
# counting code until it became a rollup (Q4); a field the cells already read as their
# group or count is not repeated.
_PROBAND_SEX = _di("proband_sex", "input", path="evidence:CaseObservation.sex")
_CASE_COUNT_ITEMS: dict[str, tuple[DataItemSpec, ...]] = {
    "CLN_DNV": (
        _di(
            "confirmed_parental_relationship",
            "input",
            path="deNovoCaseObservation.parentageConfirmed",
        ),
        _di("de_novo_rate_band", "input", path="deNovoCaseObservation.deNovoRateBand"),
        _di("vbc_region", "input", "coding / non-coding", path="deNovoCaseObservation.vbcRegion"),
        _PROBAND_SEX,
    ),
    "CLN_UAF": (
        _di("vbc_zygosity", "input", path="unaffectedIndividualObservation.zygosity"),
        _di("second_allele", "input", path="unaffectedIndividualObservation.secondAlleleFound"),
    ),
    "CLN_ALT": (
        _di("pheno_severity", "input", path="alternativeCauseObservation.phenotypeSeverity"),
        _di("additional_variants", "input", path="alternativeCauseObservation.alternativeVariant"),
        _di(
            "age_matched_penetrance",
            "input",
            path="alternativeCauseObservation.ageMatchedPenetrance",
        ),
        _di("recessive_disease", "input", path="alternativeCauseObservation.recessiveDisease"),
    ),
    "LOC_SEG": (_di("relatives", "input", path="segregationObservation.relative"),),
}
# SM 4 Table 2 and its biallelic section.
_ASSUMED_TRANS = (
    "Assumed in trans: the two variants were never seen in cis and each was confirmed in "
    "trans with a distinct P/LP variant in other probands, or the one parent tested carries "
    "only one of them."
)
_CTV_ALSO = (
    "A second variant classified P/LP only on evidence from the VBC, confirmed in trans, "
    "counts here."
)
_NONSEG_ENDS_COUNT = (
    "A single one ends co-segregation counting: LOC_SEG takes the non-segregation score "
    "(dominant, recessive homozygous, X-linked) and LOC_PHE is zeroed. An affected relative "
    "counts only if the phenocopy rate is zero or very low."
)
# No subtotal nodes (Q4): each counting code's cells sit directly under it. The mode of
# inheritance in the Proposition picks CLN_AFF's monoallelic or biallelic cells (its `moi`
# gate and tables). CLN_ALT's cells split by where the alternate variant lies, same gene
# or another gene, which each cell reads (`additional_variants`).
# case-count grouping cells (n x per-case). Each case type sits directly under the code
# that counts it; names follow the Author's Notebook (2026-12-14).
# (code, parent, label[, description when the label carries a threshold])
_CASE_TYPES: list[tuple[str, ...]] = [
    # CLN_AFF Table 1 (monoallelic) and Table 2 (biallelic). EXCL = other causes excluded
    # (all genes tested, non-genetic cause unlikely, no other variant of interest);
    # OPEN = another cause still possible.
    ("CLN_AFF_MONO_SPEC_EXCL", "CLN_AFF", "Monoallelic: specific phenotype, other causes excluded"),
    (
        "CLN_AFF_MONO_SPEC_OPEN",
        "CLN_AFF",
        "Monoallelic: specific phenotype, another cause still possible",
    ),
    (
        "CLN_AFF_MONO_CONS_EXCL",
        "CLN_AFF",
        "Monoallelic: consistent phenotype, other causes excluded",
    ),
    (
        "CLN_AFF_MONO_CONS_OPEN",
        "CLN_AFF",
        "Monoallelic: consistent phenotype, another cause still possible",
    ),
    (
        "CLN_AFF_MONO_HOT_MANY",
        "CLN_AFF",
        "Monoallelic: cancer hotspot, reported 10 or more times",
        "Monoallelic: cancer hotspot, reported many times",
    ),
    (
        "CLN_AFF_MONO_HOT_FEW",
        "CLN_AFF",
        "Monoallelic: cancer hotspot, reported 2 to 9 times",
        "Monoallelic: cancer hotspot, reported a few times",
    ),
    (
        "CLN_AFF_BIAL_RARE_CTP",
        "CLN_AFF",
        "Biallelic: other causes excluded, genotype likelihood 0.0001 or less, "
        "confirmed in trans with P/LP",
        "Biallelic: other causes excluded, rare genotype, confirmed in trans with P/LP",
    ),
    (
        "CLN_AFF_BIAL_RARE_ATP",
        "CLN_AFF",
        "Biallelic: other causes excluded, genotype likelihood 0.0001 or less, "
        "assumed in trans with P/LP",
        "Biallelic: other causes excluded, rare genotype, assumed in trans with P/LP. "
        + _ASSUMED_TRANS,
    ),
    (
        "CLN_AFF_BIAL_RARE_CTV",
        "CLN_AFF",
        "Biallelic: other causes excluded, genotype likelihood 0.0001 or less, "
        "confirmed in trans with a VUS",
        "Biallelic: other causes excluded, rare genotype, confirmed in trans with a VUS. "
        + _CTV_ALSO,
    ),
    (
        "CLN_AFF_BIAL_UNCM_CTP",
        "CLN_AFF",
        "Biallelic: other causes excluded, genotype likelihood above 0.0001 to 0.01, "
        "confirmed in trans with P/LP",
        "Biallelic: other causes excluded, uncommon genotype, confirmed in trans with P/LP",
    ),
    (
        "CLN_AFF_BIAL_UNCM_ATP",
        "CLN_AFF",
        "Biallelic: other causes excluded, genotype likelihood above 0.0001 to 0.01, "
        "assumed in trans with P/LP",
        "Biallelic: other causes excluded, uncommon genotype, assumed in trans with P/LP. "
        + _ASSUMED_TRANS,
    ),
    (
        "CLN_AFF_BIAL_UNCM_CTV",
        "CLN_AFF",
        "Biallelic: other causes excluded, genotype likelihood above 0.0001 to 0.01, "
        "confirmed in trans with a VUS",
        "Biallelic: other causes excluded, uncommon genotype, confirmed in trans with a VUS. "
        + _CTV_ALSO,
    ),
    (
        "CLN_AFF_BIAL_OPEN_CTP",
        "CLN_AFF",
        "Biallelic: another cause still possible, confirmed in trans with P/LP",
    ),
    (
        "CLN_AFF_BIAL_OPEN_ATP",
        "CLN_AFF",
        "Biallelic: another cause still possible, assumed in trans with P/LP",
        "Biallelic: another cause still possible, assumed in trans with P/LP. " + _ASSUMED_TRANS,
    ),
    (
        "CLN_AFF_BIAL_OPEN_CTV",
        "CLN_AFF",
        "Biallelic: another cause still possible, confirmed in trans with a VUS",
        "Biallelic: another cause still possible, confirmed in trans with a VUS. " + _CTV_ALSO,
    ),
    ("CLN_AFF_BIAL_EXCL_HOM", "CLN_AFF", "Biallelic: other causes excluded, homozygous"),
    ("CLN_AFF_BIAL_OPEN_HOM", "CLN_AFF", "Biallelic: another cause still possible, homozygous"),
    (
        "CLN_AFF_BIAL_EXCL_NON",
        "CLN_AFF",
        "Biallelic: other causes excluded, no second variant counted",
    ),
    (
        "CLN_AFF_BIAL_OPEN_NON",
        "CLN_AFF",
        "Biallelic: another cause still possible, no second variant counted",
    ),
    # CLN_UAF: <column>_<row>. Columns: DOM (dominant or semidominant, heterozygous),
    # HOM (recessive or X-linked, homozygous or hemizygous), TRANSP / TRANSLP (recessive
    # or X-linked, heterozygous with a P / an LP variant confirmed in trans). Rows: the
    # age-matched penetrance (NEAR near 100%, HIGH 80 to 100%, LOW under 80% or unknown).
    *(
        (
            f"CLN_UAF_{col}_{row}",
            "CLN_UAF",
            f"Unaffected: {col_text}, {row_text} age-matched penetrance",
            f"Unaffected: {col_text}, {row_desc} age-matched penetrance",
        )
        for col, col_text in (
            ("DOM", "dominant or semidominant, heterozygous"),
            ("HOM", "recessive or X-linked, homozygous or hemizygous"),
            ("TRANSP", "recessive or X-linked, with a P variant confirmed in trans"),
            ("TRANSLP", "recessive or X-linked, with an LP variant confirmed in trans"),
        )
        for row, row_text, row_desc in (
            ("NEAR", "near 100%", "near-complete"),
            ("HIGH", "80 to 100%", "high"),
            ("LOW", "under 80% or unknown", "low or unknown"),
        )
    ),
    (
        "CLN_UAF_NON",
        "CLN_UAF",
        "Unaffected: recessive or X-linked, heterozygous, no P/LP confirmed in trans",
    ),
    # CLN_ALT (SM 4 Table 4): SAME gene or OTHER gene; ONE contributes, BOTH contribute,
    # or REC (the recessive disease is absent despite a P/LP in trans).
    (
        "CLN_ALT_SAME_BOTH",
        "CLN_ALT",
        "Alternate cause in the same gene; both variants contribute",
    ),
    (
        "CLN_ALT_SAME_ONE",
        "CLN_ALT",
        "Alternate cause in the same gene; only one variant contributes",
    ),
    (
        "CLN_ALT_SAME_REC",
        "CLN_ALT",
        "Alternate cause in the same gene; the recessive disease is absent despite a P/LP "
        "confirmed in trans, age-matched penetrance over 80%",
        "Alternate cause in the same gene; the recessive disease is absent despite a P/LP "
        "confirmed in trans, high age-matched penetrance",
    ),
    (
        "CLN_ALT_OTHER_BOTH",
        "CLN_ALT",
        "Alternate cause in another gene; both variants contribute",
    ),
    (
        "CLN_ALT_OTHER_ONE",
        "CLN_ALT",
        "Alternate cause in another gene; only one variant contributes",
    ),
    # CLN_DNV: phenotype x parentage; unconfirmed cases by de novo rate band.
    ("CLN_DNV_SPEC_CONF", "CLN_DNV", "De novo: specific phenotype, parentage confirmed"),
    (
        "CLN_DNV_SPEC_UNCONF_HIGH",
        "CLN_DNV",
        "De novo: specific phenotype, not confirmed, de novo rate 50% or more",
        "De novo: specific phenotype, not confirmed, high de novo rate",
    ),
    (
        "CLN_DNV_SPEC_UNCONF_MID",
        "CLN_DNV",
        "De novo: specific phenotype, not confirmed, rate 10 to 49%",
        "De novo: specific phenotype, not confirmed, moderate de novo rate",
    ),
    (
        "CLN_DNV_SPEC_UNCONF_LOW",
        "CLN_DNV",
        "De novo: specific phenotype, not confirmed, rate 5 to 9%",
        "De novo: specific phenotype, not confirmed, low de novo rate",
    ),
    (
        "CLN_DNV_SPEC_UNCONF_NONE",
        "CLN_DNV",
        "De novo: specific phenotype, not confirmed, rate under 5% or unknown",
        "De novo: specific phenotype, not confirmed, very low or unknown de novo rate",
    ),
    ("CLN_DNV_CONS_CONF", "CLN_DNV", "De novo: consistent phenotype, parentage confirmed"),
    (
        "CLN_DNV_CONS_UNCONF_HIGH",
        "CLN_DNV",
        "De novo: consistent phenotype, not confirmed, rate 50% or more",
        "De novo: consistent phenotype, not confirmed, high de novo rate",
    ),
    (
        "CLN_DNV_CONS_UNCONF_MID",
        "CLN_DNV",
        "De novo: consistent phenotype, not confirmed, rate 10 to 49%",
        "De novo: consistent phenotype, not confirmed, moderate de novo rate",
    ),
    (
        "CLN_DNV_CONS_UNCONF_NONE",
        "CLN_DNV",
        "De novo: consistent phenotype, not confirmed, rate 9% or less or unknown",
        "De novo: consistent phenotype, not confirmed, low or unknown de novo rate",
    ),
    (
        "CLN_DNV_NONCOD_CONF",
        "CLN_DNV",
        "De novo: variant outside coding and adjacent intronic regions, parentage confirmed",
    ),
    (
        "CLN_DNV_NONCOD_UNCONF",
        "CLN_DNV",
        "De novo: variant outside coding and adjacent intronic regions, not confirmed",
    ),
    # LOC_SEG: inheritance x the relative's status x genotype; NONSEG rows.
    ("LOC_SEG_AD_AFF_HET", "LOC_SEG", "Dominant: affected relative, heterozygous"),
    ("LOC_SEG_AD_UNAFF_WT", "LOC_SEG", "Dominant: unaffected relative, wild type"),
    (
        "LOC_SEG_AR_AFF_BIAL",
        "LOC_SEG",
        "Recessive: affected relative, homozygous or compound heterozygous",
    ),
    (
        "LOC_SEG_AR_UNAFF_NONBIAL",
        "LOC_SEG",
        "Recessive: unaffected relative, heterozygous or wild type",
    ),
    (
        "LOC_SEG_SD_SEVERE_BIAL",
        "LOC_SEG",
        "Semidominant: severely affected relative, homozygous or compound heterozygous",
    ),
    ("LOC_SEG_SD_AFF_HET", "LOC_SEG", "Semidominant: affected relative, heterozygous"),
    ("LOC_SEG_SD_UNAFF_WT", "LOC_SEG", "Semidominant: unaffected relative, wild type"),
    ("LOC_SEG_XL_SEVERE_MALE_HEMI", "LOC_SEG", "X-linked: severely affected male, hemizygous"),
    (
        "LOC_SEG_XL_SEVERE_FEMALE_BIAL",
        "LOC_SEG",
        "X-linked: severely affected female, homozygous or compound heterozygous",
    ),
    ("LOC_SEG_XL_AFF_FEMALE_HET", "LOC_SEG", "X-linked: affected female, heterozygous"),
    ("LOC_SEG_XL_UNAFF_MALE_WT", "LOC_SEG", "X-linked: unaffected male, wild type"),
    # A non-segregation ends the counting (SM 5 Figure 2); its cell is not count x points.
    (
        "LOC_SEG_NONSEG_AFF",
        "LOC_SEG",
        "Non-segregation: affected relative without the variant",
        "Non-segregation: affected relative without the variant. " + _NONSEG_ENDS_COUNT,
    ),
    (
        "LOC_SEG_NONSEG_UNAFF",
        "LOC_SEG",
        "Non-segregation: unaffected relative with the variant, penetrance near 100%",
        "Non-segregation: unaffected relative with the variant, penetrance near complete. "
        + _NONSEG_ENDS_COUNT,
    ),
]
# SM 5 Figure 2: an affected row counts only at a zero or very low phenocopy rate, an
# unaffected row only at near-100% age-matched penetrance; non-segregations alike.
_CASE_TYPE_ITEMS: dict[str, tuple[DataItemSpec, ...]] = {
    c: (
        (_di("age_matched_penetrance", "gate", path="segregationObservation.ageMatchedPenetrance"),)
        if "_UNAFF" in c
        else (_di("phenocopy_rate_low", "gate", path="segregationObservation.phenocopyRateLow"),)
    )
    for c, p, *_ in _CASE_TYPES
    if p == "LOC_SEG"
}
# SM 4 Tables 1 and 2: what places a proband in its CLN_AFF row and column. The hotspot
# cells are left out: whether they count once per VBC or per proband is open with the authors.
_CASE_TYPE_ITEMS.update(
    {
        c: (
            _di("testing_extent", "input", path="affectedCaseObservation.testingExtent"),
            _di(
                "non_genetic_cause_excluded",
                "input",
                path="affectedCaseObservation.nonGeneticCauseExcluded",
            ),
            _di("vbc_zygosity", "input", path="affectedCaseObservation.zygosity"),
            _di(
                "second_allele",
                "input",
                "classification; confirmed or assumed in trans",
                path="affectedCaseObservation.secondAllele",
            ),
            _di(
                "second_allele_likelihood",
                "input",
                path="affectedCaseObservation.secondAllele.genotypeLikelihood",
            ),
            _di(
                "additional_variants",
                "input",
                "each with its classification",
                path="affectedCaseObservation.additionalVariants",
            ),
            _PROBAND_SEX,
        )
        for c, p, *_ in _CASE_TYPES
        if p == "CLN_AFF" and "_HOT_" not in c
    }
)
# Points per case (SM 4 Tables 1 to 5).
_CASE_TYPE_POINTS: dict[str, float] = {
    "CLN_AFF_MONO_SPEC_EXCL": 1.0,
    "CLN_AFF_MONO_SPEC_OPEN": 0.5,
    "CLN_AFF_MONO_CONS_EXCL": 0.5,
    "CLN_AFF_MONO_CONS_OPEN": 0.25,
    "CLN_AFF_MONO_HOT_MANY": 2.0,
    "CLN_AFF_MONO_HOT_FEW": 1.0,
    "CLN_AFF_BIAL_RARE_CTP": 3.0,
    "CLN_AFF_BIAL_RARE_ATP": 1.5,
    "CLN_AFF_BIAL_RARE_CTV": 1.5,
    "CLN_AFF_BIAL_UNCM_CTP": 2.0,
    "CLN_AFF_BIAL_UNCM_ATP": 1.0,
    "CLN_AFF_BIAL_UNCM_CTV": 1.0,
    "CLN_AFF_BIAL_OPEN_CTP": 1.0,
    "CLN_AFF_BIAL_OPEN_ATP": 0.75,
    "CLN_AFF_BIAL_OPEN_CTV": 0.5,
    "CLN_AFF_BIAL_EXCL_HOM": 1.0,
    "CLN_AFF_BIAL_OPEN_HOM": 0.5,
    "CLN_AFF_BIAL_EXCL_NON": 0.0,
    "CLN_AFF_BIAL_OPEN_NON": 0.0,
    **{
        f"CLN_UAF_{col}_{row}": pts * (0.5 if col == "TRANSLP" else 1.0)
        for col in ("DOM", "HOM", "TRANSP", "TRANSLP")
        for row, pts in (("NEAR", -4.0), ("HIGH", -2.0), ("LOW", 0.0))
    },
    "CLN_UAF_NON": 0.0,
    "CLN_ALT_SAME_BOTH": 0.0,
    "CLN_ALT_SAME_ONE": -0.5,
    "CLN_ALT_SAME_REC": -1.0,
    "CLN_ALT_OTHER_BOTH": 0.0,
    "CLN_ALT_OTHER_ONE": -0.5,
    "CLN_DNV_SPEC_CONF": 7.0,
    "CLN_DNV_SPEC_UNCONF_HIGH": 6.0,
    "CLN_DNV_SPEC_UNCONF_MID": 4.0,
    "CLN_DNV_SPEC_UNCONF_LOW": 3.0,
    "CLN_DNV_SPEC_UNCONF_NONE": 0.0,
    "CLN_DNV_CONS_CONF": 4.0,
    "CLN_DNV_CONS_UNCONF_HIGH": 3.0,
    "CLN_DNV_CONS_UNCONF_MID": 2.0,
    "CLN_DNV_CONS_UNCONF_NONE": 0.0,
    "CLN_DNV_NONCOD_CONF": 1.0,
    "CLN_DNV_NONCOD_UNCONF": 0.0,
}
for _c, _p, _lab, *_desc in _CASE_TYPES:
    ruleset(
        _c,
        _lab,
        "case-count-grouping-assessment",
        parent=_p,
        params=({"per_case_points": _CASE_TYPE_POINTS[_c]} if _c in _CASE_TYPE_POINTS else None),
        provisional=True,
        description=_desc[0] if _desc else _lab,
        paths=_CASE_COUNT_PATHS.get(_p),
        data_items=(*_CASE_COUNT_ITEMS.get(_p, ()), *_CASE_TYPE_ITEMS.get(_c, ())),
    )
# The x_FXN lines share the SM 20 gates and exclusions (SPLFXN-25, 28).
_FXN_GATES = (
    "Not applicable when the assay does not measure a mechanism consistent with the MDE, "
    "or cannot measure the VBC's molecular consequence."
)
_FXN_EXCLUDED = (
    "RNA splicing assays count under SPL_SPA, and assays of patient samples under LOC_PHE "
    "unless three or more unrelated carriers show the same abnormality."
)
_HELD = (
    "A held value, not an SVCv4 evidence code; the sub-codes and the held sum are both recorded."
)
# MIS: MIS = (MIS_PRD + MIS_FXN -> MIS_PRD_FXN) + MIS_INF
ruleset(
    "MIS",
    "Missense",
    "missense-variant-assessment",
    parent="PFD",
    description="A missense VBC",
)
ruleset(
    "MIS_PRD_FXN",
    "Missense predictive + functional (combination cap)",
    "predictive-functional-combination-assessment",
    parent="MIS",
    params=MIS_PRD_FXN_V4.model_dump(),
    provisional=True,
    description=f"Missense predictive + functional evidence, under a combination cap. {_HELD}",
)
ruleset(
    "MIS_PRD",
    "Single-AA-change prediction",
    "single-aa-change-prediction-assessment",
    parent="MIS_PRD_FXN",
    description="Single-AA-change prediction, scaled by exon relevance",
)
# MIS init spectrum: in-silico predictor only (tool selected in params, not the code).
# Missense predictors already capture mechanism, so its second step is PRD_EXON_REL,
# which reads no gene-disease mechanism data.
ruleset(
    "MIS_PRD_INIT",
    "Initial Evidence Points from In Silico Prediction (missense)",
    "insilico-predictor-assessment",
    parent="MIS_PRD",
    params=MIS_PRD_INIT_V4.model_dump(exclude_none=True),
    provisional=True,
    description=(
        "Missense in-silico predictor — initial predictive points (SM 6, Fig 2). For a "
        "missense VBC the analyst selects one ClinGen-approved calibrated predictor in "
        "advance; its raw score maps through that tool's calibration table (per_tool_bands) "
        "to an initial point value (−4 benign … +4 pathogenic). These points feed MIS_PRD "
        "and are then scaled by PRD_EXON_REL. Missense only. A specialisation may "
        "recalibrate a tool's bands, narrow selectable_tools, or pin selected_tool."
    ),
)
ruleset(
    "MIS_FXN",
    "Functional Assessment, missense",
    "functional-assay-assessment",
    parent="MIS_PRD_FXN",
    params=MIS_FXN_V4.model_dump(),
    description=(
        "Functional assays of the missense VBC. Not applicable when the assay does not "
        "measure a mechanism consistent with the MDE, or cannot assess an amino-acid change. "
        f"Calibrations may come from OddsPath or MaveMD. {_FXN_EXCLUDED}"
    ),
)
ruleset(
    "MIS_INF",
    "Informative variants for single amino acid change",
    "informative-variants-assessment",
    parent="MIS",
    params=MIS_INF_V4.model_dump(),
    description=(
        "Informative variants for a missense VBC (SM 6 Fig 4; SM 19 gates): distinct ranked "
        "variants at the same codon, counted by case type. MIS_INF_PLP_SAME_AA and "
        "MIS_INF_BLB_SAME_AA hold "
        "P/LP and B/LB variants with the same amino acid change; "
        "MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE and MIS_INF_BLB_DISTINCT_AA_GRANTHAM_GE hold "
        "those with a different amino acid that pass the Grantham test; MIS_INF_OTHER holds "
        "classified variants that fail it (no points); MIS_INF_MOTIF scores a VBC in a robust "
        "deleterious motif, once, only when no P/LP or B/LB variant counts. The params keep "
        "the group points (a to e) and motif_points the case types use. Only variants that "
        "act through the amino-acid change count; one that acts through splicing counts "
        "under SPL_INF. If exon relevance zeroed the prediction (Few), P/LP informative "
        "variants in that exon contradict it; re-evaluate both (SM 18)."
    ),
    data_items=[
        _di(
            "aa",
            "router",
            "same | distinct amino-acid change vs the VBC",
            path="informativeVariant.aminoAcid",
        ),
        _di(
            "grantham_distance",
            "input",
            "informative variant's Grantham distance; VBC−INF selects distinct-AA groups",
            path="informativeVariant.granthamDistance",
        ),
        _di(
            "vbc_grantham_distance",
            "input",
            "the VBC's own Grantham distance, compared with each informative variant's",
            path="informativeVariant.vbcGranthamDistance",
        ),
        _di(
            "motif_qualifying",
            "input",
            "VBC-level: in a robust deleterious motif (SM 7)",
            path="criticalRegion.kind",
        ),
        _di(
            "effect_mechanism",
            "router",
            "amino-acid | splice: how the informative variant acts",
            path="informativeVariant.effectMechanism",
        ),
    ],
)
# MIS_INF classes: each counts its informative variants (count x points).
for _c, _d in [
    ("MIS_INF_PLP_SAME_AA", "P/LP, same amino acid change"),
    (
        "MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE",
        "P/LP, distinct amino acid, Grantham distance no greater than the VBC's",
    ),
    (
        "MIS_INF_BLB_DISTINCT_AA_GRANTHAM_GE",
        "B/LB, distinct amino acid, Grantham distance no less than the VBC's",
    ),
    ("MIS_INF_BLB_SAME_AA", "B/LB, same amino acid change"),
    ("MIS_INF_OTHER", "Classified, but meets none of the four rows; no points"),
    ("MIS_INF_MOTIF", "The VBC is in a robust deleterious motif; once, only with no P/LP or B/LB"),
]:
    ruleset(
        _c,
        _d,
        "case-count-grouping-assessment",
        parent="MIS_INF",
        provisional=True,
        description=_d,
        paths=(
            {**_CASE_COUNT_PATHS["MIS_INF"], "case_group": "criticalRegion.kind"}
            if _c == "MIS_INF_MOTIF"
            else _CASE_COUNT_PATHS["MIS_INF"]
        ),
    )
# NUL: NUL = (NUL_PRD + NUL_FXN -> NUL_PRD_FXN) + NUL_INF
ruleset(
    "NUL",
    "Null",
    "null-variant-assessment",
    parent="PFD",
    params={"path_caps": NUL_PATH_CAPS_V4},
    description=(
        "A VBC predicted to make no protein from the allele (NMD, non-stop decay, "
        "whole-gene deletion, start loss with no usable alternative start)"
    ),
)
ruleset(
    "NUL_PRD_FXN",
    "Null predictive + functional (combination cap)",
    "predictive-functional-combination-assessment",
    parent="NUL",
    params=NUL_PRD_FXN_V4.model_dump(),
    provisional=True,
    description=f"Null predictive + functional evidence, under a combination cap. {_HELD}",
)
ruleset(
    "NUL_PRD",
    "Null predictive",
    "null-predictive-assessment",
    parent="NUL_PRD_FXN",
    params={"path_caps": NUL_PRD_PATH_CAPS_V4},
    description=(
        "Initial points, scaled by the mechanism and exon relevance step when positive "
        "(mechanism only for a whole-gene deletion, the one path that reaches the top of "
        "the range; not applied on paths that award zero or less)"
    ),
)
# NUL initial points: one ordered table per path (SM 8, 9, 13-16); the first row that
# applies gives the points.
ruleset(
    "NUL_PRD_INIT",
    "Initial evidence points (null)",
    "null-initial-points-assessment",
    parent="NUL_PRD",
    params=NUL_PRD_INIT_V4.model_dump(exclude_none=True, exclude_defaults=True),
    provisional=True,
    description=(
        "Initial points for a null VBC, from its path's table (first row that applies): "
        "nonsense or frameshift with NMD and no rescue, non-stop decay, start loss with no "
        "usable alternative start, an exon deletion with NMD or of the first coding exon, "
        "a whole-gene deletion, an exon duplication with NMD"
    ),
)
ruleset(
    "NUL_FXN",
    "Functional Assessment, null",
    "functional-assay-assessment",
    parent="NUL_PRD_FXN",
    params=NUL_FXN_V4.model_dump(),
    description=f"Functional assays of the null VBC. {_FXN_GATES} {_FXN_EXCLUDED}",
)
ruleset(
    "NUL_INF",
    "Informative variants for absent protein",
    "informative-variants-assessment",
    parent="NUL",
    params=NUL_INF_V4.model_dump(),
    description=(
        "Informative variants for a null VBC (SM 19), counted by case type: NUL_INF_PLP "
        "(eligible P and LP variants), NUL_INF_VUS (eligible VUS, no points) and NUL_INF_BLB "
        "(eligible B and LB variants). Which variants are eligible depends on the path; some "
        "paths cap the points more narrowly (path_caps). The params hold the SM 19 schedule: "
        "+1 per P or LP, +1 once if any is P; mirrored for B and LB. If exon relevance zeroed "
        "the prediction (Few), P/LP informative variants in that exon contradict it; "
        "re-evaluate both (SM 18)."
    ),
)
# NUL_INF classes: each counts its informative variants (count x points).
for _c, _d in [
    ("NUL_INF_PLP", "Eligible P and LP variants"),
    ("NUL_INF_VUS", "Eligible VUS"),
    ("NUL_INF_BLB", "Eligible B and LB variants"),
]:
    ruleset(
        _c,
        _d,
        "case-count-grouping-assessment",
        parent="NUL_INF",
        provisional=True,
        description=_d,
        paths=_CASE_COUNT_PATHS["NUL_INF"],
    )
# CDS: CDS = (CDS_PRD + CDS_FXN -> CDS_PRD_FXN) + CDS_INF
ruleset(
    "CDS",
    "Coding sequence",
    "coding-sequence-variant-assessment",
    parent="PFD",
    params={"path_caps": CDS_PATH_CAPS_V4},
    description=(
        "A VBC predicted to alter, shorten or extend the protein without losing the "
        "transcript (alternative-start rescue, no NMD, in-frame indels, extensions, "
        "in-CDS duplications)"
    ),
)
ruleset(
    "CDS_PRD_FXN",
    "CDS predictive + functional (combination cap)",
    "predictive-functional-combination-assessment",
    parent="CDS",
    params=CDS_PRD_FXN_V4.model_dump(),
    provisional=True,
    description=f"CDS predictive + functional evidence, under a combination cap. {_HELD}",
)
ruleset(
    "CDS_PRD",
    "Coding-sequence prediction",
    "coding-sequence-prediction-assessment",
    parent="CDS_PRD_FXN",
    params={"path_caps": CDS_PRD_PATH_CAPS_V4},
    description=(
        "Initial points, scaled by the mechanism and exon relevance step when positive "
        "(not applied on paths that award zero or less); only a whole-gene duplication "
        "reaches the bottom of the range"
    ),
)
# CDS initial points: one ordered table per path (SM 8, 9, 10, 13-16); in-frame indels
# read the repeat and protein-impact rows, or one indel predictor.
ruleset(
    "CDS_PRD_INIT",
    "Initial evidence points (coding sequence)",
    "coding-sequence-initial-points-assessment",
    parent="CDS_PRD",
    params=CDS_PRD_INIT_V4.model_dump(exclude_none=True, exclude_defaults=True),
    provisional=True,
    description=(
        "Initial points for a coding-sequence VBC, from its path's table (first row that "
        "applies): nonsense or frameshift rescued by an alternative start or without NMD, "
        "an extension past the native stop, an in-frame indel in or outside a repeat, an "
        "exon deletion without NMD or with an alternative start, start loss with an "
        "alternative start, an exon duplication inside the CDS without NMD, a whole-gene "
        "duplication"
    ),
)
ruleset(
    "CDS_FXN",
    "Functional Assessment, coding sequence",
    "functional-assay-assessment",
    parent="CDS_PRD_FXN",
    params=CDS_FXN_V4.model_dump(),
    description=f"Functional assays of the CDS VBC. {_FXN_GATES} {_FXN_EXCLUDED}",
)
ruleset(
    "CDS_INF",
    "Informative variants for altered RNA sequence",
    "informative-variants-assessment",
    parent="CDS",
    params=CDS_INF_V4.model_dump(),
    description=(
        "Informative variants for a coding-sequence VBC (SM 19), counted by case type: CDS_INF_PLP "
        "(eligible P and LP variants), CDS_INF_VUS (eligible VUS, no points) and CDS_INF_BLB "
        "(eligible B and LB variants). Which variants are eligible depends on the path; some "
        "paths cap the points more narrowly (path_caps). The params hold the SM 19 schedule: "
        "+1 per P or LP, +1 once if any is P; mirrored for B and LB. If exon relevance zeroed "
        "the prediction (Few), P/LP informative variants in that exon contradict it; "
        "re-evaluate both (SM 18)."
    ),
)
# CDS_INF classes: each counts its informative variants (count x points).
for _c, _d in [
    ("CDS_INF_PLP", "Eligible P and LP variants"),
    ("CDS_INF_VUS", "Eligible VUS"),
    ("CDS_INF_BLB", "Eligible B and LB variants"),
]:
    ruleset(
        _c,
        _d,
        "case-count-grouping-assessment",
        parent="CDS_INF",
        provisional=True,
        description=_d,
        paths=_CASE_COUNT_PATHS["CDS_INF"],
    )
# SPL: SPL = (SPL_PRD + SPL_SPA -> SPL_PRD_SPA) + SPL_FXN -> SPL_PRD_SPA_FXN
ruleset(
    "SPL",
    "Splice",
    "splice-variant-assessment",
    parent="PFD",
    params={"path_caps": SPL_PATH_CAPS_V4},
    description=(
        "A VBC's effect on splicing: canonical splice, intronic and synonymous VBCs, and the "
        "splice path of missense and in-frame indel VBCs"
    ),
)
ruleset(
    "SPL_PRD_SPA_FXN",
    "Splice (pred+assay) + functional (combination cap)",
    "predictive-functional-combination-assessment",
    parent="SPL",
    params=SPL_PRD_SPA_FXN_V4.model_dump(),
    provisional=True,
    description=(
        f"Splice prediction + splice assay + functional evidence, under a combination cap. {_HELD}"
    ),
)
ruleset(
    "SPL_PRD_SPA",
    "Splice prediction + assay (combination cap)",
    "predictive-spliceassay-combination-assessment",
    parent="SPL_PRD_SPA_FXN",
    params=SPL_PRD_SPA_V4.model_dump(),
    description=f"Splice prediction + splice assay, under a combination cap. {_HELD}",
)
ruleset(
    "SPL_PRD",
    "Splice predictive",
    "splice-predictive-assessment",
    parent="SPL_PRD_SPA",
    description="Splice predictive evidence, scaled by exon relevance",
)
# SPL initial points: the splice predictor's band picks the path; one ordered table per
# path (SM 6, 11, 12), the first row that applies.
ruleset(
    "SPL_PRD_INIT",
    "Prediction for alteration to splicing",
    "initial-points-by-path-assessment",
    parent="SPL_PRD",
    params=SPL_PRD_INIT_V4.model_dump(),
    provisional=True,
    description="Initial points from the predicted splice outcome and the region it alters",
    data_items=[
        _di("splice_prediction", "input", "SpliceAI Δ 0.82", path="splicePrediction.scores"),
        _di(
            "predicted_outcome",
            "router",
            "likely, indeterminate or unlikely; for a likely effect, the predicted product",
            path="splicePrediction.predictedOutcome",
        ),
        _di(
            "protein_fraction_altered",
            "input",
            "the fraction of the protein removed or altered (orange paths)",
            path="proteinConsequencePrediction.proteinFractionAltered",
        ),
        _di(
            "alternative_start",
            "input",
            "an alternative in-frame start shown to function (orange paths)",
            path="proteinConsequencePrediction.alternativeStart",
        ),
        _di(
            "ptc_distance_to_last_junction",
            "input",
            "nt; positive when the stop is upstream of the last exon-exon junction",
            path="proteinConsequencePrediction.ptcDistanceToLastJunction",
        ),
        _di(
            "indel_predictor",
            "input",
            "in-frame products (lower orange paths), e.g. MutationTaster2021",
            path="inSilicoPrediction.predictor",
        ),
        _di("indel_prediction_score", "input", path="inSilicoPrediction.score"),
        _di(
            "indel_prediction_band",
            "input",
            "damaging | indeterminate | benign",
            path="inSilicoPrediction.band",
        ),
        _di(
            "indel_predictor_calibration",
            "input",
            "present only when the tool is calibrated; sets the +2 row",
            path="inSilicoPrediction.calibration",
        ),
        _di(
            "critical_domain_impact",
            "input",
            "entire | portion | some evidence | unknown: how the change meets a critical domain "
            "(SM 7) or a region with some evidence in the mechanism",
            path="proteinConsequencePrediction.criticalDomainImpact",
        ),
    ],
)
ruleset(
    "SPL_SPA",
    "Observation of alteration to splicing",
    "splice-assay-assessment",
    parent="SPL_PRD_SPA",
    params=SPL_SPA_V4.model_dump(),
    description="RNA or minigene assays of the VBC's effect on splicing",
)
ruleset(
    "SPL_FXN",
    "Functional Assessment, splice",
    "functional-assay-assessment",
    parent="SPL_PRD_SPA_FXN",
    params=SPL_FXN_V4.model_dump(),
    description=(
        "Functional assays of the splice VBC's protein. Distinct from splice assays (SPL_SPA). "
        "An assay that cannot detect the splice consequence, such as a protein-level MAVE on "
        f"the missense splice path, is SPL_FXN_NA. {_FXN_GATES} {_FXN_EXCLUDED}"
    ),
)
ruleset(
    "SPL_INF",
    "Informative variants for alteration to splicing",
    "informative-variants-assessment",
    parent="SPL",
    params=SPL_INF_V4.model_dump(),
    data_items=[
        _di(
            "effect_mechanism",
            "router",
            "amino-acid | splice: how the informative variant acts",
            path="informativeVariant.effectMechanism",
        ),
    ],
    description=(
        "Informative variants for a splice VBC (SM 19), counted by case type: SPL_INF_PLP "
        "(eligible P and LP variants), SPL_INF_VUS (eligible VUS, no points) and SPL_INF_BLB "
        "(eligible B and LB variants). On the missense splice path, only variants that act "
        "through splicing count; one that acts through the amino-acid change counts under "
        "MIS_INF. Which variants are eligible depends on the path; some paths cap "
        "the points more narrowly (path_caps). The params hold the SM 19 schedule: +1 per "
        "P or LP, +1 once if any is P; mirrored for B and LB. If exon relevance zeroed the "
        "prediction (Few), P/LP informative variants in that exon contradict it; re-evaluate "
        "both (SM 18)."
    ),
)
# SPL_INF classes: each counts its informative variants (count x points).
for _c, _d in [
    ("SPL_INF_PLP", "Eligible P and LP variants"),
    ("SPL_INF_VUS", "Eligible VUS"),
    ("SPL_INF_BLB", "Eligible B and LB variants"),
]:
    ruleset(
        _c,
        _d,
        "case-count-grouping-assessment",
        parent="SPL_INF",
        provisional=True,
        description=_d,
        paths=_CASE_COUNT_PATHS["SPL_INF"],
    )
# REG (SM 17): REG = (REG_PRD + REG_FXN -> REG_PRD_FXN) + REG_INF. The manuscript names
# REG, REG_PRD, REG_FXN and REG_INF; the held and initial-points nodes are the model's.
# No practice variant reaches the family yet.
ruleset(
    "REG",
    "Regulatory change",
    "regulatory-variant-assessment",
    parent="PFD",
    description=(
        "A VBC with a predicted change in gene regulation: in a promoter or UTR, or in a "
        "distal regulatory element linked by experiment to a gene whose validity for the "
        "MDE is moderate or stronger"
    ),
)
ruleset(
    "REG_PRD_FXN",
    "REG predictive + functional (combination cap)",
    "predictive-functional-combination-assessment",
    parent="REG",
    params=REG_PRD_FXN_V4.model_dump(),
    provisional=True,
    description=f"REG predictive + functional evidence, under a combination cap. {_HELD}",
)
ruleset(
    "REG_PRD",
    "Prediction, change in gene regulation",
    "regulatory-prediction-assessment",
    parent="REG_PRD_FXN",
    description=(
        "Initial points scaled by the mechanism and relevance matrix, where the mechanism "
        "must be consistent with the predicted direction of effect"
    ),
)
ruleset(
    "REG_PRD_INIT",
    "Initial evidence points, change in gene regulation",
    "initial-points-by-path-assessment",
    parent="REG_PRD",
    params=REG_PRD_INIT_V4.model_dump(exclude_none=True, exclude_defaults=True),
    paths={"workflow_path": "regulatoryImpactPrediction.criterion"},
    provisional=True,
    description=(
        "Initial points for the change in gene regulation, 0.0 to +6.0, from the first "
        "row of the promoter or UTR table that applies; a distal regulatory element has "
        "no table, and an expert adapts those rows (SM 17)"
    ),
)
ruleset(
    "REG_FXN",
    "Functional assessment, change in gene regulation",
    "functional-assay-assessment",
    parent="REG_PRD_FXN",
    params=REG_FXN_V4.model_dump(),
    description=(
        "Functional assays of the VBC's effect (change in gene regulation). For a hypomorphic "
        "VBC, reduce or remove the points unless P/LP variants with a similar or lower effect "
        "were tested the same way. Take care with negative points: the VBC may act through "
        f"another mechanism, such as RNA stability. {_FXN_GATES} {_FXN_EXCLUDED}"
    ),
)
ruleset(
    "REG_INF",
    "Informative variants, change in gene regulation",
    "informative-variants-assessment",
    parent="REG",
    params=REG_INF_V4.model_dump(),
    description=(
        "Informative variants in the same region, binding site or motif, predicted to act "
        "through the same mechanism with the same or lesser impact (B/LB: same or greater) "
        "(SM 17), counted by case type: REG_INF_PLP, REG_INF_VUS (no points) and "
        "REG_INF_BLB. Capped at −8 to +8."
    ),
)
# REG_INF classes: each counts its informative variants (count x points).
for _c, _d in [
    ("REG_INF_PLP", "Eligible P and LP variants"),
    ("REG_INF_VUS", "Eligible VUS"),
    ("REG_INF_BLB", "Eligible B and LB variants"),
]:
    ruleset(
        _c,
        _d,
        "case-count-grouping-assessment",
        parent="REG_INF",
        provisional=True,
        description=_d,
        paths=_CASE_COUNT_PATHS["REG_INF"],
    )
# NCG (SM 17): NCG = (NCG_PRD + NCG_FXN -> NCG_PRD_FXN) + NCG_INF. The manuscript names
# NCG, NCG_PRD, NCG_FXN and NCG_INF; the held and initial-points nodes are the model's.
# No practice variant reaches the family yet.
ruleset(
    "NCG",
    "Non-coding gene",
    "noncoding-gene-variant-assessment",
    parent="PFD",
    description=(
        "A VBC with a predicted impact to a non-coding RNA gene, other than a deletion of "
        "the whole gene"
    ),
)
ruleset(
    "NCG_PRD_FXN",
    "NCG predictive + functional (combination cap)",
    "predictive-functional-combination-assessment",
    parent="NCG",
    params=NCG_PRD_FXN_V4.model_dump(),
    provisional=True,
    description=f"NCG predictive + functional evidence, under a combination cap. {_HELD}",
)
ruleset(
    "NCG_PRD",
    "Prediction, impact to a non-coding RNA gene",
    "noncoding-gene-prediction-assessment",
    parent="NCG_PRD_FXN",
    description=(
        "Initial points scaled by the mechanism and relevance matrix, where the mechanism "
        "must be consistent with the predicted direction of effect"
    ),
)
ruleset(
    "NCG_PRD_INIT",
    "Initial evidence points, impact to a non-coding RNA gene",
    "initial-points-by-path-assessment",
    parent="NCG_PRD",
    params=NCG_PRD_INIT_V4.model_dump(exclude_none=True, exclude_defaults=True),
    paths={"workflow_path": "criticalRegion.kind"},
    provisional=True,
    description=(
        "Initial points for the impact to a non-coding RNA gene, 0.0 or +2.0, from the "
        "first row that applies; there is no predictor row (SM 17)"
    ),
)
ruleset(
    "NCG_FXN",
    "Functional assessment, impact to a non-coding RNA gene",
    "functional-assay-assessment",
    parent="NCG_PRD_FXN",
    params=NCG_FXN_V4.model_dump(),
    description=(
        "Functional assays of the VBC's effect (impact to a non-coding RNA gene). "
        f"{_FXN_GATES} {_FXN_EXCLUDED}"
    ),
)
ruleset(
    "NCG_INF",
    "Informative variants, impact to a non-coding RNA gene",
    "informative-variants-assessment",
    parent="NCG",
    params=NCG_INF_V4.model_dump(),
    description=(
        "Informative variants for the same effect, counted by case type: NCG_INF_PLP, "
        "NCG_INF_VUS (no points) and NCG_INF_BLB. A variant counts only when independently "
        "shown to have the same mechanistic effect as the VBC; sharing the critical motif or "
        "region that set the initial points does not count (SM 17). Capped at −3 to +3."
    ),
    data_items=[
        _di(
            "same_mechanism_shown",
            "gate",
            "independently shown to have the same mechanistic effect as the VBC",
            path="informativeVariant.sameMechanismShown",
        ),
    ],
)
# NCG_INF classes: each counts its informative variants (count x points).
for _c, _d in [
    ("NCG_INF_PLP", "Eligible P and LP variants"),
    ("NCG_INF_VUS", "Eligible VUS"),
    ("NCG_INF_BLB", "Eligible B and LB variants"),
]:
    ruleset(
        _c,
        _d,
        "case-count-grouping-assessment",
        parent="NCG_INF",
        provisional=True,
        description=_d,
        paths=_CASE_COUNT_PATHS["NCG_INF"],
    )
# The shared second steps of the _PRD lines (SM 18 Figure 1 and its copies in SM 6 and
# 8-17). Each is registered once, under PFD, and sits under every family _PRD line in
# used_under. Its input is the score on the _PRD_INIT line beside it. A path with no
# second step records the step NA, with the reason in evidenceOutcome.description.
ruleset(
    "PRD_MECH_EXON_REL",
    "Molecular mechanism and exon relevance",
    "exon-relevance-assessment",
    parent="PFD",
    used_under=["NUL_PRD", "CDS_PRD", "SPL_PRD", "REG_PRD", "NCG_PRD"],
    params=PRD_MECH_EXON_REL_V4.model_dump(),
    data_items=[*_EXON_ITEMS, *_MECH_ITEMS],
    provisional=True,
    description=(
        "Exon relevance crossed with mechanism: the fraction of the initial points carried forward"
    ),
)
ruleset(
    "PRD_EXON_REL",
    "Exon relevance",
    "exon-relevance-assessment",
    parent="PFD",
    used_under=["MIS_PRD"],
    params=PRD_EXON_REL_V4.model_dump(),
    data_items=_EXON_ITEMS,
    provisional=True,
    description=(
        "Exon relevance alone (missense): the fraction of the initial points carried forward"
    ),
)
ruleset(
    "PRD_MECH",
    "Molecular mechanism",
    "exon-relevance-assessment",
    parent="PFD",
    used_under=["NUL_PRD"],
    params=PRD_MECH_V4.model_dump(),
    data_items=_MECH_ITEMS,
    provisional=True,
    description=(
        "Mechanism alone (whole-gene deletions): the fraction of the initial points carried forward"
    ),
)
# Frameshift, exon del/dup, start/stop-lost route into the NUL / CDS trees above —
# they add no new code families, only variant-type entry points, and select among the
# x_PRD_INIT_* spectra (protein-impact, alt-start, mechanism) per pathway.


# --------------------------------------------------------------------------- #
# example derived specification — override ONE node by id (same methodType, own namespace)
# --------------------------------------------------------------------------- #

# A derived release is a lazy full copy of svcv4 4.0: every code it does not override
# or remove resolves to the master node under vcep-cm-svcv4:<CODE>:1.0. The derived
# version (1.0) is the group's own, independent of the master release it rests on.
# NOTE: this example re-thresholds REVEL's bands. Under the proposed range-named
# subcode policy that is a definitional change (a new subcode), not a points-only
# override; it stays here as the registry example until those subcodes are modeled.
register_specification(
    "vcep-cm-svcv4",
    "1.0",
    base=make_spec_id(MASTER_NAMESPACE, MASTER_VERSION),
    label="Example Cardiomyopathy VCEP specification (MYH7)",
)

ruleset(
    "MIS_PRD_INIT",
    "In-silico predictor initial points (MYH7-recalibrated)",
    "insilico-predictor-assessment",
    namespace="vcep-cm-svcv4",
    version="1.0",
    params={
        # narrow the menu to the gene's validated predictor and pin it,
        "selectable_tools": ["REVEL"],
        "selected_tool": "REVEL",
        # then recalibrate REVEL's bands for MYH7 (illustrative thresholds).
        # Contiguous half-open bands — must cover [-inf, +inf] with no gap/overlap.
        "per_tool_bands": {
            "REVEL": [
                {"points": -1.0, "min": None, "max": 0.500},
                {"points": 0.0, "min": 0.500, "max": 0.700},
                {"points": 2.0, "min": 0.700, "max": 0.900},
                {"points": 4.0, "min": 0.900, "max": None},
            ]
        },
    },
    description=(
        "Gene-MYH7 recalibration of the missense in-silico initial-points code: same "
        "code and methodType as the baseline, but the selectable set is narrowed to REVEL "
        "and REVEL's bands are re-thresholded for MYH7. Demonstrates modifying a baseline "
        "configuration in a separate namespace without minting a new code."
    ),
)
