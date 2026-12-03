"""Compact | JSON windows over a JSON object, as raw HTML for a Markdown page (spec §6.3)."""

from __future__ import annotations

import html
import json
import re

from svcv4_model.explorer.links import ID_RE, Linker

_PTR_RE = re.compile(r"^#/(variants|concepts|evidence)/([^/]+)(/.*)?$", re.S)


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
    m = _PTR_RE.match(v)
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


def _short(v: str) -> str:
    if v.startswith("ga4gh:") and len(v) > 22 and "." in v:
        return f'<span title="{html.escape(v)}">{html.escape(v[: v.rindex(".") + 11])}…</span>'
    return html.escape(v)


def _scalar(v: object, linker: Linker) -> str:
    if isinstance(v, str):
        if ptr := _ptr_link(v, linker):
            return f"{ptr[0]}→ {_short(ptr[1])}</a>"
        if open_a := _id_link(v, linker):
            return f"{open_a}{html.escape(v)}</a>"
        return _short(v)
    return html.escape(json.dumps(v))


def compact_html(obj: object, linker: Linker, skip: frozenset[str] = frozenset()) -> str:
    """`value (attribute), ... - Type (type)`; nested objects are indented lists."""

    def node(o: object) -> str:
        if isinstance(o, list):
            return "<ul>" + "".join(f"<li>{node(x)}</li>" for x in o) + "</ul>"
        if not isinstance(o, dict):
            return _scalar(o, linker)
        flat: list[str] = []
        nested: list[tuple[str, object]] = []
        for k, v in o.items():
            if k == "type" or k in skip:
                continue
            if (
                isinstance(v, (dict, list))
                and v
                and not (isinstance(v, list) and all(isinstance(x, str) for x in v))
            ):
                nested.append((k, v))
            elif isinstance(v, list):
                flat.append(
                    ", ".join(_scalar(x, linker) for x in v)
                    + f' <span class="k">({html.escape(k)})</span>'
                )
            else:
                flat.append(f'{_scalar(v, linker)} <span class="k">({html.escape(k)})</span>')
        head = ", ".join(flat)
        if "type" in o:
            head += f' – <b>{html.escape(str(o["type"]))}</b> <span class="k">(type)</span>'
        sub = "".join(
            f'<li><span class="k">{html.escape(k)}:</span>{node(v)}</li>' for k, v in nested
        )
        return head + (f"<ul>{sub}</ul>" if sub else "")

    return f'<div class="compact">{node(obj)}</div>'


def window(
    obj: object,
    linker: Linker,
    label: str,
    counter: Counter,
    compact_skip: frozenset[str] = frozenset(),
) -> str:
    """A Compact | JSON switch in Material's tabbed markup (pure CSS).

    The page owns `counter`; input ids use an `__xw_` prefix so they cannot collide with the
    tab sets pymdownx.tabbed numbers itself. The HTML has no blank lines, so a Markdown HTML
    block does not end inside it.
    """
    n = counter.next()
    compact = compact_html(obj, linker, compact_skip)
    return (
        f'<div class="tabbed-set tabbed-alternate win" data-tabs="{n}:2">'
        f'<input checked id="__xw_{n}_1" name="__xw_{n}" type="radio">'
        f'<input id="__xw_{n}_2" name="__xw_{n}" type="radio">'
        f'<div class="tabbed-labels"><label for="__xw_{n}_1">Compact</label>'
        f'<label for="__xw_{n}_2">JSON</label><span class="where">{html.escape(label)}</span></div>'
        f'<div class="tabbed-content"><div class="tabbed-block">{compact}</div>'
        f'<div class="tabbed-block">{json_html(obj, linker)}</div></div></div>'
    )
