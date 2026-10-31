"""Reference (non-authoritative) family-subtotal aggregators (aggregation Inc 2).

Collapse a family's per-code ``ScoreResult``(s) into one subtotal ``ScoreResult``, applying the
family cap. POP (SM 3): POP_FRQ + POP_HMZ, no cap (independent case-level codes). LOC (SM 5 L38):
LOC_PHE + LOC_SEG summed then capped at +4.0 (upper cap only). A non-segregation zeroes LOC_PHE
and sets LOC_SEG to -4.0, so that benign flip flows through this sum as a summand (subtotal -4.0).
CSpec is authoritative. Aggregators consume and produce ``ScoreResult``s, keeping the pipeline
uniform: per-code scorers -> family subtotals (here) -> cross-code combine -> classification.
"""

from __future__ import annotations

from collections.abc import Iterable

from svcv4_model.scoring.result import MissenseScoreResult, ScoreResult


def _aggregate_family(
    results: Iterable[ScoreResult], *, family: str, cap: float | None
) -> ScoreResult:
    """Merge one family's per-code results into a subtotal ``ScoreResult`` (upper cap optional).

    Relies on the ``ScoreResult`` contract (a No-Data sub-code is omitted, never recorded 0.0), so
    an empty merged dict is ``_ND`` while a recorded 0.0 is scored. A duplicate sub-code across
    inputs raises (POP/LOC codes are singletons per (VBC, MDE); a repeat is a caller bug -- CLN
    cross-proband summing is a different axis, in Inc 3). The uncapped sum is preserved in
    ``held_combined`` when the cap binds.
    """
    merged: dict[str, float] = {}
    for r in results:
        sub_sum = sum(r.sub_code_points.values())
        if r.parent_total is not None and abs(r.parent_total - sub_sum) > 1e-9:
            raise ValueError(
                f"{family}: input parent_total {r.parent_total} != sum(sub_code_points) "
                f"{sub_sum} -- this family aggregator assumes they match."
            )
        for code, pts in r.sub_code_points.items():
            if code in merged:
                raise ValueError(f"{family}: duplicate sub-code {code!r} across inputs.")
            merged[code] = pts
    prov = [f'{family}: "{family}" is the HOD grouping label; family subtotal (reference).']
    if not merged:
        prov.append(f"{family}: _ND (no scored sub-codes)")
        return ScoreResult(parent_code=family, provenance=prov, authoritative=False)
    raw = sum(merged.values())
    total = raw if cap is None else min(raw, cap)
    detail = ", ".join(f"{c}={p}" for c, p in merged.items())
    held: dict[str, float] = {}
    if cap is not None and raw > cap:
        held = {"raw_sum": raw}  # uncapped sum; distinct from the sub-code namespace
        prov.append(f"{family}: subtotal capped {raw} -> {total} (+{cap} cap): {detail}")
    else:
        prov.append(f"{family}: subtotal {total} ({detail}; cap {cap})")
    return ScoreResult(
        parent_code=family,
        sub_code_points=dict(merged),
        held_combined=held,
        parent_total=total,
        provenance=prov,
        authoritative=False,
    )


def reference_aggregate_pop(results: Iterable[ScoreResult]) -> ScoreResult:
    """POP family subtotal: POP_FRQ + POP_HMZ, no cap (SM 3). Pass-through today (its scorer
    already subtotals) -- kept for a uniform family-subtotal layer that Inc 4 consumes."""
    return _aggregate_family(results, family="POP", cap=None)


def reference_aggregate_loc(results: Iterable[ScoreResult]) -> ScoreResult:
    """LOC family subtotal: LOC_PHE + LOC_SEG summed, capped at +4.0 upper only (SM 5 L38). A
    non-segregation (LOC_SEG -4.0 with LOC_PHE zeroed) flows through as a -4.0 subtotal."""
    return _aggregate_family(results, family="LOC", cap=4.0)


def reference_aggregate_cln_cases(results: Iterable[ScoreResult]) -> ScoreResult:
    """Sum each CLN sub-code across the per-proband ``ScoreResult``s (from
    ``reference_score_cln_proband``) into one CLN subtotal for a (VBC, MDE) (aggregation Inc 3b).

    SM 4: point values for all *unrelated* probands are assessed individually then summed (L29;
    CLN_AFF L80, CLN_DNV L147); there is **no cross-proband cap** (the SM 1 band is the only
    ceiling, downstream). Unlike the family-subtotal aggregators, a repeated sub-code is **summed**
    (cross-proband is the summing axis) -- so SD mono+biallelic summing falls out (both routed
    probands emit CLN_AFF). The caller must pass one *unrelated* index proband per family (SM 4
    L27 -- related individuals are LOC segregation, not CLN counts); that precondition is enforced
    at the case-orchestration layer, not here. CSpec is authoritative.
    """
    merged: dict[str, float] = {}
    n = 0
    for r in results:
        n += 1
        for code, pts in r.sub_code_points.items():
            merged[code] = merged.get(code, 0.0) + pts
    prov = [
        f"CLN: cross-proband subtotal over {n} proband(s) (reference); assumes unrelated index "
        "probands -- one per family (SM 4 L27); related individuals are LOC segregation, not CLN."
    ]
    if not merged:
        prov.append("CLN: _ND (no CLN sub-code scored across probands)")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)
    total = sum(merged.values())
    detail = ", ".join(f"{c}={p}" for c, p in merged.items())
    prov.append(f"CLN: summed {detail} -> {total} (no cross-proband cap, SM 4).")
    return ScoreResult(
        parent_code="CLN",
        sub_code_points=merged,
        parent_total=total,
        provenance=prov,
        authoritative=False,
    )


