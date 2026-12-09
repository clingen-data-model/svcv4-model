"""The Compact tab of a Compact | JSON window: one JSON object in two tiers (spec §6.3).

Tier 1 holds what a reader came for: names, scores, directions, values and concept names, one
field per row, with keys in plain words (the JSON key is the tooltip). Evidence lines, the
Statement and concepts get a head row; every other object uses the same generic rows.

Tier 2 is a native ``<details>`` fold on each node. It holds the rest: ids, full method ids,
``methodType``, concept codes and systems, provenance (``sourceRecords``, ``reportedIn``, …), VRS
detail, the types of nested objects, and the full text of anything cut in tier 1.

Nothing is dropped. Each `Seg` records the JSON Pointers of the leaves it shows, so a test can
check that every scalar leaf of the object appears in one tier or the other.
"""

from __future__ import annotations

import html
import json
import re
from dataclasses import dataclass, field
from decimal import Decimal

from svcv4_model.explorer.links import ID_RE, MASTER_NAMESPACE, Linker

#: A record pointer: ``#/variants|concepts|evidence/<key>``, perhaps with a path inside it.
PTR_RE = re.compile(r"^#/(variants|concepts|evidence)/([^/]+)(/.*)?$", re.S)
#: What `stub_children` puts in place of a child line.
STUB_RE = re.compile(r"^… (?P<code>\S+) line, below …$")
#: Text longer than this is cut in tier 1 (near `CUT` characters) and shown in full in the fold.
LONG = 200
CUT = 160
#: A URL is shown without its scheme and cut to this many characters; the link keeps it whole.
URL_SHOWN = 48
#: The most characters an object may take when it is written on one row.
ONE_ROW = 100

#: Keys whose values go in the fold: ids and digests, VRS and mapping detail, data-set versions.
TECH = frozenset(
    {
        "id",
        "digest",
        "methodType",
        "iris",
        "mappings",
        "expressions",
        "state",
        "constraints",
        "sequenceReference",
        "refgetAccession",
        "ancillaryResults",
        "sourceDataSet",
        "version",
        "familyId",
        "bundleFormat",
    }
)
#: Provenance keys, with the noun for their count in tier 1; the labels go in the fold.
PROVENANCE = {
    "sourceRecords": "record",
    "hasEvidence": "record",
    "reportedIn": "document",
    "supportingPublications": "document",
    "contributions": "contribution",
}
#: Flag values shown as words.
FLAGS = {"TRUE": "yes", "FALSE": "no", "UNKNOWN": "unknown"}

