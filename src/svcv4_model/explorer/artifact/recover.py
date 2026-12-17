"""Read a practice-variant artifact page back into its bundle and its `notes.md`.

A page shows the bundle split into JSON windows: a skeleton of the bundle's sections, the
Statement, one window per evidence line down to each family, and one per variant, concept and
evidence record. Windows refer to each other through placeholder comments
(``/* HOD line, below */``, ``/* Allele, below */``). `assemble` puts them back together. The
page prose, per heading, becomes `notes.md` (`notes`).

`normalize` applies the name fixes agreed when the bundles were first recovered from the
hand-built pages (2026-12-02). They are no-ops on pages written from the repo, and
`recover_page(..., fixes=False)` skips them.
"""

from __future__ import annotations

import html
import json
import re
import subprocess
from collections import defaultdict, deque
from dataclasses import dataclass

#: The bundle format of a page whose skeleton window does not name one (the hand-built pages).
BUNDLE_FORMAT = "0.1.0"

PANE = re.compile(r'<pre class="pane json"[^>]*>(.*?)</pre>', re.S)
PLACEHOLDER = re.compile(r"/\*\s*(.*?)\s*\*/")
LINE_PH = re.compile(r"^(\w+) line, below$")

# Agreed with Larry 2026-12-02: a case looked at but not counted keeps the
# line's own DataItem name, with notCountedReason. Since 2026-12-16, when a gate
# turns the whole code off (MYH7), the reason is on the line's outcome instead.
CASE_NAME_BY_FAMILY = {
    "CLN_AFF": "affectedCaseObservation",
    "CLN_UAF": "unaffectedIndividualObservation",
    "LOC_PHE": "locusPhenotypeSpecificity",
}


def panes(page: str) -> list[str]:
    """The text of every JSON pane on the page, tags stripped, in page order."""
    return [html.unescape(re.sub(r"<[^>]+>", "", p)) for p in PANE.findall(page)]


def parse(text: str) -> tuple[object, list[str]]:
    """Parse one window; each placeholder becomes a token, returned in order."""
    labels: list[str] = []

    def sub(m: re.Match) -> str:
        labels.append(m.group(1))
        return json.dumps(f"\x00PH{len(labels) - 1}")

    return json.loads(PLACEHOLDER.sub(sub, text)), labels


def _is_skeleton(obj: object) -> bool:
    return isinstance(obj, dict) and "type" not in obj and "classification" in obj


def assemble(windows: list[str]) -> dict:
    """The bundle from a page's windows. The skeleton is the window with the bundle's sections;
    the Statement is the window whose id is the skeleton's classification key."""
    parsed = [parse(w) for w in windows]
    skeletons = [p for p in parsed if _is_skeleton(p[0])]
    if len(skeletons) != 1:
        raise ValueError(f"expected one skeleton window, found {len(skeletons)}")
    skeleton = skeletons[0][0]
    (sid,) = skeleton["classification"]
    statement: object = None
    st_labels: list[str] = []
    lines: dict[str, deque] = defaultdict(deque)
    by_id: dict[str, object] = {}
    for obj, labels in parsed:
        if obj is skeleton:
            continue
        if obj.get("type") == "EvidenceLine":
            lines[obj["specifiedBy"]["name"]].append((obj, labels))
        elif obj.get("type") == "Statement" and obj.get("id") == sid and statement is None:
            statement, st_labels = obj, labels
        else:
            by_id[obj["id"]] = obj
    if statement is None:
        raise ValueError(f"no window for the Statement {sid}")

    def fill(obj, labels):
        if isinstance(obj, str) and obj.startswith("\x00PH"):
            label = labels[int(obj[3:])]
            m = LINE_PH.match(label)
            if not m:
                raise ValueError(f"unexpected placeholder inside a line: {label!r}")
            child, child_labels = lines[m.group(1)].popleft()
            return fill(child, child_labels)
        if isinstance(obj, dict):
            return {k: fill(v, labels) for k, v in obj.items()}
        if isinstance(obj, list):
            return [fill(v, labels) for v in obj]
        return obj

    statement = fill(statement, st_labels)
    leftovers = {k: len(v) for k, v in lines.items() if v}
    if leftovers:
        raise ValueError(f"line windows not placed: {leftovers}")

    bundle: dict = {"bundleFormat": skeleton.get("bundleFormat", BUNDLE_FORMAT)}
    for section in ("variants", "concepts", "evidence"):
        bundle[section] = {}
        for key in skeleton[section]:
            if key not in by_id:
                raise ValueError(f"{section}: no window for {key}")
            bundle[section][key] = by_id.pop(key)
    bundle["classification"] = {sid: statement}
    if by_id:
        raise ValueError(f"windows not placed: {sorted(by_id)}")
    return bundle


