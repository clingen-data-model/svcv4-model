"""`notes.md` prose as HTML for the artifact pages, through pandoc.

The pages are read back with ``pandoc -f html -t gfm`` (`recover.notes`), so they are written
with pandoc too: each section body goes Markdown → pandoc AST → HTML. A body can be split
into groups of top-level blocks (`split_record_prose`) so that each record's prose can sit
next to its JSON window. Each page takes two pandoc runs: one to parse, one to write.
"""

from __future__ import annotations

import json
import re
import subprocess

#: A paragraph that separates bodies in one pandoc run; it never occurs in prose.
SEP = "SVCV4ARTIFACTSEPARATOR"
_SEP_PARA = {"t": "Para", "c": [{"t": "Str", "c": SEP}]}


def _pandoc(src: str, frm: str, to: str) -> str:
    return subprocess.run(
        ["pandoc", "-f", frm, "-t", to, "--wrap=none"],
        input=src,
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def parse_bodies(bodies: list[str]) -> tuple[list[list[dict]], dict]:
    """Each Markdown body as its list of top-level pandoc blocks, and the AST's envelope."""
    doc = json.loads(_pandoc(f"\n\n{SEP}\n\n".join(bodies), "gfm", "json"))
    groups: list[list[dict]] = [[]]
    for block in doc["blocks"]:
        if block == _SEP_PARA:
            groups.append([])
        else:
            groups[-1].append(block)
    if len(groups) != len(bodies):
        raise ValueError(f"{SEP} split {len(bodies)} bodies into {len(groups)}")
    envelope = {k: v for k, v in doc.items() if k != "blocks"}
    return groups, envelope


def render_groups(groups: list[list[dict]], envelope: dict) -> list[str]:
    """Each group of blocks as HTML, in one pandoc run."""
    blocks: list[dict] = []
    for i, g in enumerate(groups):
        if i:
            blocks.append(_SEP_PARA)
        blocks += g
    out = _pandoc(json.dumps({**envelope, "blocks": blocks}), "json", "html")
    pieces = out.split(f"<p>{SEP}</p>")
    if len(pieces) != len(groups):
        raise ValueError(f"{SEP} split {len(groups)} groups into {len(pieces)}")
    return [_style(p.strip()) for p in pieces]


def _style(fragment: str) -> str:
    """The artifact's prose markup: a list is `ul.prose`, and a table has no `colgroup`.

    pandoc writes a `colgroup` of equal widths into `notes.md` for a table it keeps as HTML;
    the pages leave it out, as the hand-built pages did, and reading a page back puts it in
    again.
    """
    fragment = re.sub(r"<colgroup>.*?</colgroup>\n?", "", fragment, flags=re.S)
    return re.sub(r"^<ul>", '<ul class="prose">', fragment, flags=re.M)


def _starts_with_label(block: dict) -> bool:
    """A paragraph that opens with a bold `Note:` or `Check:` (it adds to the one before)."""
    inlines = block.get("c") or []
    if not inlines or inlines[0].get("t") != "Strong":
        return False
    first = inlines[0]["c"][0] if inlines[0]["c"] else {}
    return first.get("t") == "Str" and first.get("c") in ("Note:", "Check:")


def is_lead(block: dict) -> bool:
    """A paragraph that starts a record's prose."""
    return block.get("t") == "Para" and not _starts_with_label(block)


def split_record_prose(
    blocks: list[dict], n_records: int, per_record: bool
) -> tuple[list[dict], list[list[dict]], list[dict]]:
    """A records section's prose as (intro, one group per record, trailing).

    With `per_record` (the evidence section), each record's prose is one lead paragraph and
    the `Note:` / `Check:` paragraphs and other blocks after it; the first `n_records` groups
    go to the records in order, and the rest follow the last window. Otherwise (the variants
    and concepts sections) the leading paragraphs are the intro and the rest follow the last
    window. This is how the hand-built pages laid their prose out.
    """
    if not per_record:
        i = 0
        while i < len(blocks) and blocks[i].get("t") == "Para":
            i += 1
        return blocks[:i], [[] for _ in range(n_records)], blocks[i:]
    groups: list[list[dict]] = []
    intro: list[dict] = []
    for b in blocks:
        if is_lead(b) or not groups:
            if not groups and not is_lead(b):
                intro.append(b)
                continue
            groups.append([b])
        else:
            groups[-1].append(b)
    per = groups[:n_records] + [[] for _ in range(n_records - len(groups))]
    trailing = [b for g in groups[n_records:] for b in g]
    return intro, per, trailing