def reference_finalize_cln(
    cln_subtotal: ScoreResult,
    ccs: ScoreResult | None = None,
    *,
    pop_frq_points: float | None,
) -> ScoreResult:
    """Apply the two CLN cross-code override rules to the cross-proband CLN subtotal (Inc 3c),
    completing the CLN family. CSpec is authoritative.

    - **CLN_CCS exclusivity** (SM 4, October 2026 draft): when ``CLN_CCS`` scores above 0
      ("assigned positive points, regardless of the point value"), NA ``CLN_AFF`` /
      ``CLN_ALT`` / ``CLN_UAF``; keep ``CLN_CCS`` + ``CLN_DNV``. A ``CLN_CCS`` of 0.0, or a
      non-robust study (``_ND``, no ``CLN_CCS``), leaves the other codes in place.
    - **POP_FRQ gate** (SM 4 L27/L10): award the pathogenic *counting* codes only when the VBC is
      rare (``pop_frq_points in {0.0, -1.0}``); otherwise NA ``CLN_AFF`` and ``CLN_DNV`` (DNV is
      the faithful default -- the exact branch is in the image-only SM 4 Figure 1). Benign codes
      are not POP-gated.

    ``ccs`` is the standalone ``reference_score_cln_ccs`` result (or None). Both rules are
    removals, so their NA-sets are unioned and applied once (order-independent).
    """
    sub: dict[str, float] = dict(cln_subtotal.sub_code_points)
    if ccs is not None:
        sub.update(ccs.sub_code_points)  # add CLN_CCS if the study scored (else nothing)
    prov = ["CLN: finalize (reference) -- CLN_CCS exclusivity + POP_FRQ gate (SM 4)."]

    na: set[str] = set()
    if sub.get("CLN_CCS", 0.0) > 0.0:
        na |= {"CLN_AFF", "CLN_ALT", "CLN_UAF"}  # SM 4: keep CLN_CCS + CLN_DNV
        prov.append("CLN: CLN_CCS applied -> NA CLN_AFF/CLN_ALT/CLN_UAF (keep CLN_CCS + CLN_DNV).")
    if pop_frq_points not in (0.0, -1.0):
        na |= {"CLN_AFF", "CLN_DNV"}  # SM 4 L27 (DNV = flagged faithful default)
        prov.append(
            f"CLN: POP_FRQ gate -- pop_frq_points={pop_frq_points} not in {{0.0, -1.0}} -> "
            "NA CLN_AFF + CLN_DNV (SM 4 L27; DNV-gating is the faithful default, Fig 1 image-gap)."
        )

    kept = {c: p for c, p in sub.items() if c not in na}
    if not kept:
        prov.append("CLN: _ND (all CLN codes NA / none scored after finalize).")
        return ScoreResult(parent_code="CLN", provenance=prov, authoritative=False)
    total = sum(kept.values())
    prov.append(f"CLN: final {', '.join(f'{c}={p}' for c, p in kept.items())} -> {total}.")
    return ScoreResult(
        parent_code="CLN",
        sub_code_points=kept,
        parent_total=total,
        provenance=prov,
        authoritative=False,
    )


def _family_total(r: ScoreResult | MissenseScoreResult) -> tuple[str | None, float | None]:
    """The (parent_code, total) a family contributes: a missense result uses its take-higher
    ``applied_parent_code`` / ``applied_total``; any other ScoreResult its ``parent_total``."""
    if isinstance(r, MissenseScoreResult):
        return r.applied_parent_code, r.applied_total
    return r.parent_code, r.parent_total


def reference_combine_case(
    subtotals: Iterable[ScoreResult | MissenseScoreResult],
) -> ScoreResult:
    """Sum the family subtotals (one PFD parent code + POP + CLN + LOC) into one (VBC, MDE) total
    that ``reference_classify`` then bands (aggregation Inc 4). CSpec is authoritative.

    An ``_ND`` family (``parent_total`` None, or a missense ``applied_total`` None) contributes 0.
    The sum is **UNCLAMPED** -- faithful to SM 1's open-ended Pathogenic (>=+10) / Benign (<=-4);
    the GA4GH JSON ``scale`` cap of [-8, +10] is a display concern (flagged, see known-gaps). The
    per-family breakdown is keyed on each input's ``parent_code`` (real PFD code vs the POP/CLN/LOC
    display labels are distinct); a duplicate family key raises (caller bug).

    If NO family scored (empty input or all ``_ND``), the result is ``_ND`` (``parent_total`` is
    None) -- a variant with zero evidence is not classifiable and is distinct from a scored 0.0.
    Callers MUST guard for None before ``reference_classify`` (which requires a scored total):
    ``t = reference_combine_case(...).parent_total`` then ``reference_classify(t)`` only if
    ``t is not None``.
    """
    breakdown: dict[str, float] = {}
    prov = [
        "CASE: cross-code combine (reference) -- PFD parent + POP + CLN + LOC summed; UNCLAMPED "
        "(SM 1 Pathogenic is open-ended >=+10; the GA4GH scale 10/-8 is a display concern -- "
        "see known-gaps)."
    ]
    for r in subtotals:
        code, total = _family_total(r)
        if total is None:
            continue  # _ND family -> contributes 0
        key = code if code is not None else "?"
        if key in breakdown:
            raise ValueError(f"CASE: duplicate family code {key!r} across subtotals.")
        breakdown[key] = total
    if not breakdown:
        prov.append("CASE: _ND (no family scored).")
        return ScoreResult(provenance=prov, authoritative=False)
    grand = sum(breakdown.values())
    detail = ", ".join(f"{c}={p}" for c, p in breakdown.items())
    prov.append(f"CASE: final total {grand} ({detail}).")
    return ScoreResult(
        sub_code_points=breakdown,
        parent_total=grand,
        provenance=prov,
        authoritative=False,
    )
