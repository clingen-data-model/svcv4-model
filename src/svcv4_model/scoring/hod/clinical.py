"""Reference (non-authoritative) scorers for Clinical Observations (SM 4, CLN codes).

Per-Case codes: benign CLN_UAF (Table 5) and CLN_ALT (Table 4); pathogenic CLN_AFF (mono Table 1
+ biallelic Table 2) and CLN_DNV (Table 3, de-novo). Scored per Case (one proband); the
cross-proband sum, summing CLN_AFF + CLN_DNV per proband, the CLN_CCS exclusivity rule, and the
AD ceiling-on-sum live in the later case-aggregation increment.
"""

from __future__ import annotations

from collections.abc import Callable

from svcv4_model.assessment import RULESETS
from svcv4_model.case import (
    MOI,
    AgeMatchedPenetrance,
    Case,
    CoOccurrenceLikelihood,
    Mde,
    PhaseConfidence,
    PhenoSeverity,
    PhenoSpecificity,
    Sex,
    TriState,
    Vbc,
    VbcRegion,
    Zygosity,
)
from svcv4_model.case_control import CaseControlStudyEvidence
from svcv4_model.mechanism import ExonRelevance
from svcv4_model.scoring.result import ScoreResult

_RECESSIVE_XL = frozenset({MOI.AR, MOI.XLD, MOI.XLR})


def _points(code: str) -> float:
    """A leaf code's per-case points, read from the code list (``svcv4:CODE:4.0``)."""
    return float(RULESETS[f"svcv4:{code}:4.0"].params["per_case_points"])


def _gate_factor(code: str, presence: ExonRelevance) -> float:
    """The code list's ``transcript_gate`` factor on CLN_AFF or CLN_DNV for an exon tier."""
    return float(RULESETS[f"svcv4:{code}:4.0"].params["transcript_gate"][presence.value.title()])


_PEN_GT_80 = frozenset({AgeMatchedPenetrance.PCT_80_100, AgeMatchedPenetrance.NEAR_100})


def _classify(classification: str | None) -> str | None:
    """Normalize the placeholder ``classification`` string to a category, or None.

    Returns 'P' / 'LP' / 'VUS' / 'B' / 'LB' (or None). ``AdditionalVariant`` /
    ``CompoundHetVariant`` carry ``classification`` as a placeholder str (not the
    ``VariantClassification`` enum -- a flagged model gap). Accepts the enum values
    (PATHOGENIC / LIKELY_PATHOGENIC / VUS / BENIGN / LIKELY_BENIGN) and the P / LP / VUS / B / LB
    shorthands, case-insensitively. (Keep in sync with VariantClassification if that enum changes.)
    """
    if classification is None:
        return None
    c = classification.strip().upper()
    if c in {"P", "PATHOGENIC"}:
        return "P"
    if c in {"LP", "LIKELY_PATHOGENIC"}:
        return "LP"
    if c == "VUS":
        return "VUS"
    if c in {"B", "BENIGN"}:
        return "B"
    if c in {"LB", "LIKELY_BENIGN"}:
        return "LB"
    return None


def _transcript_gate(code: str, pts: float, vbc: Vbc | None, prov: list[str]) -> float:
    """Apply the SM 4 Tables 1-3 header gate to a pathogenic CLN cell (``transcript_gate``).

    Points are assigned only when the exon(s) containing the VBC are in **all** clinically
    relevant transcripts, and are halved for **most**. Any other presence (``FEW``) means the
    row does not apply: 0.0, recorded with provenance. When the presence is not captured the
    points stand and provenance says so. Whether this is the same All/Most/Few classification
    as SM 18, and what applies to "some" or "none", are open questions for the authors.
    """
    presence = vbc.exon_in_relevant_transcripts if vbc is not None else None
    if presence is None:
        prov.append(
            f"{code}: transcript gate not captured (vbc.exon_in_relevant_transcripts) -> "
            "points stand as if the exon is in all relevant transcripts."
        )
        return pts
    factor = _gate_factor(code, presence)
    if factor == 1.0:
        return pts
    gated = pts * factor
    if factor:
        prov.append(
            f"{code}: {pts} x{factor} = {gated} (exon in {presence.value} relevant transcripts)"
        )
    else:
        prov.append(
            f"{code}: 0.0 -- the row does not apply (exon in {presence.value} relevant "
            "transcripts; SM 4 assigns points only for ALL, halved for MOST)."
        )
    return gated


