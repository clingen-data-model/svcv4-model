# ruff: noqa: E501
"""The artifact pages' chrome: head, styles and scripts, as the hand-built pages had them.

The Compact pane's styles are the doc site's (`docs/assets/stylesheets/explorer.css`, the
`.compact` rules), on the artifact's colour tokens, so the two-tier view reads the same in
light and dark.
"""

from __future__ import annotations

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
)

VARIANT_HEAD = (
    "<!doctype html>\n"
    '<html lang="en">\n'
    '<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    "<style>:root{padding-top:env(safe-area-inset-top,0px);"
    "padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}"
    "[hidden]{display:none!important}</style>\n"
    "<title>{title} Evidence Lines</title>\n"
    '<meta name="claude:viewport-fit-sides" content="cover">\n'
    + FONTS
    + '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:'
    "wght@400;500;600&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&"
    'family=IBM+Plex+Sans+Condensed:wght@500;600&display=swap">\n'
)

VARIANT_CSS = """<style>
/* Layout: a reference sheet. A sticky contents rail on wide screens, one reading column, and
   each JSON window a bordered instrument panel with its own Compact | JSON switch. */
:root {
  --bg: #f4f6f5;
  --panel: #ffffff;
  --ink: #1b2321;
  --muted: #5b6863;
  --rule: #d6dcd9;
  --accent: #1d6680;
  --type: #8a4a12;
  --hit: #fff2b8;
  --code-bg: #eef1f0;
  --f-display: "IBM Plex Sans Condensed", "Arial Narrow", system-ui, sans-serif;
  --f-body: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --f-mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #111615; --panel: #182020; --ink: #e2e8e5; --muted: #98a6a1; --rule: #2b3533;
    --accent: #6ec4e0; --type: #e3a868; --hit: #3d3818; --code-bg: #1f2827; color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #111615; --panel: #182020; --ink: #e2e8e5; --muted: #98a6a1; --rule: #2b3533;
  --accent: #6ec4e0; --type: #e3a868; --hit: #3d3818; --code-bg: #1f2827; color-scheme: dark;
}
* { box-sizing: border-box; }
html { scroll-padding-top: 72px; }
body {
  background: var(--bg); color: var(--ink); font: 15px/1.55 var(--f-body);
  padding-left: max(16px, env(safe-area-inset-left, 0px));
  padding-right: max(16px, env(safe-area-inset-right, 0px));
  padding-block: 0 64px;
}
a { color: var(--accent); text-decoration-thickness: 1px; text-underline-offset: 2px; }
a:focus-visible, button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.layout { display: grid; grid-template-columns: minmax(0, 1fr); gap: 40px; max-width: 1240px; margin: 0 auto; }
@media (min-width: 1100px) { .layout { grid-template-columns: 250px minmax(0, 1fr); } }
nav.rail { display: none; }
@media (min-width: 1100px) {
  nav.rail {
    display: block; position: sticky; top: calc(env(safe-area-inset-top, 0px) + 72px);
    align-self: start; max-height: calc(100vh - 96px); overflow-y: auto; padding-top: 8px;
    font-size: 13px;
  }
}
nav.rail ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 2px; }
nav.rail a { display: block; color: var(--muted); text-decoration: none; padding: 2px 0;
  overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
nav.rail a:hover { color: var(--ink); }
nav.rail .n2 a { color: var(--ink); font-weight: 500; margin-top: 8px; }
nav.rail .n3 a { padding-left: 12px; font-family: var(--f-mono); font-size: 12px; }
.label { font: 600 11px/1 var(--f-display); letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
main { min-width: 0; max-width: 860px; }
header.top {
  position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--bg);
  border-bottom: 1px solid var(--rule); display: flex; flex-wrap: wrap; gap: 8px 16px;
  align-items: center; justify-content: space-between; padding-block: 12px; margin-bottom: 8px;
}
header.top .doc { font: 600 15px/1.2 var(--f-display); letter-spacing: .01em; }
header.top .doc span { color: var(--muted); font-weight: 500; }
header.top .doc a.home { font: 500 13px/1.2 var(--f-body); text-decoration: none; margin-right: 12px; }
header.top .doc a.home:hover { text-decoration: underline; }
.all { display: flex; align-items: center; gap: 10px; }
h1 { font: 600 clamp(28px, 5vw, 40px)/1.1 var(--f-display); letter-spacing: -.01em; margin: 28px 0 12px; text-wrap: balance; }
h2 { font: 600 24px/1.2 var(--f-display); margin: 48px 0 10px; padding-top: 16px; border-top: 2px solid var(--ink); text-wrap: balance; }
h3 { font: 600 18px/1.3 var(--f-display); margin: 32px 0 8px; text-wrap: balance; }
h3.rid { font: 500 14px/1.4 var(--f-mono); overflow-wrap: anywhere; }
h2:target, h3:target { background: var(--hit); box-shadow: 0 0 0 6px var(--hit); border-radius: 2px; }
p, ul.prose { max-width: 68ch; }
p { margin: 0 0 12px; }
ul.prose { padding-left: 20px; display: grid; gap: 8px; margin: 0 0 16px; }
ul.prose { grid-template-columns: minmax(0, 1fr); }
ul.prose li { overflow-wrap: anywhere; }
code { font-family: var(--f-mono); font-size: .88em; background: var(--code-bg); padding: 1px 4px; border-radius: 3px; overflow-wrap: anywhere; }
.tablewrap { overflow-x: auto; margin: 12px 0 20px; border: 1px solid var(--rule); background: var(--panel); }
table { border-collapse: collapse; width: 100%; font-size: 13px; }
th, td { text-align: left; vertical-align: top; padding: 6px 10px; border-bottom: 1px solid var(--rule); }
th { font: 600 11px/1.3 var(--f-display); letter-spacing: .06em; text-transform: uppercase; color: var(--muted); background: var(--code-bg); }
td { font-variant-numeric: tabular-nums; }
td:first-child { font-family: var(--f-mono); font-size: 12px; white-space: nowrap; }
tbody tr:last-child td { border-bottom: 0; }
.win { margin: 12px 0 24px; border: 1px solid var(--rule); background: var(--panel); border-radius: 4px; min-width: 0; }
.bar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px;
  padding: 6px 8px 6px 12px; border-bottom: 1px solid var(--rule); background: var(--code-bg); border-radius: 4px 4px 0 0; }
.bar .where { background: none; padding: 0; color: var(--muted); font-size: 12px; min-width: 0; overflow-wrap: anywhere; }
.seg { display: inline-flex; border: 1px solid var(--rule); border-radius: 3px; overflow: hidden; flex: none; }
.seg button { font: 500 12px/1 var(--f-body); padding: 6px 12px; border: 0; background: var(--panel); color: var(--muted); cursor: pointer; }
.seg button + button { border-left: 1px solid var(--rule); }
.seg button[aria-pressed="true"] { background: var(--ink); color: var(--panel); }
.pane { margin: 0; padding: 12px 14px; overflow-x: auto; }
pre.pane { font: 12.5px/1.5 var(--f-mono); max-height: 640px; overflow: auto; }
pre.pane code { background: none; padding: 0; font-size: inherit; overflow-wrap: normal; }
pre .jk { color: var(--type); }
pre .jcm { color: var(--muted); }
pre a.jc { color: var(--accent); }
/* The Compact pane: the doc site's two-tier view. Tier-1 rows, and a <details> fold on each
   node with the technical fields (docs/assets/stylesheets/explorer.css). */
.pane.compact { max-height: 640px; overflow: auto; padding: 8px 14px 10px; font: 14px/1.5 var(--f-body); overflow-wrap: anywhere; }
.compact ul { margin: 0 0 0 18px; padding: 0; list-style: none; }
.compact > ul { margin-left: 0; }
.compact ul li { margin: 1px 0; }
.compact .k, .compact .m { color: var(--muted); }
.compact .b { font-weight: 600; }
.compact .c { font-family: var(--f-mono); font-size: .92em; }
.compact .t { display: inline-block; margin-right: 4px; padding: 0 6px; border: 1px solid color-mix(in srgb, var(--muted) 45%, transparent);
  border-radius: 3px; font-size: 11px; font-weight: 600; line-height: 1.5; color: var(--muted); vertical-align: 1px; }
.compact details { display: block; margin: 1px 0 2px; padding: 0; border: 0; background: none; color: inherit; font-size: inherit; }
.compact summary { display: inline-block; margin: 0; padding: 0 0 0 16px; color: var(--muted); font-weight: 400;
  cursor: pointer; position: relative; list-style: none; }
.compact summary::-webkit-details-marker { display: none; }
.compact summary::before { content: "▸"; position: absolute; top: 0; left: 0; }
.compact details[open] > summary::before { content: "▾"; }
.compact summary:hover { color: var(--ink); }
.compact summary:focus-visible { outline: 2px solid var(--accent); outline-offset: 1px; }
.compact details > ul { margin: 2px 0 4px 4px; padding-left: 11px; border-left: 2px solid var(--rule); }
.cut { text-decoration: underline dotted var(--muted); text-underline-offset: 3px; cursor: help; }
a .cut { cursor: pointer; text-decoration: none; }
.lede { font-size: 17px; max-width: 64ch; }
@media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth; } }
</style>
"""

