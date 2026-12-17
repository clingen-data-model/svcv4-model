"""Validate the practice-variant bundles (spec §2.3, §9).

Checks, per ``examples/practice-variant-set/<slug>/bundle.json``:

1. Envelope: a supported ``bundleFormat``; the four sections; every key equals
   its record's ``id`` (where the record has one) and has no ``/`` or ``~``.
2. Every ``#/...`` JSON Pointer resolves.
3. Records validate against upstream GKS schemas, chosen by ``type``. The
   classification ``Statement`` is checked with ``transcriptQualifier`` set
   aside (proposed for the next VariantPathogenicityProposition). Types with no
   upstream schema (``CaseObservation``, proposed) are reported, not failed.
4. Scores: the Statement is the sum of its lines and its class matches the
   band; ``sum_with_cap`` lines equal the sum of their scored children or a cap
   of it (same sign, smaller magnitude); ``product`` lines equal the product.
   A scored ``select_one`` line (``PFD``) carries an ``evidenceOutcome`` coded in
   ``SVCv4`` whose code is the ``specifiedBy.name`` of exactly one of its child
   lines, the family it selected, and its score equals that child's. Every other
   scored line carries no ``evidenceOutcome``. A scored line's ``name`` is
   ``CODE(score)``, the score as its JSON text (``CLN_AFF_MONO_CONS_EXCL(0.5)``).
   A line with no score carries an ``evidenceOutcome`` coded ``ND``, ``NA`` or ``NE`` in
   ``SVCv4``, and no ``name``. No line carries a ``svcv4Contributing`` extension
   (dropped 2026-12-09; the selection is the ``select_one`` line's outcome).
5. Routing: each ``variantConsequence`` on a ``PFD`` line carries the core fields and,
   for each of its ``entryWorkflows`` (an entry type of PFD's route map), the gate
   fields that entry type branches on (``PFD_ENTRY_GATES`` in the registry); the
   ``PFD`` line's family lines are among the families its entry types route to, given
   its gate values (``routed_families``: some families are reached only when a gate
   says so, ``PFD_ROUTE_CONDITIONS``). A gate with a set of values
   (``PFD_GATE_VALUES``, e.g. ``spliceImpactPredicted``) holds one of them.
6. Record shapes: no retired field names (``RETIRED_FIELDS``); a case record's
   ``excludedPhenotypes`` holds features (HPO), and diseases ruled out go in
   ``excludedDiagnoses``; a ``variantCooccurrenceRecord`` holds the one gnomAD row a
   line used, with ``combinationMatch`` saying whether it is the exact pairing or the
   next most permissive one (SM 4).
7. Codes: every ``specifiedBy`` on a line is a registered code (``RULESETS``), and
   its ``name`` is that code.
8. Line items hold the facts a rule tests, not the rule: no row points, chosen rows or
   paths (``RULE_FIELDS``), and no retired names (``RETIRED_ITEM_FIELDS``).
   ``criticalDomainImpact`` holds one of ``CRITICAL_DOMAIN_IMPACT``.

Upstream schemas are read from ``$GKS_SCHEMA_DIR`` (default: the vendored copy in
``schemas/vendor/gks``, va-spec tag 1.1.0).

A schema failure on a bracketed placeholder value (``"[AN at the site]"``) is a
value still to be looked up; it is reported as PENDING, not as an error. A gate field
the bundle's own data cannot supply is left out of the bundle (no placeholder) and
listed in ``<root>/pending-gates.json`` as ``{slug: {entry type: {field: why}}}``; it
is reported as PENDING too. A listed gate that the item carries, or that its entry
type does not ask for, is an error, so the list cannot go stale.

Usage: uv run python scripts/validate_bundles.py [--root DIR] [slug ...]
``--root`` is the folder holding ``<slug>/bundle.json`` (default
``examples/practice-variant-set``). With no bundles it prints ``0 bundles`` and
exits 0. Exits non-zero on any error.
"""

from __future__ import annotations

import argparse
import copy
import json
import math
import os
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

from svcv4_model.assessment import (
    PFD_GATE_VALUES,
    PFD_ROUTE_MAP,
    RULESETS,
    UNSCORED_OUTCOMES,
    VARIANT_CONSEQUENCE_CORE_FIELDS,
    required_gates,
    routed_families,
)
from svcv4_model.scoring.classification import reference_classify

