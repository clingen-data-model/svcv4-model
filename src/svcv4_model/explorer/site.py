"""The set of generated pages (spec §2.5); `build_all` writes what `pages_for` returns."""

from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
from itertools import islice
from pathlib import Path

from svcv4_model.explorer.build import GENERATED_HEADER, Context, load_block_sidecars
from svcv4_model.explorer.bundles import bundle_parents, load_bundles
from svcv4_model.explorer.links import Linker
from svcv4_model.explorer.pages.blocks import (
    block_names,
    render_block,
    render_blocks_index,
    resolve,
    usage,
)
from svcv4_model.explorer.pages.catalog import render_catalog
from svcv4_model.explorer.pages.code_facts import minted_page_codes
from svcv4_model.explorer.pages.code_page import render_code_page
from svcv4_model.explorer.pages.codes_index import render_codes_index
from svcv4_model.explorer.pages.map_page import render_map, render_map_data
from svcv4_model.explorer.pages.variant_page import render_variant_page, stub_children
from svcv4_model.explorer.render import Counter, window
from svcv4_model.explorer.tree import load_nodes

REPO = Path(__file__).resolve().parents[3]
PVS_DIR = "examples/practice-variant-set"
PVS_INDEX = "_generated/pvs-index.json"
#: Every path `build_all` produced on its last run; only these can be deleted on the next.
MANIFEST = "_generated/explorer-manifest.json"
#: Directories under the docs root that hold generated pages (and any hand-made extras).
GENERATED_DIRS = ("explore/codes", "explore/blocks")
#: Single generated files outside those directories.
MAP_PAGE = "explore/map.md"
MAP_DATA = "explore/map-data.json"
#: Tour sources under the repo root; each `<name>.md` is copied to `explore/<name>.md`.
TOURS_DIR = "explorer/tours"
#: Lines searched for `GENERATED_HEADER`, counted after any YAML front matter (`with_header`
#: puts it right there).
HEADER_LINES = 10
#: A tour line that holds only `{{ window: <slug> <pointer> }}`.
WINDOW_RE = re.compile(r"^\s*\{\{\s*window:\s*(?P<slug>\S+)\s+(?P<pointer>#\S.*?)\s*\}\}\s*$")
#: What a window directive renders when its bundle is not loaded.
NOT_PUBLISHED = "*Practice examples not yet published.*"


def pages_for(ctx: Context) -> dict[str, str]:
    """Every generated Markdown page, by path relative to the docs directory.

    Code pages, building-block pages, their indexes and the code map are always written. Variant
    pages and the catalog are written only when bundles are present; otherwise the tracked,
    hand-maintained practice-variant pages stay.
    """
    out = {
        f"explore/codes/{code}.md": render_code_page(code, ctx)
        for code in [*ctx.nodes.page_codes(), *minted_page_codes(ctx)]
    }
    out["explore/codes/index.md"] = render_codes_index(ctx)
    use = usage(ctx)
    for kind, names in block_names(ctx).items():
        for name in names:
            out[f"explore/blocks/{kind}/{name}.md"] = render_block(kind, name, ctx, use)
    out["explore/blocks/index.md"] = render_blocks_index(ctx, use)
    out[MAP_PAGE] = render_map(ctx)
    if ctx.published:
        for slug in sorted(ctx.bundles):
            out[f"{PVS_DIR}/{slug}.md"] = render_variant_page(slug, ctx)
        out[f"{PVS_DIR}/index.md"] = render_catalog(ctx)
    return out


def files_for(ctx: Context) -> dict[str, str]:
    """Every generated file, by path relative to the docs directory: the pages and the map's
    `map-data.json`, plus, when published, `pvs-index.json` and a copy of each `bundle.json`
    beside its variant page."""
    out = pages_for(ctx)
    out[MAP_DATA] = render_map_data(ctx)
    if ctx.published:
        out[PVS_INDEX] = json.dumps(ctx.index, indent=2, ensure_ascii=False) + "\n"
        assert ctx.bundles_root is not None
        for slug in sorted(ctx.bundles):
            out[f"{PVS_DIR}/{slug}.bundle.json"] = (
                ctx.bundles_root / slug / "bundle.json"
            ).read_text()
    return out


def with_header(text: str) -> str:
    """`text` with `GENERATED_HEADER` after its YAML front matter, or first when it has none."""
    if text.startswith("---\n"):
        end = text.find("\n---\n", 3)
        if end != -1:
            cut = end + len("\n---\n")
            return f"{text[:cut]}{GENERATED_HEADER}\n\n{text[cut:]}"
    return f"{GENERATED_HEADER}\n\n{text}"