_ALIAS = {
    "directionOfEvidenceProvided": "direction",
    "scoreOfEvidenceProvided": "score",
    "strengthOfEvidenceProvided": "strength",
    "hasEvidenceItems": "items",
    "hasEvidenceLines": "lines",
    "hasEvidence": "evidence",
    "geneContextQualifier": "gene",
    "transcriptQualifier": "transcript",
    "modeOfInheritanceQualifier": "inheritance",
    "alleleOriginQualifier": "allele origin",
    "penetranceQualifier": "penetrance",
    "specifiedBy": "method",
    "evidenceOutcome": "outcome",
}
_ACRONYMS = {
    "af": "AF",
    "cds": "CDS",
    "clinvar": "ClinVar",
    "daft": "DAFT",
    "dna": "DNA",
    "doi": "DOI",
    "faf": "FAF",
    "gnomad": "gnomAD",
    "hgvs": "HGVS",
    "hgvsc": "HGVSc",
    "hgvsg": "HGVSg",
    "hgvsp": "HGVSp",
    "mane": "MANE",
    "mde": "MDE",
    "moi": "MOI",
    "nmd": "NMD",
    "pmid": "PMID",
    "ptc": "PTC",
    "rna": "RNA",
    "sv": "SV",
    "url": "URL",
    "urls": "URLs",
    "vbc": "VBC",
}
_IDENT = re.compile(r"[A-Za-z][A-Za-z0-9]*")
_CAMEL = re.compile(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")


def words(key: str) -> str:
    """A JSON key in plain words: `phenotypeSpecificity` → `phenotype specificity`.

    Keys that are not camelCase identifiers (record keys, `P/LP`, `likely pathogenic`) stay as
    they are.
    """
    if key in _ALIAS:
        return _ALIAS[key]
    if not _IDENT.fullmatch(key):
        return key
    out: list[str] = []
    for part in _CAMEL.sub(" ", key).split():
        low = part.lower()
        if low in _ACRONYMS:
            part = _ACRONYMS[low]
        elif sum(c.isupper() for c in part) < 2:
            part = low
        if out and out[-1] == "non":
            out[-1] = f"non-{part}"
        else:
            out.append(part)
    return " ".join(out)


def num(v: int | float) -> str:
    """A number as in the JSON, but `4e-05` as `0.00004`."""
    s = json.dumps(v)
    return format(Decimal(s), "f") if "e" in s or "E" in s else s


def score_text(score: float | None) -> str:
    """`+1.0`, `-2.5`, `0.0`, or `—` when there is no score; the digits are the JSON's."""
    if score is None:
        return "—"
    return ("+" if score > 0 else "") + num(0.0 if score == 0 else score)


def clean(text: str) -> str:
    """Text with each run of white space as one space (no blank line can end the HTML block)."""
    return " ".join(text.split())


def _cut(text: str) -> str:
    head = text[:CUT]
    return (head.rsplit(" ", 1)[0] if " " in head else head) + " …"


def _esc_key(key: str) -> str:
    return key.replace("~", "~0").replace("/", "~1")


def _unescape(key: str) -> str:
    return key.replace("~1", "/").replace("~0", "~")


def _p(path: str, key: str | int) -> str:
    """The JSON Pointer of `key` under `path`."""
    return f"{path}/{_esc_key(str(key))}"


@dataclass
class Seg:
    """A piece of a row. `leaves` are the JSON Pointers of the scalar leaves it shows."""

    text: str
    cls: str = ""
    href: str | None = None
    title: str | None = None
    leaves: tuple[str, ...] = ()


@dataclass
class Row:
    """One row, its child rows (tier 1) and its fold (tier 2). `name` labels a fold row in the
    fold's summary."""

    segs: list[Seg]
    kids: list[Row] = field(default_factory=list)
    fold: list[Row] = field(default_factory=list)
    name: str = ""


def _key(key: str, label: str | None = None) -> Seg:
    """A key in plain words, with the JSON key as its tooltip."""
    return Seg(f"{label or words(key)}: ", "k", title=key)


def _sep(text: str = " · ") -> Seg:
    return Seg(text, "m")


def _width(segs: list[Seg]) -> int:
    return sum(len(s.text) for s in segs)


def _joined(parts: list[list[Seg]], sep: str = ", ") -> list[Seg]:
    out: list[Seg] = []
    for part in parts:
        if out:
            out.append(Seg(sep))
        out += part
    return out


def _is_concept(v: object) -> bool:
    return isinstance(v, dict) and v.get("type") == "MappableConcept"


def _is_method(v: object) -> bool:
    return isinstance(v, dict) and v.get("type") == "Method"


def _is_coding(v: object) -> bool:
    return isinstance(v, dict) and "code" in v and set(v) <= {"system", "code", "iris", "name"}


def _is_data_item(v: object) -> bool:
    return isinstance(v, dict) and v.get("type") == "DataItem" and "value" in v


def _is_extensions(v: object) -> bool:
    return isinstance(v, list) and all(
        isinstance(e, dict) and isinstance(e.get("name"), str) and set(e) <= {"name", "value"}
        for e in v
    )


def _is_scalar(v: object) -> bool:
    return v is None or isinstance(v, (str, int, float, bool))


class _Fold:
    """What one node puts in its fold, collected while its tier-1 rows are built."""

    def __init__(self) -> None:
        self.codes: list[list[Seg]] = []
        self.rows: list[Row] = []
        self.types: dict[str, dict[str | None, list[str]]] = {}

    def type(self, name: str, where: str | None, path: str) -> None:
        """Note the type of this node (`where` None) or of a nested object."""
        self.types.setdefault(name, {}).setdefault(where, []).append(path)

    def out(self) -> list[Row]:
        """The fold's rows: concept codes, the collected rows, then the types of nested objects."""
        rows: list[Row] = []
        if self.codes:
            rows.append(Row([Seg("codes: ", "k"), *_joined(self.codes, " · ")], name="codes"))
        rows += self.rows
        if self.types:
            parts = []
            for t, places in self.types.items():
                paths = tuple(p for ps in places.values() for p in ps)
                where = ", ".join(w for w in places if w)
                parts.append(
                    [Seg(t, "c", leaves=paths), *([Seg(f" ({where})", "m")] if where else [])]
                )
            rows.append(Row([Seg("types: ", "k", title="type"), *_joined(parts)], name="types"))
        return rows


class _Builder:
    def __init__(self, linker: Linker) -> None:
        self.linker = linker
        self.bundle = linker.bundle
        sid = next(iter(self.bundle.get("classification") or {}), "")
        self.prefix = sid.split(":", 1)[1] + "." if ":" in sid else None

    # ── leaves ──────────────────────────────────────────────────────────────

    def short_key(self, key: str) -> str:
        """An evidence record's key without its namespace and the bundle's own prefix."""
        k = key.split(":", 1)[1] if ":" in key else key
        return k[len(self.prefix) :] if self.prefix and k.startswith(self.prefix) else k

    def pointer(self, v: str, path: str, fold: _Fold | None) -> Seg:
        """A record pointer as a link: an evidence record by its short key, a concept or variant
        by its name; the full key is the tooltip, and a name's key also goes in the fold."""
        m = PTR_RE.match(v)
        assert m is not None
        sec, key, rest = m[1], _unescape(m[2]), m[3] or ""
        rec = (self.bundle.get(sec) or {}).get(key)
        name = rec.get("name") if isinstance(rec, dict) and sec != "evidence" else None
        if isinstance(name, str) and name:
            label = clean(name)
            if fold is not None and label != key:
                fold.codes.append([Seg(f"{label} "), Seg(key, "c")])
        elif sec == "evidence":
            label = self.short_key(key)
        else:
            label = key
        return Seg(label + rest, href=self.linker.record_url(key), title=key + rest, leaves=(path,))

    def url(self, v: str, path: str) -> Seg:
        shown = re.sub(r"^https?://", "", v)
        if len(shown) > URL_SHOWN:
            shown = shown[: URL_SHOWN - 1] + "…"
        return Seg(shown, href=v, title=v, leaves=(path,))

    def scalar(self, v: object, path: str, fold: _Fold | None = None) -> Seg:
        """One scalar in full: flags as yes / no / unknown, pointers and URLs as links."""
        if v is None:
            return Seg("null", "m", leaves=(path,))
        if isinstance(v, bool):
            return Seg("yes" if v else "no", leaves=(path,))
        if isinstance(v, (int, float)):
            return Seg(num(v), leaves=(path,))
        s = str(v)
        if s in FLAGS:
            return Seg(FLAGS[s], leaves=(path,))
        if m := STUB_RE.match(s):
            return Seg(m["code"], "c", leaves=(path,))
        if PTR_RE.match(s):
            return self.pointer(s, path, fold)
        if s.startswith(("http://", "https://")):
            return self.url(s, path)
        if ID_RE.match(s) and (href := self.linker.id_url(s)):
            return Seg(s, "c", href=href, title="method code page", leaves=(path,))
        return Seg(clean(s), leaves=(path,))

    # ── tier 1: values on one row ───────────────────────────────────────────

    def collapsible(self, v: dict) -> bool:
        """Whether an object is written on its parent's row (its rest going in the fold)."""
        if not v:
            return True
        if _is_concept(v) or _is_method(v) or _is_coding(v):
            return True
        shown = {k: x for k, x in v.items() if k not in TECH and k != "type"}
        if isinstance(v.get("name"), str) and set(shown) == {"name"}:
            return len(clean(v["name"])) <= LONG
        if not shown or len(shown) > 4 or not all(_is_scalar(x) for x in shown.values()):
            return False
        return sum(len(words(k)) + len(str(x)) + 2 for k, x in shown.items()) <= ONE_ROW

    def inline(self, v: object, path: str, where: str, fold: _Fold) -> list[Seg] | None:
        """A value on one row, or None when it needs rows of its own."""
        if isinstance(v, str) and len(clean(v)) > LONG:
            return None
        if _is_scalar(v):
            return [self.scalar(v, path, fold)]
        if isinstance(v, list):
            if not v:
                return [Seg("[]", "m")]
            for x in v:
                if isinstance(x, list) or (isinstance(x, dict) and not self.collapsible(x)):
                    return None
                if isinstance(x, str) and len(clean(x)) > LONG:
                    return None
            return _joined(
                [self.inline(x, _p(path, i), where, fold) or [] for i, x in enumerate(v)]
            )
        assert isinstance(v, dict)
        if not v:
            return [Seg("{}", "m")]
        if not self.collapsible(v):
            return None
        return self.collapse(v, path, where, fold)

    def collapse(self, v: dict, path: str, where: str, fold: _Fold) -> list[Seg]:
        """An object on one row. Its type and the fields not shown go in `fold`."""
        if _is_method(v):
            head, desc = self.method(v, path, where, fold)
            return head + ([_sep(" — "), *desc] if desc else [])
        used: set[str] = {"type"}
        if isinstance(v.get("type"), str):
            fold.type(v["type"], where, _p(path, "type"))
        rest_coding: dict | None = None
        if _is_concept(v):
            segs, used_c, rest_coding = self.concept_label(v, path, fold)
            used |= used_c
        elif _is_coding(v):
            segs = [Seg(clean(v["code"]), "c", leaves=(_p(path, "code"),))]
            used.add("code")
        elif isinstance(v.get("name"), str) and not {
            k for k in v if k not in TECH and k not in ("type", "name")
        }:
            segs = [Seg(clean(v["name"]), leaves=(_p(path, "name"),))]
            used.add("name")
        else:
            parts = []
            for k, x in v.items():
                if k in TECH or k == "type":
                    continue
                parts.append([Seg(f"{words(k)} ", "k", title=k), self.scalar(x, _p(path, k), fold)])
                used.add(k)
            segs = _joined(parts)
        rest = {k: x for k, x in v.items() if k not in used}
        if rest_coding:
            rest["primaryCoding"] = rest_coding
        if rest:
            fold.rows.append(self.full_row(where, rest, path, label=where))
        return segs

    def concept_label(self, v: dict, path: str, fold: _Fold) -> tuple[list[Seg], set[str], dict]:
        """A concept's name for tier 1 (its code when it has no name); the code and system go in
        the fold's codes row. Returns the segments, the keys used and the coding's other keys."""
        pc = v.get("primaryCoding")
        coding = pc if isinstance(pc, dict) else {}
        cpath = _p(path, "primaryCoding")
        name = v.get("name") if isinstance(v.get("name"), str) else None
        code = coding.get("code") if _is_scalar(coding.get("code")) else None
        system = coding.get("system") if isinstance(coding.get("system"), str) else None
        used: set[str] = set()
        if name:
            segs = [Seg(clean(name), leaves=(_p(path, "name"),))]
            used.add("name")
        elif code is not None:
            segs = [Seg(clean(str(code)), "c", leaves=(_p(cpath, "code"),))]
        elif isinstance(v.get("id"), str):
            segs = [Seg(v["id"], "c", leaves=(_p(path, "id"),))]
            used.add("id")
        else:
            segs = []
        entry: list[Seg] = []
        if code is not None and name:
            entry += [
                Seg(f"{clean(name)} "),
                Seg(clean(str(code)), "c", leaves=(_p(cpath, "code"),)),
            ]
        elif segs and not name:
            entry.append(Seg(head_text(segs), "c"))  # the label again, to name the system
        if system is not None:
            entry += [Seg(" ("), self.scalar(system, _p(cpath, "system")), Seg(")")]
        if entry and (system is not None or name):
            fold.codes.append(entry)
        rest_coding = {k: x for k, x in coding.items() if k not in ("code", "system")}
        if isinstance(pc, dict):
            used.add("primaryCoding")
        return segs, used, rest_coding

    def method(self, v: dict, path: str, where: str, fold: _Fold) -> tuple[list[Seg], list[Seg]]:
        """A method as its code (linked to its code page) and its description. A master id
        (`svcv4:<CODE>:<version>`) shows only its code; another namespace shows its full id.
        The full id, `methodType` and the rest go in the fold."""
        used = {"type"}
        if isinstance(v.get("type"), str):
            fold.type(v["type"], where, _p(path, "type"))
        mid = v.get("id") if isinstance(v.get("id"), str) else ""
        name = v.get("name") if isinstance(v.get("name"), str) else None
        m = ID_RE.match(mid)
        if m and m["ns"] == MASTER_NAMESPACE:
            leaves = (_p(path, "name"),) if name == m["code"] else ()
            if leaves:
                used.add("name")
            head = [Seg(m["code"], "c", href=self.linker.id_url(mid), title=mid, leaves=leaves)]
        elif mid:
            head = [Seg(mid, "c", leaves=(_p(path, "id"),))]
            used.add("id")
        elif name:
            head = [Seg(clean(name), leaves=(_p(path, "name"),))]
            used.add("name")
        else:
            head = []
        desc: list[Seg] = []
        d = v.get("description")
        if isinstance(d, str) and d and len(clean(d)) <= LONG and clean(d) != head_text(head):
            desc = [Seg(clean(d), leaves=(_p(path, "description"),))]
            used.add("description")
        rest = {k: x for k, x in v.items() if k not in used}
        if rest:
            fold.rows.append(self.full_row(where, rest, path, label=where))
        return head, desc

    # ── tier 1: rows ────────────────────────────────────────────────────────

    def body(
        self, obj: dict, path: str, fold: _Fold, skip: frozenset[str] = frozenset()
    ) -> list[Row]:
        """The tier-1 rows of an object's fields, in source order, provenance counts last; its
        technical fields go in `fold`."""
        rows: list[Row] = []
        last: list[Row] = []
        for k, v in obj.items():
            if k in skip:
                continue
            p = _p(path, k)
            if k == "type" and isinstance(v, str):
                fold.type(v, None, p)
            elif k == "extensions" and _is_extensions(v):
                self.extensions(v, p, fold)
            elif k in PROVENANCE:
                n = len(v) if isinstance(v, list) else 1
                noun = PROVENANCE[k] + ("" if n == 1 else "s")
                last.append(Row([_key(k), Seg(f"{n} {noun}")]))
                fold.rows.append(self.provenance(k, v, p))
            elif k in TECH or (k == "location" and isinstance(v, dict)):
                fold.rows.append(self.full_row(k, v, p))
            else:
                rows += self.field(k, v, p, fold)
        return rows + last

    def field(
        self, k: str, v: object, path: str, fold: _Fold, label: str | None = None
    ) -> list[Row]:
        if isinstance(v, str) and len(clean(v)) > LONG:
            fold.rows.append(Row([_key(k, label), Seg(clean(v), leaves=(path,))], name=words(k)))
            return [Row([_key(k, label), Seg(_cut(clean(v)))])]
        segs = self.inline(v, path, label or words(k), fold)
        if segs is not None:
            return [Row([_key(k, label), *segs])]
        if isinstance(v, dict):
            if _is_data_item(v):
                return [Row([_key(k, label)], [self.data_item(v, path)])]
            sub = _Fold()
            return [Row([_key(k, label)], self.body(v, path, sub), sub.out())]
        assert isinstance(v, list)
        where = label or words(k)
        return [Row([_key(k, label)], [self.item(x, _p(path, i), where) for i, x in enumerate(v)])]

    def item(self, x: object, path: str, where: str) -> Row:
        """One item of a list that does not fit on a row."""
        if isinstance(x, dict) and x.get("type") == "EvidenceLine":
            return self.line(x, path, root=False)
        if _is_data_item(x):
            return self.data_item(x, path)
        fold = _Fold()
        if isinstance(x, str) and len(clean(x)) > LONG:
            fold.rows.append(Row([Seg(clean(x), leaves=(path,))], name="full text"))
            return Row([Seg(_cut(clean(x)))], fold=fold.out())
        named = isinstance(x, dict) and not (_is_concept(x) or _is_method(x) or _is_coding(x))
        head, used = self.label(x, path) if named else ([], set())
        if not head and (segs := self.inline(x, path, where, fold)) is not None:
            return Row(segs, fold=fold.out())
        if isinstance(x, list):
            return Row([], [self.item(y, _p(path, j), where) for j, y in enumerate(x)])
        assert isinstance(x, dict)
        if "type" in x and isinstance(x["type"], str):
            fold.type(x["type"], where, _p(path, "type"))
            used = used | {"type"}
        kids = self.body(x, path, fold, frozenset(used))
        if not head and kids and not kids[0].kids and not kids[0].fold:
            head = kids.pop(0).segs
        return Row(head, kids, fold.out())

    def label(self, x: dict, path: str) -> tuple[list[Seg], set[str]]:
        """The head of an object in a list: its name, or else its id."""
        for k in ("name", "id"):
            v = x.get(k)
            if isinstance(v, str) and v and len(v) <= LONG:
                return [Seg(clean(v), "b", leaves=(_p(path, k),))], {k}
        return [], set()

    def extensions(self, v: list[dict], path: str, fold: _Fold) -> None:
        """Each extension as a fold row."""
        for i, e in enumerate(v):
            ep = _p(path, i)
            label = Seg(f"{words(e['name'])}: ", "k", title=e["name"], leaves=(_p(ep, "name"),))
            if "value" not in e:
                fold.rows.append(Row([label], name=words(e["name"])))
                continue
            row = self.full_row(e["name"], e["value"], _p(ep, "value"))
            row.segs[0] = label
            fold.rows.append(row)

    def selection(self, obj: dict, path: str, fold: _Fold) -> list[Seg] | None:
        """A scored `select_one` line's outcome as `selected MIS`, the code linked to its code
        page; its type and coding system go in the fold. None when it is not that shape."""
        m = obj.get("specifiedBy")
        if not (isinstance(m, dict) and m.get("methodType") == "select_one"):
            return None
        if "scoreOfEvidenceProvided" not in obj:
            return None
        oc = obj.get("evidenceOutcome")
        if not (_is_concept(oc) and set(oc) <= {"type", "name", "primaryCoding"}):
            return None
        pc = oc.get("primaryCoding")
        if not (isinstance(pc, dict) and set(pc) == {"system", "code"}):
            return None
        code = pc["code"]
        if not (isinstance(code, str) and oc.get("name", code) == code):
            return None
        op = _p(path, "evidenceOutcome")
        cp = _p(op, "primaryCoding")
        leaves = (_p(cp, "code"), *((_p(op, "name"),) if "name" in oc else ()))
        fold.type(oc["type"], "outcome", _p(op, "type"))
        fold.codes.append(
            [
                Seg("selected "),
                Seg(code, "c"),
                Seg(" ("),
                self.scalar(pc["system"], _p(cp, "system")),
                Seg(")"),
            ]
        )
        href = self.linker.code_url(code, m.get("name"))
        return [
            Seg("selected ", "k", title="evidenceOutcome"),
            Seg(code, "c", href=href, title="code page", leaves=leaves),
        ]

    def provenance(self, k: str, v: object, path: str) -> Row:
        """The fold row of a provenance field: its items as linked labels."""
        items = list(enumerate(v)) if isinstance(v, list) else [(None, v)]
        parts: list[list[Seg]] = []
        for i, x in items:
            p = path if i is None else _p(path, i)
            segs = self.full_inline(x, p)
            if segs is None:
                return self.full_row(k, v, path)
            parts.append(segs)
        return Row([_key(k), *_joined(parts)], name=words(k))

    # ── tier 2: every field, in full ────────────────────────────────────────

    def full_inline(self, v: object, path: str) -> list[Seg] | None:
        """A value written in full on one row, or None when it is too big. An object shows its
        type first, then `key value` pairs; its name, title and URLs go without a key."""
        if _is_scalar(v):
            return [self.scalar(v, path)]
        if isinstance(v, list):
            if not v:
                return [Seg("[]", "m")]
            parts = [self.full_inline(x, _p(path, i)) for i, x in enumerate(v)]
            if any(p is None for p in parts):
                return None
            segs = _joined([p for p in parts if p is not None])
            if not all(_is_scalar(x) for x in v) and _width(segs) > ONE_ROW:
                return None
            return segs
        assert isinstance(v, dict)
        if not v:
            return [Seg("{}", "m")]
        parts = []
        for k, x in v.items():
            p = _p(path, k)
            if k == "type" and isinstance(x, str):
                parts.append([Seg(x, "c", leaves=(p,))])
                continue
            sub = self.full_inline(x, p)
            if sub is None:
                return None
            if k in ("name", "title", "urls"):
                parts.append(sub)
            elif isinstance(x, dict):
                parts.append([Seg(f"{words(k)} (", "k", title=k), *sub, Seg(")", "k")])
            else:
                parts.append([Seg(f"{words(k)} ", "k", title=k), *sub])
        segs = _joined(parts, " · ")
        return segs if _width(segs) <= ONE_ROW else None

    def full_row(self, k: str, v: object, path: str, label: str | None = None) -> Row:
        """A fold row: a field in full, on one row or as nested rows."""
        name = label or words(k)
        key = _key(k, label)
        segs = self.full_inline(v, path)
        if segs is not None:
            return Row([key, *segs], name=name)
        if isinstance(v, dict):
            return Row([key], [self.full_row(x, y, _p(path, x)) for x, y in v.items()], name=name)
        assert isinstance(v, list)
        return Row([key], [self.full_item(x, _p(path, i)) for i, x in enumerate(v)], name=name)

    def full_item(self, x: object, path: str) -> Row:
        segs = self.full_inline(x, path)
        if segs is not None:
            return Row(segs)
        if isinstance(x, list):
            return Row([], [self.full_item(y, _p(path, j)) for j, y in enumerate(x)])
        assert isinstance(x, dict)
        head, used = self.label(x, path)
        if not head and isinstance(x.get("type"), str):
            head, used = [Seg(x["type"], "c", leaves=(_p(path, "type"),))], {"type"}
        kids = [self.full_row(k, v, _p(path, k)) for k, v in x.items() if k not in used]
        if not head and kids and not kids[0].kids:
            head = kids.pop(0).segs
        return Row(head, kids)

    # ── heads: evidence lines, data items, the Statement, concepts ──────────

    def badge(self, obj: dict, path: str) -> list[Seg]:
        t = obj.get("type")
        return [Seg(t, "t", leaves=(_p(path, "type"),))] if isinstance(t, str) else []

    def children(self, obj: dict, path: str, fold: _Fold) -> tuple[list[Row], set[str]]:
        """A line's or the Statement's items: data items and unstubbed lines as rows, stubbed
        lines as one `lines below` row."""
        rows: list[Row] = []
        used: set[str] = set()
        for key in ("hasEvidenceItems", "hasEvidenceLines"):
            items = obj.get(key)
            if not isinstance(items, list):
                continue
            used.add(key)
            kp = _p(path, key)
            stubs = []
            for i, x in enumerate(items):
                if isinstance(x, str) and STUB_RE.match(x):
                    stubs.append([self.scalar(x, _p(kp, i))])
                else:
                    rows.append(self.item(x, _p(kp, i), words(key)))
            if stubs:
                rows.append(Row([Seg("lines below: ", "k", title=key), *_joined(stubs)]))
        return rows, used

    def line(self, obj: dict, path: str, root: bool) -> Row:
        """An evidence line: a head `CODE  score  direction  [outcome]  description`, then its
        data items and child lines. A `select_one` line's outcome reads `selected MIS`."""
        fold = _Fold()
        head = self.badge(obj, path) if root else []
        used = {"type"} if root else set()
        desc: list[Seg] = []
        parts: list[list[Seg]] = []
        m = obj.get("specifiedBy")
        if isinstance(m, dict):
            code, desc = self.method(m, _p(path, "specifiedBy"), "method", fold)
            for s in code:
                s.cls = (s.cls + " b").strip()
            parts.append(code)
            used.add("specifiedBy")
        if "scoreOfEvidenceProvided" in obj and isinstance(
            obj["scoreOfEvidenceProvided"], (int, float)
        ):
            score = obj["scoreOfEvidenceProvided"]
            parts.append(
                [Seg(score_text(score), "b", leaves=(_p(path, "scoreOfEvidenceProvided"),))]
            )
            used.add("scoreOfEvidenceProvided")
        for k in ("directionOfEvidenceProvided", "strengthOfEvidenceProvided"):
            if k in obj and (segs := self.inline(obj[k], _p(path, k), words(k), fold)) is not None:
                parts.append(segs)
                used.add(k)
        if "evidenceOutcome" in obj and (sel := self.selection(obj, path, fold)) is not None:
            parts.append(sel)
            used.add("evidenceOutcome")
        elif "evidenceOutcome" in obj:
            out = self.inline(obj["evidenceOutcome"], _p(path, "evidenceOutcome"), "outcome", fold)
            if out is not None:
                parts.append([_key("evidenceOutcome"), *out])
                used.add("evidenceOutcome")
        if desc:
            parts.append(desc)
        head += _joined(parts, " · ") if not head else [Seg(" "), *_joined(parts, " · ")]
        items, used_items = self.children(obj, path, fold)
        rest = self.body(obj, path, fold, frozenset(used | used_items))
        return Row(head, rest + items, fold.out())

    def data_item(self, obj: dict, path: str, root: bool = False) -> Row:
        """A data item: its name as the head, then the fields of its value."""
        fold = _Fold()
        head = self.badge(obj, path) if root else []
        used = {"name", "value"} | ({"type"} if root else set())
        if isinstance(obj.get("name"), str):
            head += [Seg(" ")] if head else []
            head.append(Seg(obj["name"], "b", leaves=(_p(path, "name"),)))
        else:
            used.discard("name")
        rows = self.body(obj, path, fold, frozenset(used))
        val, vp = obj["value"], _p(path, "value")
        if isinstance(val, dict) and val:
            rows += self.body(val, vp, fold)
        else:
            rows += self.field("value", val, vp, fold)
        return Row(head, rows, fold.out())

    def statement(self, obj: dict, path: str) -> Row:
        """A Statement: a head `classification  score  direction`, then the proposition as
        variant, condition, gene and qualifiers, then the other fields and the lines."""
        fold = _Fold()
        head = self.badge(obj, path)
        used = {"type"}
        parts: list[list[Seg]] = []
        cls = obj.get("classification")
        if cls is not None and (
            segs := self.inline(cls, _p(path, "classification"), "classification", fold)
        ):
            for s in segs:
                s.cls = (s.cls + " b").strip()
            parts.append(segs)
            used.add("classification")
        if isinstance(obj.get("score"), (int, float)) and not isinstance(obj["score"], bool):
            parts.append([Seg(f"{num(obj['score'])} points", leaves=(_p(path, "score"),))])
            used.add("score")
        if isinstance(obj.get("direction"), str):
            parts.append([self.scalar(obj["direction"], _p(path, "direction"))])
            used.add("direction")
        if parts:
            head += [Seg(" "), *_joined(parts, " · ")]
        rows: list[Row] = []
        prop = obj.get("proposition")
        if isinstance(prop, dict):
            rows += self.proposition(prop, _p(path, "proposition"), fold)
            used.add("proposition")
        items, used_items = self.children(obj, path, fold)
        rows += self.body(obj, path, fold, frozenset(used | used_items))
        return Row(head, rows + items, fold.out())

    #: The proposition's rows on a Statement, each from one or more keys.
    PROPOSITION_ROWS = (
        ("variant", ("subject",)),
        ("condition", ("object", "modeOfInheritanceQualifier")),
        ("gene", ("geneContextQualifier", "transcriptQualifier")),
        ("qualifiers", ("alleleOriginQualifier", "penetranceQualifier")),
    )

    def proposition(self, prop: dict, path: str, fold: _Fold) -> list[Row]:
        rows: list[Row] = []
        used: set[str] = set()
        for label, keys in self.PROPOSITION_ROWS:
            parts, shown = [], []
            for k in keys:
                if k in prop and (segs := self.inline(prop[k], _p(path, k), words(k), fold)):
                    parts.append(segs)
                    shown.append(k)
            if parts:
                rows.append(
                    Row([Seg(f"{label}: ", "k", title=" · ".join(shown)), *_joined(parts, " · ")])
                )
                used.update(shown)
        if isinstance(prop.get("type"), str):
            fold.type(prop["type"], "proposition", _p(path, "type"))
            used.add("type")
        tech = {k: v for k, v in prop.items() if k not in used and (k == "predicate" or k in TECH)}
        if tech:
            fold.rows.append(self.full_row("proposition", tech, path))
        for k, v in prop.items():
            if k not in used and k not in tech:
                rows += self.field(k, v, _p(path, k), fold)
        return rows

    def concept(self, obj: dict, path: str) -> Row:
        """A concept: a head `Type  conceptType  name`; its code in the fold."""
        fold = _Fold()
        head = self.badge(obj, path)
        used = {"type"}
        ct = obj.get("conceptType")
        if isinstance(ct, str):
            head += [Seg(" "), Seg(ct, "m", leaves=(_p(path, "conceptType"),))]
            used.add("conceptType")
        segs, used_c, rest_coding = self.concept_label(obj, path, fold)
        for s in segs:
            s.cls = (s.cls + " b").strip()
        head += [Seg(" "), *segs] if segs else []
        used |= used_c
        rows = self.body(obj, path, fold, frozenset(used))
        if rest_coding:
            fold.rows.append(self.full_row("primaryCoding", rest_coding, _p(path, "primaryCoding")))
        return Row(head, rows, fold.out())

    def root(self, obj: object) -> Row:
        path = ""
        if not isinstance(obj, dict):
            return self.item(obj, path, "item")
        t = obj.get("type")
        if t == "EvidenceLine":
            return self.line(obj, path, root=True)
        if t == "Statement" and isinstance(obj.get("proposition"), dict):
            return self.statement(obj, path)
        if t == "MappableConcept":
            return self.concept(obj, path)
        if _is_data_item(obj):
            return self.data_item(obj, path, root=True)
        fold = _Fold()
        head = self.badge(obj, path)
        used = {"type"}
        name = obj.get("name")
        if isinstance(name, str) and len(clean(name)) <= LONG:
            head += [Seg(" "), Seg(clean(name), "b", leaves=(_p(path, "name"),))]
            used.add("name")
        return Row(head, self.body(obj, path, fold, frozenset(used)), fold.out())


def head_text(segs: list[Seg]) -> str:
    return "".join(s.text for s in segs)


def compact_rows(obj: object, linker: Linker) -> Row:
    """The Compact view of `obj` as one root row, before it is written as HTML."""
    return _Builder(linker).root(obj)


def summary(fold: list[Row]) -> str:
    """The fold's summary: `more: ` and the names of its rows (types only when alone)."""
    names: list[str] = []
    for r in fold:
        if r.name and r.name not in names:
            names.append(r.name)
    shown = [n for n in names if n != "types"] or names
    return "more: " + ", ".join(shown) if shown else "more"


def _segs_html(segs: list[Seg]) -> str:
    out = []
    for s in segs:
        text = html.escape(s.text, quote=False)
        attrs = f' class="{s.cls}"' if s.cls else ""
        if s.title:
            attrs += f' title="{html.escape(s.title)}"'
        if s.href is not None:
            out.append(f'<a href="{html.escape(s.href)}"{attrs}>{text}</a>')
        elif attrs:
            out.append(f"<span{attrs}>{text}</span>")
        else:
            out.append(text)
    return "".join(out)


def _rows_html(rows: list[Row]) -> str:
    return "<ul>" + "".join(_row_html(r) for r in rows) + "</ul>" if rows else ""


def _row_html(row: Row) -> str:
    out = _segs_html(row.segs) + _rows_html(row.kids)
    if row.fold:
        out += (
            f'<details class="more"><summary>{html.escape(summary(row.fold), quote=False)}'
            f"</summary>{_rows_html(row.fold)}</details>"
        )
    return f"<li>{out}</li>"


def compact_html(obj: object, linker: Linker) -> str:
    """The Compact tab: tier-1 rows with a `<details>` fold on each node (spec §6.3)."""
    return f'<div class="compact"><ul>{_row_html(compact_rows(obj, linker))}</ul></div>'