ROOT = Path(__file__).resolve().parents[1]
PVS = ROOT / "examples" / "practice-variant-set"
SUPPORTED_BUNDLE_FORMATS = {"0.1.0"}
SECTIONS = ("variants", "concepts", "evidence", "classification")
SCHEMA_DIR = Path(os.environ.get("GKS_SCHEMA_DIR", ROOT / "schemas" / "vendor" / "gks"))
NO_UPSTREAM = {"CaseObservation"}  # proposed VA-Spec classes, validated later
TOLERANCE = 1e-9
PLACEHOLDER = re.compile(r"\[[^\]]+\]")  # a value still to be looked up
PENDING_GATES = "pending-gates.json"  # gates the bundles cannot supply yet, per slug


def class_code(score: float) -> str:
    """Reference band -> the bundle's classification code (``vus_low`` etc.)."""
    band = reference_classify(score)
    if band.vus_subclass is not None:
        return f"vus_{band.vus_subclass.name.lower()}"
    return band.category.name.lower()


def load_registry() -> tuple[Registry, dict[str, str]]:
    """All upstream schemas, keyed by ``$id``; plus a type name -> ``$id`` map."""
    resources, by_name = [], {}
    for path in sorted(SCHEMA_DIR.glob("*/json/*")):
        if path.is_dir():
            continue
        schema = json.loads(path.read_text())
        resources.append((schema["$id"], Resource.from_contents(schema)))
        by_name.setdefault(path.name, schema["$id"])
    if not resources:
        raise SystemExit(f"no schemas under {SCHEMA_DIR}; set GKS_SCHEMA_DIR")
    return Registry().with_resources(resources), by_name


def resolve(doc: dict, pointer: str) -> object:
    obj: object = doc
    for part in pointer[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj


def walk(obj: object, path: str = "#"):
    yield path, obj
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, f"{path}/{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}/{i}")


def score_of(line: dict) -> float | None:
    return line.get("scoreOfEvidenceProvided", line.get("score"))


def outcome(line: dict) -> str | None:
    oc = line.get("evidenceOutcome")
    return oc.get("primaryCoding", {}).get("code") if oc else None


def line_name(code: str, result: float | str) -> str:
    """A line's name: the code, then the score as JSON writes it, or the outcome code."""
    return f"{code}({result if isinstance(result, str) else json.dumps(result)})"


def child_lines(line: dict) -> list[dict]:
    items = line.get("hasEvidenceLines", line.get("hasEvidenceItems", []))
    return [i for i in items if isinstance(i, dict) and i.get("type") == "EvidenceLine"]


def check_selection(line: dict, kids: list[dict], path: str, errors: list[str]) -> None:
    """A scored ``select_one`` line names one child line as its outcome and has its score."""
    code, s = line["specifiedBy"]["name"], score_of(line)
    coding = line.get("evidenceOutcome", {}).get("primaryCoding", {})
    picked = coding.get("code")
    if coding.get("system") != "SVCv4" or not picked:
        errors.append(f"{path} ({code}): select_one line has no evidenceOutcome coded in SVCv4")
        return
    if line["evidenceOutcome"].get("name") != picked:
        errors.append(f"{path} ({code}): evidenceOutcome name is not its code {picked!r}")
    named = [k for k in kids if k["specifiedBy"]["name"] == picked]
    if len(named) != 1:
        errors.append(
            f"{path} ({code}): evidenceOutcome {picked!r} names {len(named)} child lines, not one"
        )
        return
    got = score_of(named[0])
    if got is None or not math.isclose(s, got, abs_tol=TOLERANCE):
        errors.append(f"{path} ({code}): score {s} is not the selected {picked} score {got}")


