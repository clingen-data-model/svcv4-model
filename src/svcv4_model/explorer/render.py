"""Compact | JSON windows over a JSON object, as raw HTML for a Markdown page (spec §6.3).

The Compact tab is built in `render_compact`; this module writes the JSON tab and the switch.
"""

from __future__ import annotations

import html
import json

from svcv4_model.explorer.links import ID_RE, Linker
from svcv4_model.explorer.render_compact import PTR_RE, compact_html


class Counter:
    """Per-page tab-set counter, so window ids are deterministic and never global."""

    def __init__(self) -> None:
        self._n = 0

    def next(self) -> int:
        self._n += 1
        return self._n


def _id_link(sid: str, linker: Linker) -> str | None:
    href = linker.id_url(sid) if ID_RE.match(sid) else None
    return f'<a href="{html.escape(href)}" title="method code page">' if href else None


def _ptr_link(v: str, linker: Linker) -> tuple[str, str] | None:
    """The opening tag and record key for a `#/variants|concepts|evidence/<key>` pointer."""
    m = PTR_RE.match(v)
    if not m:
        return None
    return f'<a href="{html.escape(linker.record_url(m.group(2)))}">', m.group(2)


def _json_str(v: str, linker: Linker) -> str:
    text = html.escape(json.dumps(v, ensure_ascii=False), quote=False)
    open_a = _id_link(v, linker)
    if open_a is None and (ptr := _ptr_link(v, linker)):
        open_a = ptr[0]
    return f"{open_a}{text}</a>" if open_a else text


def _json_text(o: object, linker: Linker, depth: int = 0) -> str:
    """Same text as `json.dumps(o, indent=2, ensure_ascii=False)`, with linked string values."""
    pad, inner = "  " * depth, "  " * (depth + 1)
    if isinstance(o, dict) and o:
        rows = [
            f"{inner}{html.escape(json.dumps(k, ensure_ascii=False), quote=False)}: "
            f"{_json_text(v, linker, depth + 1)}"
            for k, v in o.items()
        ]
        return "{\n" + ",\n".join(rows) + f"\n{pad}}}"
    if isinstance(o, list) and o:
        rows = [f"{inner}{_json_text(v, linker, depth + 1)}" for v in o]
        return "[\n" + ",\n".join(rows) + f"\n{pad}]"
    if isinstance(o, str):
        return _json_str(o, linker)
    return html.escape(json.dumps(o, ensure_ascii=False), quote=False)


def json_html(obj: object, linker: Linker) -> str:
    """Pretty JSON in a code block; ids and record pointers wrapped in links, text unchanged."""
    text = _json_text(obj, linker)
    return f'<div class="highlight"><pre><code class="language-json">{text}</code></pre></div>'


def window(obj: object, linker: Linker, label: str, counter: Counter) -> str:
    """A Compact | JSON switch in Material's tabbed markup (pure CSS).

    The page owns `counter`; input ids use an `__xw_` prefix so they cannot collide with the
    tab sets pymdownx.tabbed numbers itself. The HTML has no blank lines, so a Markdown HTML
    block does not end inside it. Compact is the default tab; it holds the same content as the
    JSON tab, with the technical fields in a fold (`render_compact`).
    """
    n = counter.next()
    compact = compact_html(obj, linker)
    return (
        f'<div class="tabbed-set tabbed-alternate win" data-tabs="{n}:2">'
        f'<input checked id="__xw_{n}_1" name="__xw_{n}" type="radio">'
        f'<input id="__xw_{n}_2" name="__xw_{n}" type="radio">'
        f'<div class="tabbed-labels"><label for="__xw_{n}_1">Compact</label>'
        f'<label for="__xw_{n}_2">JSON</label><span class="where">{html.escape(label)}</span></div>'
        f'<div class="tabbed-content"><div class="tabbed-block">{compact}</div>'
        f'<div class="tabbed-block">{json_html(obj, linker)}</div></div></div>'
    )