def _tour_window(
    ctx: Context, tour: Path, site_rel: str, slug: str, pointer: str, counter: Counter
) -> str:
    """The Compact | JSON window for `pointer` in bundle `slug`; child lines are stubbed, as on
    the variant page. Record pointers link to the bundle's variant page."""
    if slug not in ctx.bundles:
        return NOT_PUBLISHED
    try:
        value = resolve(ctx.bundles[slug], pointer)
    except (KeyError, IndexError, ValueError, TypeError) as e:
        raise ValueError(
            f"{TOURS_DIR}/{tour.name}: window pointer {pointer!r} does not resolve in {slug}"
        ) from e
    linker = Linker(
        ctx.nodes,
        site_rel,
        bundle_parents(ctx.lines, slug),
        record_page=f"{site_rel}{PVS_DIR}/{slug}/",
    )
    if isinstance(value, dict):
        value = stub_children(value)
    return window(value, linker, f"{slug} {pointer}", counter)


def render_tour(tour: Path, ctx: Context) -> str:
    """A tour source with each `{{ window: <slug> <pointer> }}` line replaced by its window
    (spec §7.4); window ids are numbered per page."""
    site_rel = "../" if tour.name == "index.md" else "../../"  # served at explore/<name>/
    counter = Counter()
    out = []
    for line in tour.read_text().splitlines(keepends=True):
        m = WINDOW_RE.match(line.rstrip("\n"))
        if m is None:
            out.append(line)
            continue
        win = _tour_window(ctx, tour, site_rel, m["slug"], m["pointer"], counter)
        out.append(f"\n{win}\n\n")
    return "".join(out)


def tour_pages(repo_root: Path, ctx: Context) -> dict[str, str]:
    """The guided tours: each `explorer/tours/<name>.md` as `explore/<name>.md` (spec §7.4),
    with its window directives rendered from the bundles in `ctx`."""
    return {
        f"explore/{p.name}": with_header(render_tour(p, ctx))
        for p in sorted((repo_root / TOURS_DIR).glob("*.md"))
    }


class TrackedPageError(RuntimeError):
    """A published build would overwrite a hand-maintained page that git tracks."""


def _is_generated(path: Path) -> bool:
    with path.open(encoding="utf-8", errors="replace") as f:
        first = f.readline()
        if first == "---\n":  # skip the front matter, however long
            for line in f:
                if line == "---\n":
                    break
        elif GENERATED_HEADER in first:
            return True
        return any(GENERATED_HEADER in line for line in islice(f, HEADER_LINES))


def tracked_files(docs_dir: Path) -> set[Path]:
    """Files under `docs_dir/examples/` and `docs_dir/explore/` that git tracks; none outside a
    git work tree."""
    if not docs_dir.is_dir():
        return set()
    try:
        run = subprocess.run(
            ["git", "ls-files", "-z", "--", "examples", "explore"],
            cwd=docs_dir,
            capture_output=True,
            check=False,
        )
    except OSError:  # no git
        return set()
    if run.returncode != 0:  # not a git work tree
        return set()
    return {docs_dir / p for p in run.stdout.decode().split("\0") if p}


def _hand_maintained(path: Path, tracked: set[Path]) -> bool:
    return path in tracked and path.is_file() and not _is_generated(path)


def _previous_manifest(docs_dir: Path) -> list[str]:
    """The paths the last run produced; none when the manifest is missing or unreadable."""
    try:
        previous = json.loads((docs_dir / MANIFEST).read_text())
    except (OSError, ValueError):
        return []
    if not isinstance(previous, list) or not all(isinstance(p, str) for p in previous):
        return []
    return previous


def _deletable(rel: str) -> bool:
    """Whether a manifest path names a place `build_all` writes to."""
    parts = rel.split("/")
    if ".." in parts or rel.startswith("/"):
        return False
    return (
        rel in (PVS_INDEX, MAP_PAGE, MAP_DATA)
        or (len(parts) == 2 and parts[0] == "explore" and rel.endswith(".md"))  # tours
        or any(rel.startswith(f"{d}/") for d in GENERATED_DIRS)
        or (rel.startswith(f"{PVS_DIR}/") and len(parts) == 3)
    )