def normalize(bundle: dict) -> list[str]:
    """Apply the agreed DataItem name fixes; return a log of what changed."""
    log: list[str] = []

    def walk(o, code=None, path="#"):
        if isinstance(o, dict):
            if o.get("type") == "EvidenceLine":
                code = o["specifiedBy"]["name"]
            if o.get("type") == "DataItem" and o.get("name") == "caseObservation":
                family = next((f for f in CASE_NAME_BY_FAMILY if code and code.startswith(f)), None)
                if family is None:
                    raise ValueError(f"caseObservation on {code} at {path}: no rule")
                o["name"] = CASE_NAME_BY_FAMILY[family]
                log.append(f"{path}: caseObservation -> {o['name']} (on {code})")
            for k, v in o.items():
                walk(v, code, f"{path}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, code, f"{path}/{i}")

    walk(bundle)
    merge_homozygotes(bundle, log)
    fix_schema_placeholders(bundle, log)
    return log


def fix_schema_placeholders(bundle: dict, log: list[str]) -> None:
    """A bare ``reportedIn`` string is wrapped in a list, as on every other record.

    Bracketed placeholders for values still to be looked up (e.g. gnomAD
    ``locusCount``, which VA-Spec requires) are kept; the validator reports
    them as pending data.
    """
    for sec in ("evidence",):
        for key, rec in bundle[sec].items():
            if isinstance(rec.get("reportedIn"), str):
                rec["reportedIn"] = [rec["reportedIn"]]
                log.append(f"#/{sec}/{key}: reportedIn wrapped in a list")


PER_INDIVIDUAL = ("zygosity", "group", "karyotypicSex")


def merge_homozygotes(bundle: dict, log: list[str]) -> None:
    """Agreed with Larry 2026-12-02: one ``homozygoteTally`` per POP_HMZ line.

    Per-individual ``homozygousObservation`` items become ``observations`` in
    the tally; ``count`` is their number. Shared fields must agree.
    """

    def walk(o, path="#"):
        if isinstance(o, dict):
            items = o.get("hasEvidenceItems", [])
            obs = [
                i for i in items if isinstance(i, dict) and i.get("name") == "homozygousObservation"
            ]
            if obs:
                shared = [
                    {k: v for k, v in i["value"].items() if k not in PER_INDIVIDUAL} for i in obs
                ]
                if any(s != shared[0] for s in shared):
                    raise ValueError(
                        f"{path}: homozygousObservation items differ beyond {PER_INDIVIDUAL}"
                    )
                tally = {"count": len(obs)}
                tally.update({k: v for k, v in shared[0].items() if k != "sourceRecords"})
                tally["observations"] = [
                    {k: i["value"][k] for k in PER_INDIVIDUAL if k in i["value"]} for i in obs
                ]
                tally["sourceRecords"] = shared[0]["sourceRecords"]
                first = items.index(obs[0])
                o["hasEvidenceItems"] = [i for i in items if i not in obs]
                o["hasEvidenceItems"].insert(
                    first, {"type": "DataItem", "name": "homozygoteTally", "value": tally}
                )
                log.append(
                    f"{path}: {len(obs)} homozygousObservation -> homozygoteTally "
                    f"(count {len(obs)})"
                )
            for k, v in o.items():
                walk(v, f"{path}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{path}/{i}")

    walk(bundle)


HEADING = re.compile(r"<(h[1-3])([^>]*)>(.*?)</\1>", re.S)
#: Headings that only label JSON windows: a record's key (``rid``), or a section the generator
#: added because `notes.md` has none for a window (``auto``). They are not prose.
WINDOW_HEADING = re.compile(r'<(h[1-3])[^>]*class="(?:rid|auto)"[^>]*>.*?</\1>', re.S)


def html_to_md(chunk: str) -> str:
    """One section's HTML as GitHub Markdown, as `notes.md` holds it."""
    return subprocess.run(
        ["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"],
        input=chunk,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def notes(page: str) -> str:
    """The page prose, per heading, as Markdown. JSON windows are left out."""
    body = page[page.index("<h1") :]
    body = re.sub(r"<script.*?</script>", "", body, flags=re.S)
    body = re.sub(r'<section class="win".*?</section>', "", body, flags=re.S)
    body = WINDOW_HEADING.sub("", body)
    parts = HEADING.split(body)
    out: list[str] = []
    # parts: [pre, tag, attrs, text, chunk, tag, attrs, text, chunk, ...]
    for i in range(1, len(parts), 4):
        tag, attrs, text, chunk = parts[i : i + 4]
        m = re.search(r'id="([^"]+)"', attrs)
        title = html.unescape(re.sub(r"<[^>]+>", "", text)).strip()
        md = html_to_md(chunk)
        level = "#" * int(tag[1])
        anchor = f" {{#{m.group(1)}}}" if m else ""
        out.append(f"{level} {title}{anchor}\n\n{md}".rstrip())
    return "\n\n".join(out) + "\n"


def dump_bundle(bundle: dict) -> str:
    """A bundle as `bundle.json` holds it."""
    return json.dumps(bundle, indent=2, ensure_ascii=False) + "\n"


@dataclass(frozen=True)
class Recovered:
    bundle: dict
    notes: str
    log: list[str]


def recover_page(page: str, fixes: bool = True) -> Recovered:
    """The bundle and `notes.md` of one page; `fixes` applies `normalize`."""
    bundle = assemble(panes(page))
    log = normalize(bundle) if fixes else []
    return Recovered(bundle, notes(page), log)