def check_scores(line: dict, path: str, errors: list[str], notes: list[str]) -> None:
    code = line["specifiedBy"]["name"]
    method = line["specifiedBy"].get("methodType")
    s, oc = score_of(line), outcome(line)
    selects = method == "select_one" and s is not None
    if any(e.get("name") == "svcv4Contributing" for e in line.get("extensions", [])):
        errors.append(
            f"{path} ({code}): carries a svcv4Contributing extension (dropped; the "
            "select_one line's evidenceOutcome names the selected family)"
        )
    if line.get("type") == "EvidenceLine" and s is not None:
        if "evidenceOutcome" in line and not selects:
            errors.append(f"{path} ({code}): a scored line carries an evidenceOutcome")
        if (name := line.get("name")) != (want := line_name(code, s)):
            errors.append(f"{path} ({code}): name {name!r}, expected {want!r}")
    if s is None:
        coding = line.get("evidenceOutcome", {}).get("primaryCoding", {})
        if coding.get("system") != "SVCv4" or oc not in UNSCORED_OUTCOMES:
            errors.append(f"{path} ({code}): no score and no evidenceOutcome coded ND, NA or NE")
        elif (name := line.get("name")) != (want := line_name(code, oc)):
            errors.append(f"{path} ({code}): name {name!r}, expected {want!r}")
    kids = child_lines(line)
    scored = [k for k in kids if score_of(k) is not None]
    if selects:
        check_selection(line, kids, path, errors)
    elif s is not None and scored:
        vals = [score_of(k) for k in scored]
        if method in ("sum_then_classify",):
            exp = sum(vals)
            if not math.isclose(s, exp, abs_tol=TOLERANCE):
                errors.append(f"{path} ({code}): score {s} != sum {exp}")
        elif method == "sum_with_cap":
            exp = sum(vals)
            if not math.isclose(s, exp, abs_tol=TOLERANCE):
                if exp == 0 or s * exp < 0 or abs(s) > abs(exp) + TOLERANCE:
                    errors.append(f"{path} ({code}): score {s} is not the sum {exp} or a cap of it")
                else:
                    notes.append(f"{code}: {exp:+g} capped to {s:+g}")
        elif method == "product":
            exp = math.prod(vals)
            if not math.isclose(s, exp, abs_tol=TOLERANCE):
                errors.append(f"{path} ({code}): score {s} != product {exp}")
    for k in kids:
        key = "hasEvidenceLines" if "hasEvidenceLines" in line else "hasEvidenceItems"
        idx = line[key].index(k)
        check_scores(k, f"{path}/{key}/{idx}", errors, notes)


def load_pending_gates(root: Path) -> dict[str, dict[str, dict[str, str]]]:
    path = root / PENDING_GATES
    return json.loads(path.read_text()) if path.exists() else {}


def check_routing(
    st: dict,
    where: str,
    waived: dict[str, dict[str, str]],
    errors: list[str],
    pending: list[str],
) -> None:
    """Check each PFD line's variantConsequence: core fields, entry types, gates, families."""
    used: set[tuple[str, str]] = set()
    for path, line in walk(st, where):
        if not isinstance(line, dict) or line.get("type") != "EvidenceLine":
            continue
        if line.get("specifiedBy", {}).get("name") != "PFD":
            continue
        items = line.get("hasEvidenceItems", [])
        consequences = [
            (i, x)
            for i, x in enumerate(items)
            if x.get("type") == "DataItem" and x.get("name") == "variantConsequence"
        ]
        routed: set[str] = set()
        for i, item in consequences:
            at = f"{path}/hasEvidenceItems/{i}"
            value = item.get("value", {})
            missing = [f for f in VARIANT_CONSEQUENCE_CORE_FIELDS if f not in value]
            if missing:
                errors.append(f"{at}: variantConsequence lacks core field(s) {missing}")
            for field, allowed in PFD_GATE_VALUES.items():
                if field in value and value[field] not in allowed:
                    errors.append(
                        f"{at}: {field} is {value[field]!r}; expected one of {list(allowed)}"
                    )
            for entry in value.get("entryWorkflows", []):
                if entry not in PFD_ROUTE_MAP:
                    errors.append(
                        f"{at}: entry type {entry!r} is not in PFD's route map "
                        f"{sorted(PFD_ROUTE_MAP)}"
                    )
                    continue
                routed |= set(routed_families(entry, value))
                asked = required_gates(entry, value)
                for field in asked:
                    if field in value:
                        continue
                    why = waived.get(entry, {}).get(field)
                    if why:
                        used.add((entry, field))
                        pending.append(f"{at}: gate {field} ({entry}) pending: {why}")
                    else:
                        errors.append(f"{at}: {entry} variantConsequence lacks gate {field}")
                for field in waived.get(entry, {}):
                    if field in value or field not in asked:
                        used.add((entry, field))
                        errors.append(
                            f"{at}: {PENDING_GATES} lists {entry} gate {field}, which the "
                            "item " + ("carries" if field in value else "is not asked for")
                        )
        if consequences:
            entries = [
                e for _, c in consequences for e in c.get("value", {}).get("entryWorkflows", [])
            ]
            for k in child_lines(line):
                code = k["specifiedBy"]["name"]
                if code not in routed:
                    errors.append(f"{path}: family line {code} is not routed by {entries}")
    for entry, fields in waived.items():
        for field in fields:
            if (entry, field) not in used:
                errors.append(f"{PENDING_GATES} lists {entry} gate {field}, matching no item")