VARIANT_HEADER = """<header class="top">
  <div class="doc"><a class="home" href="index.html">← All practice variants</a>SVCv4 practice variant <span>· {title}</span></div>
  <div class="all"><span class="label" id="all-label">All windows</span>
    <div class="seg" role="group" aria-labelledby="all-label">
      <button type="button" id="all-compact" data-all="compact">Compact</button><button type="button" id="all-json" data-all="json">JSON</button>
    </div>
  </div>
</header>
"""

VARIANT_SCRIPT = """<script>
(function () {
  var KEY = "pv-views:{key}";
  var saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { saved = {}; }
  function store() { try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {} }
  function show(win, v) {
    win.dataset.view = v;
    win.querySelector(".pane.compact").hidden = v !== "compact";
    win.querySelector(".pane.json").hidden = v !== "json";
    win.querySelectorAll(".bar .seg button").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.dataset.v === v));
    });
  }
  var wins = Array.prototype.slice.call(document.querySelectorAll(".win"));
  wins.forEach(function (w) {
    if (saved[w.id]) show(w, saved[w.id]);
    w.querySelector(".bar .seg").addEventListener("click", function (e) {
      var b = e.target.closest("button"); if (!b) return;
      show(w, b.dataset.v); saved[w.id] = b.dataset.v; store();
    });
  });
  document.querySelector(".all .seg").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    wins.forEach(function (w) { show(w, b.dataset.all); saved[w.id] = b.dataset.all; });
    store();
  });
})();
</script>"""

