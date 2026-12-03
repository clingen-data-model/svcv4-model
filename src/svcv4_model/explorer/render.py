"""Compact | JSON windows over a JSON object, as raw HTML for a Markdown page (spec §6.3)."""

from __future__ import annotations

import html
import json
import re

from svcv4_model.explorer.links import Linker, record_anchor

_ID_RE = re.compile(r'"((?:svcv4|[a-z0-9-]+-svcv4):[A-Z0-9_]+:[0-9.]+)"')
_PTR_RE = re.compile(r'"(#/(variants|concepts|evidence)/([^"/]+))(/[^"]*)?"')


class Counter:
    """Per-page tab-set counter, so window ids are deterministic and never global."""

    def __init__(self) -> None:
        self._n = 0

    def next(self) -> int:
        self._n += 1
        return self._n


def _id_link(sid: str, linker: Linker) -> str | None:
    href = linker.id_url(sid)
    return f'<a href="{html.escape(href)}" title="method code page">' if href else None


def json_html(obj: object, linker: Linker) -> str:
    """Pretty JSON in a code block; ids and record pointers wrapped in links, text unchanged."""
    text = html.escape(json.dumps(obj, indent=2, ensure_ascii=False), quote=False)

    def id_sub(m: re.Match) -> str:
        open_a = _id_link(html.unescape(m.group(1)), linker)
        inner = f'"{m.group(1)}"'
        return f"{open_a}{inner}</a>" if open_a else inner

    def ptr_sub(m: re.Match) -> str:
        key = html.unescape(m.group(3))
        return f'<a href="#{html.escape(record_anchor(key))}">"{m.group(1)}{m.group(4) or ""}"</a>'

    text = _ID_RE.sub(id_sub, text)
    text = _PTR_RE.sub(ptr_sub, text)
    return f'<div class="highlight"><pre><code class="language-json">{text}</code></pre></div>'


def _short(v: str) -> str:
    if v.startswith("ga4gh:") and len(v) > 22 and "." in v:
        return f'<span title="{html.escape(v)}">{html.escape(v[: v.rindex(".") + 11])}…</span>'
    return html.escape(v)


def _scalar(v: object, linker: Linker) -> str:
    if isinstance(v, str):
        if v.startswith("#/"):
            m = _PTR_RE.fullmatch(f'"{v}"')
            if m:
                anchor = html.escape(record_anchor(m.group(3)))
                return f'<a href="#{anchor}">→ {_short(m.group(3))}</a>'
        elif _ID_RE.fullmatch(f'"{v}"') and (open_a := _id_link(v, linker)):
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
                    ", ".join(_scalar(x, linker) for x in v) + f' <span class="k">({k})</span>'
                )
            else:
                flat.append(f'{_scalar(v, linker)} <span class="k">({k})</span>')
        head = ", ".join(flat)
        if "type" in o:
            head += f' – <b>{html.escape(str(o["type"]))}</b> <span class="k">(type)</span>'
        sub = "".join(f'<li><span class="k">{k}:</span>{node(v)}</li>' for k, v in nested)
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