# Field names replaced by the record-shape decisions of 2026-12-12: {type or DataItem
# name: {dotted path: what to use instead}}
RETIRED_FIELDS = {
    "CaseObservation": {
        "clinicalSuspicion": "suspectedDiagnosis",
        "testing.excludedDiagnoses": "excludedDiagnoses",
    },
    "variantCooccurrenceRecord": {
        "value.combinations": "one record per gnomAD row, with the row's fields on value",
    },
}
COMBINATION_MATCH = {"exact", "next most permissive"}


def _has_path(rec: dict, dotted: str) -> bool:
    cur: object = rec
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return False
        cur = cur[part]
    return True


def check_record_shapes(bundle: dict, errors: list[str]) -> None:
    for key, rec in bundle["evidence"].items():
        at = f"#/evidence/{key}"
        kind = rec.get("name") if rec.get("type") == "DataItem" else rec.get("type")
        for dotted, use in RETIRED_FIELDS.get(kind, {}).items():
            if _has_path(rec, dotted):
                errors.append(f"{at}: {dotted} is retired; use {use}")
        if rec.get("type") == "CaseObservation":
            for person in [rec, *rec.get("members", [])]:
                for c in person.get("excludedPhenotypes", []):
                    c = resolve(bundle, c) if isinstance(c, str) else c
                    system = (c.get("primaryCoding") or {}).get("system")
                    if system and system != "HPO":
                        errors.append(
                            f"{at}: excludedPhenotypes holds a {system} term; "
                            "a disease ruled out goes in excludedDiagnoses"
                        )
        if kind == "variantCooccurrenceRecord":
            match = (rec.get("value") or {}).get("combinationMatch")
            if match not in COMBINATION_MATCH:
                errors.append(
                    f"{at}: combinationMatch {match!r} not in {sorted(COMBINATION_MATCH)}"
                )


def check_codes(line: dict, path: str, errors: list[str]) -> None:
    sb = line.get("specifiedBy") or {}
    rid = sb.get("id")
    if rid not in RULESETS:
        errors.append(f"{path}: specifiedBy {rid!r} is not a registered code")
    elif sb.get("name") != RULESETS[rid].code:
        errors.append(f"{path}: specifiedBy name {sb.get('name')!r} != code {RULESETS[rid].code!r}")
    for i, item in enumerate(line.get("hasEvidenceItems", [])):
        if isinstance(item, dict) and item.get("type") == "EvidenceLine":
            check_codes(item, f"{path}/hasEvidenceItems/{i}", errors)


# A rule's rows, their points and the one it picks belong to the rule (the code list), not
# to the curator's data.
RULE_FIELDS = {"candidatePaths", "candidateRows", "initialPoints", "initialPointsRow", "selected"}
RETIRED_ITEM_FIELDS = {
    "proteinConsequencePrediction": {
        "criticalDomainAffected": "criticalDomainImpact",
        "criticalDomainExtent": "criticalDomainImpact",
        "regionWithSomeEvidenceAffected": "criticalDomainImpact",
    },
}
CRITICAL_DOMAIN_IMPACT = {"entire", "portion", "some evidence", "unknown"}


def _keys(obj: object) -> set[str]:
    if isinstance(obj, dict):
        return set(obj).union(*(_keys(v) for v in obj.values()))
    if isinstance(obj, list):
        return set().union(*(_keys(v) for v in obj))
    return set()


def check_line_items(line: dict, path: str, errors: list[str]) -> None:
    code = (line.get("specifiedBy") or {}).get("name")
    key = "hasEvidenceLines" if "hasEvidenceLines" in line else "hasEvidenceItems"
    for i, item in enumerate(line.get(key, [])):
        if not isinstance(item, dict):
            continue
        at = f"{path}/{key}/{i}"
        if item.get("type") == "EvidenceLine":
            check_line_items(item, at, errors)
            continue
        if item.get("type") != "DataItem":
            continue
        value = item.get("value")
        if not isinstance(value, dict):
            continue
        name = item.get("name")
        for field in sorted(_keys(value) & RULE_FIELDS):
            errors.append(f"{at} ({code}): {name}.{field} restates the rule; give the facts")
        for field, use in RETIRED_ITEM_FIELDS.get(name, {}).items():
            if field in value:
                errors.append(f"{at} ({code}): {name}.{field} is retired; use {use}")
        impact = value.get("criticalDomainImpact")
        if impact is not None and impact not in CRITICAL_DOMAIN_IMPACT:
            errors.append(
                f"{at} ({code}): criticalDomainImpact {impact!r} not in "
                f"{sorted(CRITICAL_DOMAIN_IMPACT)}"
            )


