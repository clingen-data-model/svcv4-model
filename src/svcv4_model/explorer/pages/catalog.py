"""The practice-variant catalog, `examples/practice-variant-set/index.md` (spec §6.4).

Written only when bundles are present. On the public branch the hand-maintained index stays.
"""

from __future__ import annotations

from svcv4_model.explorer.build import GENERATED_HEADER, Context
from svcv4_model.explorer.links import Linker
from svcv4_model.explorer.pages.code_facts import REL, code_link, md_cell
from svcv4_model.explorer.pages.variant_page import facts, score_text


def filter_script(input_id: str) -> str:
    """A script that hides the table rows whose text does not contain the filter box's text."""
    return f"""<script>
document.getElementById("{input_id}").addEventListener("input", (e) => {{
  const q = e.target.value.trim().toLowerCase();
  for (const row of document.querySelectorAll(".md-typeset table tbody tr")) {{
    row.hidden = q !== "" && !row.textContent.toLowerCase().includes(q);
  }}
}});
</script>"""


FILTER_SCRIPT = filter_script("pvs-filter")


def pfd_families(ctx: Context, slug: str) -> list[str]:
    """Codes of the PFD line's contributing children: scored, not marked not contributing."""
    lines = [r for r in ctx.lines if r.slug == slug]
    pfd = {r.anchor for r in lines if r.code == "PFD"}
    return [r.code for r in lines if r.parent_anchor in pfd and r.status == "scored"]


def render_catalog(ctx: Context) -> str:
    """The Markdown for `docs/examples/practice-variant-set/index.md`, one row per bundle."""
    linker = Linker(ctx.nodes, REL)  # code_link writes Markdown links, up to docs/
    out = [
        GENERATED_HEADER,
        "",
        "# Practice variant set",
        "",
        "One row per practice variant bundle. Each page shows the bundle's Statement, its evidence "
        "lines and the records they draw on. Type in the box to show only the rows that contain "
        "that text.",
        "",
        '<input id="pvs-filter" type="search" placeholder="Filter by gene, condition, class…" '
        'aria-label="Filter the practice variants">',
        "",
        "| Variant | Gene | Condition | MOI | Class | Score | PFD family |",
        "|---|---|---|---|---|---|---|",
    ]
    for slug in sorted(ctx.bundles):
        f = facts(ctx, slug)
        family = ", ".join(code_link(ctx, linker, c) for c in pfd_families(ctx, slug)) or "—"
        out.append(
            f"| [{md_cell(ctx.title(slug))}]({slug}.md)<br><small>`{slug}`</small> "
            f"| {md_cell(f.gene)} | {md_cell(f.condition)} | {md_cell(f.moi)} "
            f"| {md_cell(f.classification)} | {score_text(f.score)} | {family} |"
        )
    out += ["", FILTER_SCRIPT]
    return "\n".join(out) + "\n"