def _stale(docs_dir: Path, produced: set[str], tracked: set[Path]) -> list[Path]:
    """Files the last run produced and this one did not. A page must still carry
    `GENERATED_HEADER`; a hand-maintained file git tracks is never returned."""
    out = []
    for rel in _previous_manifest(docs_dir):
        path = docs_dir / rel
        if rel in produced or not _deletable(rel) or not path.is_file():
            continue
        if path.suffix == ".md" and not _is_generated(path):
            continue
        if _hand_maintained(path, tracked):
            continue
        out.append(path)
    return out


def _check_overwrites(docs_dir: Path, files: dict[str, str], tracked: set[Path]) -> None:
    clash = [rel for rel in files if _hand_maintained(docs_dir / rel, tracked)]
    if clash:
        more = f" (and {len(clash) - 1} more)" if len(clash) > 1 else ""
        raise TrackedPageError(
            f"{docs_dir / clash[0]}{more}: tracked hand-maintained page would be overwritten; "
            "remove it from git first (Task 18)"
        )


def _write_if_changed(path: Path, text: str) -> bool:
    """Write `text` atomically (temp file, then rename) unless the file already holds it."""
    if path.is_file() and path.read_text() == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as f:
            f.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise
    return True


def build_all(repo_root: Path, docs_dir: Path, tracked: set[Path] | None = None) -> list[Path]:
    """Generate the explorer into `docs_dir` and return the paths written (spec §2.5).

    Reads the bundles under `examples/practice-variant-set/` and the sidecars and tour sources
    under `explorer/` in `repo_root`. A file is written only when its content changed, so
    `mkdocs serve` does not loop. A file the last run produced (by the manifest) and this one
    did not is deleted, if it still carries the generated header. A git-tracked page under
    `docs/examples/` or `docs/explore/` without the header is never overwritten or deleted: a
    run that would overwrite one raises `TrackedPageError`. A tour whose output path is also a
    generated page (a tour named `map.md`, say) raises `ValueError`. `tracked` defaults to
    `tracked_files(docs_dir)`.
    """
    pvs_root = repo_root / PVS_DIR
    sidecars = {
        p.stem: p.read_text() for p in sorted((repo_root / "explorer" / "codes").glob("*.md"))
    }
    ctx = Context.create(
        load_nodes(),
        load_bundles(pvs_root),
        docs_dir,
        bundles_root=pvs_root,
        sidecars=sidecars,
        block_sidecars=load_block_sidecars(repo_root / "explorer"),
    )
    files = files_for(ctx)
    tours = tour_pages(repo_root, ctx)
    clash = sorted(set(tours) & set(files))
    if clash:
        raise ValueError(f"{', '.join(clash)}: a tour in {TOURS_DIR}/ has a generated page's name")
    files.update(tours)
    if tracked is None:
        tracked = tracked_files(docs_dir)
    _check_overwrites(docs_dir, files, tracked)
    stale = _stale(docs_dir, set(files), tracked)
    written = [
        docs_dir / rel for rel, text in files.items() if _write_if_changed(docs_dir / rel, text)
    ]
    for path in stale:
        path.unlink()
    for d in GENERATED_DIRS:  # drop directories the deletions emptied
        for sub in sorted((docs_dir / d).glob("**/"), reverse=True):
            if sub.is_dir() and not any(sub.iterdir()):
                sub.rmdir()
    manifest = json.dumps(sorted(files), indent=2) + "\n"
    if _write_if_changed(docs_dir / MANIFEST, manifest):
        written.append(docs_dir / MANIFEST)
    return written


def missing_prose(repo_root: Path = REPO) -> list[str]:
    """Page codes with no "what it means" sidecar, `explorer/codes/<CODE>.md` (Task 16)."""
    have = {p.stem for p in (repo_root / "explorer" / "codes").glob("*.md")}
    return [code for code in load_nodes().page_codes() if code not in have]


def missing_block_prose(repo_root: Path = REPO) -> list[str]:
    """Building blocks with no sidecar, as `<kind>/<name>` (Task 16b).

    Covers every block that gets a page: with the bundles under `repo_root`, if any.
    """
    ctx = Context.create(load_nodes(), load_bundles(repo_root / PVS_DIR), repo_root / "docs")
    have = load_block_sidecars(repo_root / "explorer")
    return [
        f"{kind}/{name}"
        for kind, names in block_names(ctx).items()
        for name in names
        if (kind, name) not in have
    ]