def validate(
    slug: str, registry: Registry, by_name: dict[str, str], root: Path = PVS
) -> tuple[list[str], list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []
    pending: list[str] = []
    bundle = json.loads((root / slug / "bundle.json").read_text())

    fmt = bundle.get("bundleFormat")
    if fmt not in SUPPORTED_BUNDLE_FORMATS:
        errors.append(f"bundleFormat {fmt!r} not in {sorted(SUPPORTED_BUNDLE_FORMATS)}")
    for sec in SECTIONS:
        if not isinstance(bundle.get(sec), dict):
            errors.append(f"missing section {sec}")
            continue
        for key, rec in bundle[sec].items():
            if "/" in key or "~" in key:
                errors.append(f"{sec}: key {key!r} contains / or ~")
            if isinstance(rec, dict) and "id" in rec and rec["id"] != key:
                errors.append(f"{sec}: key {key!r} != id {rec['id']!r}")

    for path, value in walk(bundle):
        if isinstance(value, str) and value.startswith("#/"):
            try:
                resolve(bundle, value)
            except (KeyError, IndexError, ValueError):
                errors.append(f"{path}: pointer {value} does not resolve")

    def schema_check(obj: dict, where: str, type_name: str | None = None) -> None:
        t = type_name or obj.get("type")
        if t in NO_UPSTREAM:
            notes.append(f"{where}: {t} has no upstream schema yet (proposed)")
            return
        sid = by_name.get(t)
        if not sid:
            notes.append(f"{where}: no upstream schema named {t!r}")
            return
        schema = registry.contents(sid)
        v = Draft202012Validator(schema, registry=registry)
        for err in sorted(v.iter_errors(obj), key=lambda e: list(e.absolute_path)):
            loc = "/".join(str(p) for p in err.absolute_path)
            if isinstance(err.instance, str) and PLACEHOLDER.fullmatch(err.instance):
                pending.append(f"{where}/{loc}: placeholder {err.instance}")
            else:
                errors.append(f"{where}/{loc}: {err.message[:160]}")

    for sec in ("variants", "concepts", "evidence"):
        for key, rec in bundle[sec].items():
            schema_check(rec, f"#/{sec}/{key}")
    check_record_shapes(bundle, errors)
    for sid, st in bundle["classification"].items():
        st2 = copy.deepcopy(st)
        st2["proposition"].pop("transcriptQualifier", None)
        schema_check(st2, f"#/classification/{sid}", "Statement")
        check_scores(st, f"#/classification/{sid}", errors, notes)
        check_codes(st, f"#/classification/{sid}", errors)
        check_line_items(st, f"#/classification/{sid}", errors)
        check_routing(
            st,
            f"#/classification/{sid}",
            load_pending_gates(root).get(slug, {}),
            errors,
            pending,
        )
        want = class_code(st["score"])
        got = st["classification"]["primaryCoding"]["code"]
        if got != want:
            errors.append(
                f"#/classification/{sid}: class {got!r} but score {st['score']} is {want!r}"
            )
    return errors, notes, pending


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", type=Path, default=PVS)
    ap.add_argument("slugs", nargs="*")
    args = ap.parse_args(argv)
    slugs = args.slugs or sorted(p.parent.name for p in args.root.glob("*/bundle.json"))
    if not slugs:
        print("0 bundles")
        return 0
    registry, by_name = load_registry()
    failed = n_pending = 0
    for slug in slugs:
        errors, notes, pending = validate(slug, registry, by_name, args.root)
        status = "ok" if not errors else f"{len(errors)} error(s)"
        caps = sum(1 for n in notes if "capped" in n)
        extra = f"; {caps} capped" if caps else ""
        extra += f"; {len(pending)} pending" if pending else ""
        print(f"{slug}: {status}{extra}")
        for e in errors:
            print(f"    ERROR {e}")
        for p in pending:
            print(f"    PENDING {p}")
        failed += bool(errors)
        n_pending += len(pending)
    passed = len(slugs) - failed
    print(f"\n{passed}/{len(slugs)} bundles pass; {n_pending} value(s) pending lookup")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