def reference_score_cln_uaf(case: Case, *, moi: MOI | None) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) CLN_UAF benignity for one unaffected Case (SM 4
    Table 5). CSpec is authoritative. ``moi`` is required (picks the table column). Benignity-only.
    """
    prov: list[str] = [
        'CLN: "CLN" is the HOD grouping label; scored per Case (cross-proband sum + CLN_CCS '
        "exclusivity deferred to case aggregation)."
    ]
    pen = case.age_matched_penetrance

    col: str | None = None
    if moi in {MOI.AD, MOI.SD}:
        col = "dom"
    elif moi in _RECESSIVE_XL:
        z = case.vbc_zygosity
        if z in {Zygosity.HOM, Zygosity.HEMI}:
            col = "rec_homo_hemi"
        elif z == Zygosity.HET:
            trans = _classify(
                case.compound_het_variant.classification if case.compound_het_variant else None
            )
            col = {"P": "rec_trans_p", "LP": "rec_trans_lp"}.get(trans, "no_trans_plp")
        # z None -> col stays None -> _ND

    if col is None:
        prov.append("CLN_UAF: _ND (moi unknown, or recessive/XL VBC zygosity unknown)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)

    if col == "no_trans_plp":
        pts = 0.0
        prov.append("CLN_UAF: 0.0 (recessive/XL HET, no confirmed-trans P/LP -- SM 4 L203)")
    else:
        reduced = col == "rec_trans_lp"
        if pen == AgeMatchedPenetrance.NEAR_100:
            pts = -2.0 if reduced else -4.0
        elif pen == AgeMatchedPenetrance.PCT_80_100:
            pts = -1.0 if reduced else -2.0
        else:  # LT_80 or None -> SM 4 L203: unknown/low penetrance -> no points
            pts = 0.0
        prov.append(f"CLN_UAF: {pts} (col={col}, penetrance={pen})")

    return ScoreResult(
        parent_code="CLN",
        sub_code_points={"CLN_UAF": pts},
        parent_total=pts,
        provenance=prov,
        authoritative=False,
    )


def reference_score_cln_alt(case: Case, *, moi: MOI | None) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) CLN_ALT benignity for one affected Case whose
    phenotype is explained by a P/LP alternate cause (SM 4 Table 4). CSpec is authoritative.
    ``moi`` accepted for signature parity with the other CLN scorers (not consumed). Benignity-only.
    """
    prov: list[str] = [
        'CLN: "CLN" is the HOD grouping label; scored per Case (cross-proband sum deferred).'
    ]
    # _classify now also returns truthy VUS/B/LB, so gate explicitly on P/LP (not truthiness)
    plp_alts = [v for v in case.additional_variants if _classify(v.classification) in {"P", "LP"}]
    if not plp_alts:
        prov.append("CLN_ALT: _ND (no P/LP alternate-cause variant -- Table 4 gate)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)

    sev = case.pheno_severity
    if sev is None:
        prov.append("CLN_ALT: _ND (no pheno_severity)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)

    if sev == PhenoSeverity.MONO_GT_OR_BIALLELIC_EQ_EXPECTED:
        pts = 0.0
    elif sev == PhenoSeverity.MONO_EQ_EXPECTED:
        pts = -0.5
    else:  # BIALLELIC_LT_EXPECTED: -1.0 only if same-gene (ALTV) AND penetrance >80%
        same_gene = any(v.phase_in_ref_to_vbc is not None for v in plp_alts)
        pen_gt_80 = case.age_matched_penetrance in _PEN_GT_80
        pts = -1.0 if (same_gene and pen_gt_80) else 0.0
        prov.append(
            f"CLN_ALT BIALLELIC_LT_EXPECTED: same_gene={same_gene}, "
            f"penetrance>80%={pen_gt_80} (>80% = PCT_80_100/NEAR_100; SM 4 L198-200)"
        )
    prov.append(f"CLN_ALT: {pts} (pheno_severity={sev}; 'in expected zygosity' trusted to input)")

    return ScoreResult(
        parent_code="CLN",
        sub_code_points={"CLN_ALT": pts},
        parent_total=pts,
        provenance=prov,
        authoritative=False,
    )


# SM 4 Table 1 cells -> the code list's leaf codes (a P/LP alternative cause has no cell: 0.0).
_CLN_AFF_MONO_CODES = {
    PhenoSpecificity.SPECIFIC: {
        "best": "CLN_AFF_MONO_SPEC_EXCL",
        "middle": "CLN_AFF_MONO_SPEC_OPEN",
    },
    PhenoSpecificity.CONSISTENT: {
        "best": "CLN_AFF_MONO_CONS_EXCL",
        "middle": "CLN_AFF_MONO_CONS_OPEN",
    },
}


def reference_score_cln_aff_mono(
    case: Case, *, moi: MOI | None, vbc: Vbc | None = None
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) CLN_AFF pathogenic points for one affected
    monoallelic proband (SM 4 Table 1). CSpec is authoritative. ``moi`` accepted for signature
    parity (Table 1 has no MOI axis; table selection/routing is deferred to aggregation).
    ``vbc`` carries the transcript gate (``exon_in_relevant_transcripts``).
    """
    prov: list[str] = [
        'CLN: "CLN" is the HOD grouping label; scored per Case (table selection + cross-proband '
        "sum + the AD +1.0/proband ceiling-on-sum deferred to case aggregation)."
    ]
    pheno = case.pheno_specificity_for_mde
    if pheno is None:
        prov.append("CLN_AFF: _ND (no pheno_specificity_for_mde)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)

    if pheno == PhenoSpecificity.INCONSISTENT:
        pts = 0.0
        prov.append("CLN_AFF: 0.0 (phenotype INCONSISTENT -- SM 4 Table 1; -> CLN_UAF)")
    else:  # SPECIFIC or CONSISTENT
        cats = {_classify(v.classification) for v in case.additional_variants}
        t = case.testing
        thorough = (
            t is not None
            and t.covers_all_genes_relevant_to_mde == TriState.TRUE
            and t.non_genetic_etiology_excluded == TriState.TRUE
        )
        if cats & {"P", "LP"}:
            tier = "plp_alt"
        elif thorough and "VUS" not in cats:
            tier = "best"
        else:
            tier = "middle"
        code = _CLN_AFF_MONO_CODES[pheno].get(tier)
        pts = _points(code) if code else 0.0
        prov.append(f"CLN_AFF: {pts} (phenotype={pheno}, tier={tier})")
        pts = _transcript_gate("CLN_AFF", pts, vbc, prov)

    return ScoreResult(
        parent_code="CLN",
        sub_code_points={"CLN_AFF": pts},
        parent_total=pts,
        provenance=prov,
        authoritative=False,
    )


# SM 4 Table 1 hotspot row: (minimum report count, leaf code).
_CLN_AFF_HOTSPOT_BINS = ((10, "CLN_AFF_MONO_HOT_MANY"), (2, "CLN_AFF_MONO_HOT_FEW"))


def reference_score_cln_aff_hotspot(vbc: Vbc | None, *, moi: MOI | None) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) CLN_AFF points from the SM 4 Table 1 cancer
    hotspot row (November 2026 review version). CSpec is authoritative.

    VBC reported >= 10 times in a cancer hotspot database: +2.0; 2-9 times: +1.0; fewer, or not
    captured: no row (``_ND``). ASSUMPTION (open question for the authors): the row sits under
    "points per proband" but a hotspot count is a property of the variant, so it is scored
    **once per VBC**. The caller adds this result once to ``reference_aggregate_cln_cases``
    alongside the per-proband results (the per-proband combine does not add it). Table 1 is the
    monoallelic table, so an AR MDE has no hotspot row. The Tables 1-3 transcript gate applies.
    """
    prov: list[str] = [
        'CLN: "CLN" is the HOD grouping label; the hotspot row is scored once per VBC '
        "(an open question: SM 4 lists it under points per proband)."
    ]
    if moi == MOI.AR:
        prov.append("CLN_AFF hotspot: NA (AR MDE -- the hotspot row is in Table 1, monoallelic)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)
    count = vbc.cancer_hotspot_report_count if vbc is not None else None
    if count is None:
        prov.append("CLN_AFF hotspot: _ND (vbc.cancer_hotspot_report_count not captured)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)
    code = next((c for n, c in _CLN_AFF_HOTSPOT_BINS if count >= n), None)
    pts = _points(code) if code else None
    if pts is None:
        prov.append(f"CLN_AFF hotspot: _ND ({count} report(s); the row needs at least 2)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)
    prov.append(f"CLN_AFF hotspot: {pts} ({count} reports in a cancer hotspot database)")
    pts = _transcript_gate("CLN_AFF", pts, vbc, prov)
    return ScoreResult(
        parent_code="CLN",
        sub_code_points={"CLN_AFF": pts},
        parent_total=pts,
        provenance=prov,
        authoritative=False,
    )


# SM 4 Table 2 cells -> the code list's leaf codes. Rows: A1 rare co-occurrence (RARE), A2
# uncommon (UNCM), B incomplete testing (OPEN); "zero" (not consistent, or a P/LP alternative
# cause) has no cell. A homozygote's thorough rows share EXCL_HOM.
_TABLE2_CODES = {
    "A1": {
        "conf_plp": "CLN_AFF_BIAL_RARE_CTP",
        "assumed_plp": "CLN_AFF_BIAL_RARE_ATP",
        "conf_vus": "CLN_AFF_BIAL_RARE_CTV",
        "hom": "CLN_AFF_BIAL_EXCL_HOM",
        "none": "CLN_AFF_BIAL_EXCL_NON",
    },
    "A2": {
        "conf_plp": "CLN_AFF_BIAL_UNCM_CTP",
        "assumed_plp": "CLN_AFF_BIAL_UNCM_ATP",
        "conf_vus": "CLN_AFF_BIAL_UNCM_CTV",
        "hom": "CLN_AFF_BIAL_EXCL_HOM",
        "none": "CLN_AFF_BIAL_EXCL_NON",
    },
    "B": {
        "conf_plp": "CLN_AFF_BIAL_OPEN_CTP",
        "assumed_plp": "CLN_AFF_BIAL_OPEN_ATP",
        "conf_vus": "CLN_AFF_BIAL_OPEN_CTV",
        "hom": "CLN_AFF_BIAL_OPEN_HOM",
        "none": "CLN_AFF_BIAL_OPEN_NON",
    },
}


def _biallelic_column(case: Case) -> str | None:
    """SM 4 Table 2 column from the 2nd-variant status. None -> _ND (indeterminate zygosity)."""
    z = case.vbc_zygosity
    if z == Zygosity.HOM:
        return "hom"
    if z != Zygosity.HET:
        return None  # None or HEMI (hemizygous is Table 1, not biallelic) -> _ND
    ch = case.compound_het_variant
    if ch is None:
        return "none"  # no in-trans 2nd variant
    cls = _classify(ch.classification)
    if cls in {"P", "LP"}:
        # CompoundHetVariant asserts in-trans by construction; HIGH = confirmed, else assumed
        return "conf_plp" if ch.phase_confidence == PhaseConfidence.HIGH else "assumed_plp"
    if cls == "VUS":
        # only a confirmed-trans VUS scores; assumed-trans VUS = no points (SM 4 L75)
        return "conf_vus" if ch.phase_confidence == PhaseConfidence.HIGH else "none"
    return "none"


def reference_score_cln_aff_biallelic(
    case: Case, *, moi: MOI | None, vbc: Vbc | None = None
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) CLN_AFF pathogenic points for one affected
    biallelic proband (SM 4 Table 2). CSpec is authoritative. ``moi`` accepted for signature
    parity (Table 2 has no MOI axis; table selection/routing is deferred to aggregation).
    ``vbc`` carries the transcript gate (``exon_in_relevant_transcripts``).
    """
    prov: list[str] = [
        'CLN: "CLN" is the HOD grouping label; scored per Case (table selection + cross-proband '
        "sum + the AD ceiling-on-sum deferred to case aggregation)."
    ]
    pheno = case.pheno_specificity_for_mde
    if pheno is None:
        prov.append("CLN_AFF: _ND (no pheno_specificity_for_mde)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)

    col = _biallelic_column(case)
    if col is None:
        prov.append("CLN_AFF: _ND (VBC zygosity absent or hemizygous -- not a Table 2 column)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)

    cats = {_classify(v.classification) for v in case.additional_variants}
    if pheno == PhenoSpecificity.INCONSISTENT:
        row = "zero"
    elif cats & {"P", "LP"}:
        row = "zero"  # a P/LP alt cause -> CLN_ALT (SM 4 Table 2 row C)
    else:
        t = case.testing
        thorough = (
            t is not None
            and t.covers_all_genes_relevant_to_mde == TriState.TRUE
            and t.non_genetic_etiology_excluded == TriState.TRUE
            and "VUS" not in cats
        )
        if not thorough:
            row = "B"
        elif col == "hom":
            row = "A1"  # co-occurrence N/A for a homozygous variant (A1.hom == A2.hom)
        else:
            ch = case.compound_het_variant
            co = ch.co_occurrence_likelihood if ch else None
            if co == CoOccurrenceLikelihood.LT_0_0001:
                row = "A1"
            elif co == CoOccurrenceLikelihood.BETWEEN_0_0001_0_01:
                row = "A2"
            else:
                row = "B"  # rarity unestablished -> incomplete row

    code = _TABLE2_CODES.get(row, {}).get(col)
    pts = _points(code) if code else 0.0
    prov.append(f"CLN_AFF: {pts} (biallelic Table 2, column={col}, row={row})")
    pts = _transcript_gate("CLN_AFF", pts, vbc, prov)
    return ScoreResult(
        parent_code="CLN",
        sub_code_points={"CLN_AFF": pts},
        parent_total=pts,
        provenance=prov,
        authoritative=False,
    )


# SM 4 Table 3 cells -> the code list's leaf codes.
_CLN_DNV_CONFIRMED = {
    PhenoSpecificity.SPECIFIC: "CLN_DNV_SPEC_CONF",
    PhenoSpecificity.CONSISTENT: "CLN_DNV_CONS_CONF",
}
# Unconfirmed parentage, banded by the MDE's overall de novo rate (percent): each entry is
# (lower edge, leaf code), and a rate takes the first entry whose lower edge it reaches. The
# bands are 50% or more, 10-49% and 5-9% (SPECIFIC only), with under 5% (SPECIFIC) or 9% or
# less (CONSISTENT) and an unknown rate at 0.0. ASSUMPTION (open question for the authors): the
# printed bands leave gaps (49-50%, 9-10%); each band runs up to the next edge, so 49.5% is in
# the 10-49% band.
_CLN_DNV_UNCONFIRMED_BINS: dict[PhenoSpecificity, tuple[tuple[float, str], ...]] = {
    PhenoSpecificity.SPECIFIC: (
        (50.0, "CLN_DNV_SPEC_UNCONF_HIGH"),
        (10.0, "CLN_DNV_SPEC_UNCONF_MID"),
        (5.0, "CLN_DNV_SPEC_UNCONF_LOW"),
        (0.0, "CLN_DNV_SPEC_UNCONF_NONE"),
    ),
    PhenoSpecificity.CONSISTENT: (
        (50.0, "CLN_DNV_CONS_UNCONF_HIGH"),
        (10.0, "CLN_DNV_CONS_UNCONF_MID"),
        (0.0, "CLN_DNV_CONS_UNCONF_NONE"),
    ),
}
_BIALLELIC_MOI = frozenset({MOI.AR, MOI.XLR})


def _unconfirmed_dnv_points(row: PhenoSpecificity, rate: float | None) -> tuple[float, str]:
    """Points and a band label for an unconfirmed-parentage de novo (SM 4 Table 3)."""
    if row == PhenoSpecificity.INCONSISTENT:
        return 0.0, "phenotype not consistent"
    bins = _CLN_DNV_UNCONFIRMED_BINS[row]
    if rate is None:
        return _points(bins[-1][1]), "de novo rate unknown"
    edge, code = next((e, c) for e, c in bins if rate >= e)
    return _points(code), f"de novo rate {rate}% (band >= {edge}%, {code})"


def reference_score_cln_dnv(
    case: Case,
    *,
    moi: MOI | None,
    is_biallelic: bool | None = None,
    vbc: Vbc | None = None,
    mde: Mde | None = None,
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) CLN_DNV de-novo points for one affected proband
    (SM 4 Table 3, November 2026 review version), additive on CLN_AFF. CSpec is authoritative.

    - **Confirmed parentage:** SPECIFIC +7.0, CONSISTENT +4.0.
    - **Unconfirmed parentage:** binned by ``mde.de_novo_rate_percent`` (SPECIFIC +6/+4/+3/0,
      CONSISTENT +3/+2/0; unknown rate -> 0.0). In a biallelic (recessive) disorder an
      unconfirmed de novo scores 0.0.
    - **Non-coding VBC** (``vbc.region == NON_CODING``, beyond -16 acceptor / +5 donor):
      confirmed at most +1.0, unconfirmed 0.0.
    - **Mitochondrial MOI:** not applicable (no points recorded).
    - **Transcript gate** (Tables 1-3 header): halved when the VBC's exon is in MOST relevant
      transcripts, 0.0 when in FEW.

    The mono-vs-biallelic fold (biallelic disorders use the CONSISTENT row; SPECIFIC is
    mono-only) is driven by ``is_biallelic`` when given -- the per-proband combiner passes its
    routing decision, which handles XLR-by-sex and SD-by-zygosity. When ``is_biallelic`` is None
    (standalone callers) it falls back to the sex-agnostic ``moi in {AR, XLR}`` heuristic.
    """
    prov: list[str] = [
        'CLN: "CLN" is the HOD grouping label; scored per Case (cross-proband sum + summing '
        "CLN_AFF + CLN_DNV per proband deferred to case aggregation)."
    ]
    pheno = case.pheno_specificity_for_mde
    if pheno is None:
        prov.append("CLN_DNV: _ND (no pheno_specificity_for_mde)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)
    if moi == MOI.MT:
        prov.append("CLN_DNV: NA (mitochondrial MDE -- SM 4 does not use de novo evidence)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)

    biallelic = moi in _BIALLELIC_MOI if is_biallelic is None else is_biallelic
    row = pheno
    if biallelic and pheno == PhenoSpecificity.SPECIFIC:
        row = PhenoSpecificity.CONSISTENT
        prov.append("CLN_DNV: biallelic disorder -> SPECIFIC folds to CONSISTENT.")

    confirmed = case.confirmed_parental_relationship == TriState.TRUE
    region = vbc.region if vbc is not None else None
    rate = mde.de_novo_rate_percent if mde is not None else None

    if region == VbcRegion.NON_CODING:
        if row == PhenoSpecificity.INCONSISTENT:
            pts = 0.0
        else:
            pts = _points("CLN_DNV_NONCOD_CONF" if confirmed else "CLN_DNV_NONCOD_UNCONF")
        prov.append(
            f"CLN_DNV: {pts} (non-coding VBC row, confirmed_parental={confirmed}; "
            "SM 4: confirmed at most +1.0, unconfirmed 0.0)"
        )
    elif confirmed:
        pts = _points(_CLN_DNV_CONFIRMED[row]) if row in _CLN_DNV_CONFIRMED else 0.0
        prov.append(f"CLN_DNV: {pts} (row={row.value}, confirmed parentage)")
    elif biallelic:
        pts = 0.0
        prov.append(
            "CLN_DNV: 0.0 (unconfirmed parentage in a biallelic disorder -- SM 4 awards no "
            "evidence; the de novo rate is not consulted)"
        )
    else:
        pts, label = _unconfirmed_dnv_points(row, rate)
        prov.append(f"CLN_DNV: {pts} (row={row.value}, unconfirmed parentage, {label})")
    if region is None:
        prov.append(
            "CLN_DNV: VBC region not captured -> the coding rows apply (SM 4's non-coding row "
            "needs vbc.region = NON_CODING)."
        )
    pts = _transcript_gate("CLN_DNV", pts, vbc, prov)

    return ScoreResult(
        parent_code="CLN",
        sub_code_points={"CLN_DNV": pts},
        parent_total=pts,
        provenance=prov,
        authoritative=False,
    )


def reference_score_cln_ccs(evidence: CaseControlStudyEvidence) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) CLN_CCS case-control points (SM 4). CSpec is
    authoritative. Operates on the standalone ``CaseControlStudyEvidence`` (like POP), not a
    per-proband Case. When CLN_CCS is applied, SM 4 marks all other CLN codes NA except CLN_DNV
    -- that exclusivity is an aggregation-layer rule, deferred here.
    """
    prov: list[str] = [
        'CLN: "CLN" is the HOD grouping label. When CLN_CCS is applied, SM 4 marks all other '
        "CLN codes NA except CLN_DNV -- exclusivity deferred to case aggregation."
    ]
    or_ = evidence.odds_ratio
    if or_ is None:
        prov.append("CLN_CCS: _ND (no odds_ratio)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)

    robust = (
        evidence.case_variant_count is not None
        and evidence.case_variant_count >= 5
        and evidence.case_cohort_size is not None
        and evidence.case_cohort_size >= 100
        and evidence.controls_matched is True
    )
    if not robust:
        prov.append(
            "CLN_CCS: _ND (study not robust -- SM 4 requires >=5 case-variant observations, "
            ">=100 unrelated cases, and matched controls)."
        )
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)
    if not evidence.ascertainment_bias_considered:
        prov.append("CLN_CCS: note -- ascertainment_bias_considered is not TRUE (SM 4 caution).")

    ci_includes_1 = (
        evidence.ci_lower is not None
        and evidence.ci_upper is not None
        and evidence.ci_lower <= 1.0 <= evidence.ci_upper
    )
    if or_ > 5.0 and not ci_includes_1:
        pts = 4.0
        prov.append(f"CLN_CCS: +4.0 (OR {or_} > 5.0, CI excludes 1.0)")
    else:
        pts = 0.0
        if or_ <= 1.0:
            prov.append(
                f"CLN_CCS: 0.0 (OR {or_} <= 1.0 -- benignity indicated, but SM 4 assigns no "
                "CLN_CCS benign point value; see known-gaps)."
            )
        elif ci_includes_1:
            prov.append(f"CLN_CCS: 0.0 (OR {or_}, CI includes 1.0 -- association not significant)")
        else:
            prov.append(f"CLN_CCS: 0.0 (OR {or_} <= 5.0 -- insufficient enrichment)")

    return ScoreResult(
        parent_code="CLN",
        sub_code_points={"CLN_CCS": pts},
        parent_total=pts,
        provenance=prov,
        authoritative=False,
    )


_AFFECTED = frozenset({PhenoSpecificity.SPECIFIC, PhenoSpecificity.CONSISTENT})


def _route_cln_aff(case: Case, moi: MOI | None) -> Callable[..., ScoreResult] | None:
    """The affected-counting scorer (mono Table 1 vs biallelic Table 2) for this proband, or None
    if unroutable (SM 4 L28/L77/L80). Routes on MOI, then sex (X-linked), then zygosity (SD)."""
    if moi in (MOI.AD, MOI.XLD):
        return reference_score_cln_aff_mono
    if moi == MOI.AR:
        return reference_score_cln_aff_biallelic
    if moi == MOI.XLR:
        if case.sex == Sex.M:  # XY / hemizygous -> Table 1
            return reference_score_cln_aff_mono
        if case.sex == Sex.F:  # XX -> Table 2
            return reference_score_cln_aff_biallelic
        return None  # XLR needs a known sex (SM 4 L77)
    if moi == MOI.SD:
        biallelic = case.vbc_zygosity == Zygosity.HOM or (
            case.vbc_zygosity == Zygosity.HET and case.compound_het_variant is not None
        )
        return reference_score_cln_aff_biallelic if biallelic else reference_score_cln_aff_mono
    return None  # moi None -> unroutable


def _is_de_novo(case: Case) -> bool:
    """Infer de-novo occurrence (no ``de_novo`` field on Case -- a flagged model gap): both parents
    present as relatives and both genotyped VBC-negative (SM 4: no evidence from parents who were
    not genotyped). Parentage confirmation is not part of eligibility -- it selects the Table 3
    column (confirmed vs unconfirmed)."""
    parents = [r for r in case.relatives if r.parent_of_proband == TriState.TRUE]
    return len(parents) >= 2 and all(r.vbc_exists == TriState.FALSE for r in parents)


def _merge(merged: dict[str, float], result: ScoreResult, prov: list[str]) -> None:
    """Copy a per-code scorer's (single) sub-code into ``merged`` and append its real provenance."""
    for code, pts in result.sub_code_points.items():
        merged[code] = pts  # distinct CLN_* codes; no collision within one proband
    # Skip the per-code scorer's grouping-label preamble; keep every real line (robust to a
    # future scorer that does not lead with the preamble).
    lines = result.provenance
    if lines and lines[0].startswith("CLN:"):
        lines = lines[1:]
    prov.extend(lines)


def reference_score_cln_proband(
    case: Case, *, moi: MOI | None, vbc: Vbc | None = None, mde: Mde | None = None
) -> ScoreResult:
    """Compute the reference (NON-AUTHORITATIVE) per-proband CLN combine (aggregation Inc 3a).

    Routes the affected-counting table (mono/biallelic by MOI/sex/zygosity), then imposes the SM 4
    affected-vs-unaffected split (the per-code scorers do NOT self-gate on category): affected
    (``pheno_specificity_for_mde in {SPECIFIC, CONSISTENT}``) -> CLN_AFF (routed) + CLN_ALT (unless
    AR, SM 4 L186) + CLN_DNV (only if de-novo inferred and CLN_AFF scored); else -> CLN_UAF. Merges
    the scored CLN_* sub-codes into one per-proband ScoreResult. Cross-proband summation (3b) and
    CLN_CCS exclusivity + POP_FRQ gating (3c) follow. ``vbc`` / ``mde`` carry the variant- and
    disease-level inputs (VBC region, MDE de novo rate) the CLN_DNV table reads. CSpec is
    authoritative.
    """
    prov: list[str] = [
        "CLN: per-proband combine (reference); cross-proband sum + CLN_CCS exclusivity + "
        "POP_FRQ gating deferred to Inc 3b/3c."
    ]
    merged: dict[str, float] = {}

    if case.pheno_specificity_for_mde in _AFFECTED:
        aff_scorer = _route_cln_aff(case, moi)
        if aff_scorer is None:
            prov.append("CLN_AFF: _ND (unroutable -- moi None, or XLR without a known sex)")
        else:
            is_biallelic = aff_scorer is reference_score_cln_aff_biallelic
            _merge(merged, aff_scorer(case, moi=moi, vbc=vbc), prov)
            if moi != MOI.AR:  # SM 4 L186: no CLN_ALT for AR
                _merge(merged, reference_score_cln_alt(case, moi=moi), prov)
            # DNV rides on a proband with positive CLN_AFF points (SM 4). AFF==0.0 on the affected
            # path means the phenotype is explained by a P/LP alternate cause (plp_alt tier), or the
            # transcript gate took the row out -> not counted, so DNV does not apply.
            aff_pts = merged.get("CLN_AFF")
            if aff_pts is not None and aff_pts > 0.0:
                if _is_de_novo(case):
                    _merge(
                        merged,
                        reference_score_cln_dnv(
                            case, moi=moi, is_biallelic=is_biallelic, vbc=vbc, mde=mde
                        ),
                        prov,
                    )
                else:
                    prov.append("CLN_DNV: not scored (proband not inferred de-novo)")
            elif aff_pts == 0.0:
                prov.append(
                    "CLN_DNV: not scored (CLN_AFF 0.0 -- phenotype explained by alternate cause "
                    "or the transcript gate; proband not counted under CLN_AFF)."
                )
    else:
        prov.append("CLN: unaffected/inconsistent path (pheno not SPECIFIC/CONSISTENT) -> CLN_UAF")
        _merge(merged, reference_score_cln_uaf(case, moi=moi), prov)

    if not merged:
        prov.append("CLN: _ND (no CLN sub-code scored for this proband)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)
    return ScoreResult(
        parent_code="CLN",
        sub_code_points=merged,
        parent_total=sum(merged.values()),
        provenance=prov,
        authoritative=False,
    )