INDEX_HEAD = (
    "<title>SVCv4 Practice Variants</title>\n"
    '<meta name="claude:viewport-fit-sides" content="cover">\n'
    + FONTS
    + '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:'
    "wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&"
    'family=IBM+Plex+Sans+Condensed:wght@500;600&display=swap">\n'
)

INDEX_CSS = """<style>
/* Layout: the variant pages' reference-sheet look. One register table of every PVS entry, with
   a filter bar; built rows carry their class and total and open their page. */
:root {
  --bg: #f4f6f5; --panel: #ffffff; --ink: #1b2321; --muted: #5b6863; --rule: #d6dcd9;
  --accent: #1d6680; --code-bg: #eef1f0;
  --path: #9d2a2a; --lpath: #b5651d; --vus: #6b6f2a; --lben: #2f6f8f; --ben: #1f4f8f;
  --f-display: "IBM Plex Sans Condensed", "Arial Narrow", system-ui, sans-serif;
  --f-body: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --f-mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #111615; --panel: #182020; --ink: #e2e8e5; --muted: #98a6a1; --rule: #2b3533;
    --accent: #6ec4e0; --code-bg: #1f2827; --path: #ef8a8a; --lpath: #e7a868; --vus: #c9cc7a; --lben: #7cc0de; --ben: #9db8f0;
    color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #111615; --panel: #182020; --ink: #e2e8e5; --muted: #98a6a1; --rule: #2b3533;
  --accent: #6ec4e0; --code-bg: #1f2827; --path: #ef8a8a; --lpath: #e7a868; --vus: #c9cc7a; --lben: #7cc0de; --ben: #9db8f0;
  color-scheme: dark;
}
* { box-sizing: border-box; }
body {
  background: var(--bg); color: var(--ink); font: 15px/1.55 var(--f-body);
  padding-left: max(16px, env(safe-area-inset-left, 0px));
  padding-right: max(16px, env(safe-area-inset-right, 0px));
  padding-block: 0 64px;
}
main { max-width: 1180px; margin: 0 auto; }
a { color: var(--accent); }
a:focus-visible, button:focus-visible, input:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.label { font: 600 11px/1 var(--f-display); letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
h1 { font: 600 clamp(28px, 5vw, 40px)/1.1 var(--f-display); margin: 32px 0 10px; text-wrap: balance; }
.lede { max-width: 68ch; margin: 0 0 24px; }
.bar { display: flex; flex-wrap: wrap; gap: 10px 16px; align-items: center; justify-content: space-between;
  position: sticky; top: env(safe-area-inset-top, 0px); z-index: 2; background: var(--bg);
  padding-block: 10px; border-bottom: 1px solid var(--rule); }
.bar .count { font: 500 13px/1 var(--f-body); color: var(--muted); font-variant-numeric: tabular-nums; }
.bar .count b { color: var(--ink); }
.ctl { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
input[type=search] { font: 14px/1.2 var(--f-body); padding: 7px 10px; border: 1px solid var(--rule);
  border-radius: 3px; background: var(--panel); color: var(--ink); width: min(280px, 100%); }
.seg { display: inline-flex; border: 1px solid var(--rule); border-radius: 3px; overflow: hidden; }
.seg button { font: 500 12px/1 var(--f-body); padding: 8px 12px; border: 0; background: var(--panel); color: var(--muted); cursor: pointer; }
.seg button + button { border-left: 1px solid var(--rule); }
.seg button[aria-pressed="true"] { background: var(--ink); color: var(--panel); }
.tablewrap { overflow-x: auto; margin-top: 16px; border: 1px solid var(--rule); background: var(--panel); border-radius: 4px; }
table { border-collapse: collapse; width: 100%; font-size: 13px; }
th, td { text-align: left; vertical-align: top; padding: 8px 10px; border-bottom: 1px solid var(--rule); }
th { font: 600 11px/1.3 var(--f-display); letter-spacing: .06em; text-transform: uppercase; color: var(--muted); background: var(--code-bg); white-space: nowrap; }
tbody tr:last-child td { border-bottom: 0; }
tr[data-built="0"] td { color: var(--muted); }
tr[data-built="0"] td.gene { color: var(--ink); }
td.tab { font: 500 12px/1.5 var(--f-mono); white-space: nowrap; }
td.gene { font-weight: 600; white-space: nowrap; }
td.var { font: 12px/1.5 var(--f-mono); overflow-wrap: anywhere; min-width: 14ch; }
td.moi { white-space: nowrap; }
.code { font: 11px/1 var(--f-mono); color: var(--muted); white-space: nowrap; }
td.status { white-space: nowrap; }
a.open { display: inline-flex; gap: 8px; align-items: baseline; text-decoration: none; font-weight: 600; }
a.open:hover .cls { text-decoration: underline; }
.cls.pathogenic { color: var(--path); }
.cls.likely-pathogenic { color: var(--lpath); }
.cls.vus-high, .cls.vus-mid, .cls.vus-low { color: var(--vus); }
.cls.likely-benign { color: var(--lben); }
.cls.benign { color: var(--ben); }
.pts { font: 500 12px/1 var(--f-mono); color: var(--ink); font-variant-numeric: tabular-nums; }
.todo { font: 500 12px/1 var(--f-body); color: var(--muted); }
td.detail { font-size: 12px; color: var(--muted); min-width: 22ch; }
td.detail .src { font-size: 11px; }
tr.hit td { background: color-mix(in srgb, var(--accent) 6%, transparent); }
.empty { padding: 16px; color: var(--muted); }
footer { margin-top: 20px; font-size: 13px; color: var(--muted); max-width: 68ch; }
</style>
"""

INDEX_INTRO = """<h1>SVCv4 Practice Variants</h1>
<p class="lede">Every entry of the Practice Variant Set, with a page for each one encoded so far. A page
holds the variant's evidence-line tree to the leaves, with each JSON window switchable between a compact
reading and the full JSON. Variants are added one at a time; each page's open questions say where it
bears on decisions made on earlier pages.</p>
<p class="lede">Each entry's source is its tab in the
<a href="{sheet}"
target="_blank" rel="noopener">Practice Variant Set spreadsheet</a> (Google Sheets); the id at the start of each row opens that entry's tab.</p>
"""

INDEX_BAR = """<div class="bar">
  <div class="count"><b>{built}</b> of {total} built · <span id="shown">{total}</span> shown</div>
  <div class="ctl">
    <label class="label" for="q">Find</label>
    <input id="q" type="search" placeholder="Gene, variant, MDE or MONDO id" autocomplete="off">
    <div class="seg" role="group" aria-label="Show">
      <button type="button" data-f="all" aria-pressed="true">All</button><button type="button" data-f="built" aria-pressed="false">Built</button>
    </div>
  </div>
</div>
"""

INDEX_TABLE_HEAD = (
    '<div class="tablewrap">\n<table>\n'
    "<thead><tr><th>Tab</th><th>Gene</th><th>Variant</th><th>MDE</th><th>MOI</th>"
    "<th>Result</th><th>Breakdown</th></tr></thead>\n"
    '<tbody id="rows">\n'
)

INDEX_TABLE_FOOT = """</tbody>
</table>
<p class="empty" id="none" hidden>No entry matches. Clear the search to see all of them.</p>
</div>
<footer>Gene, variant, MDE and MOI are as the Practice Variant Set tabs give them. Results are the
scores the SVCv4 supplements work out, recomputed and checked when each page is built.</footer>
</main>
"""

INDEX_SCRIPT = """<script>
(function () {
  var q = document.getElementById("q"), rows = [].slice.call(document.querySelectorAll("#rows tr"));
  var shown = document.getElementById("shown"), none = document.getElementById("none");
  var filter = "all";
  try { filter = localStorage.getItem("pv-index-filter") || "all"; } catch (e) {}
  function apply() {
    var t = q.value.trim().toLowerCase(), n = 0;
    rows.forEach(function (r) {
      var ok = (filter === "all" || r.dataset.built === "1") && (!t || r.dataset.q.indexOf(t) >= 0);
      r.hidden = !ok; if (ok) n++;
    });
    shown.textContent = n; none.hidden = n > 0;
    document.querySelectorAll(".seg button").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.dataset.f === filter));
    });
  }
  q.addEventListener("input", apply);
  document.querySelector(".seg").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    filter = b.dataset.f; try { localStorage.setItem("pv-index-filter", filter); } catch (e2) {}
    apply();
  });
  apply();
})();
</script>
"""
