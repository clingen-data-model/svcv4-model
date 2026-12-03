# Docsite Explorer Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the docs-site explorer: code pages with cell rows and two-way line links, a
building-blocks catalog, an interactive map, generated practice-variant bundle pages, Start here
and Foundations sections, and the new nav. All of it is generated from the registry tree and the
practice-variant bundles.

**Architecture:** A generator package, `src/svcv4_model/explorer/`, is run by an MkDocs hook on
every build. It reads `docs/_generated/explorer-tree.json` (the committed registry tree) and any
`examples/practice-variant-set/*/bundle.json` files, and writes pages into gitignored paths under
`docs/`. The public branch `docs/explorer-design` has the code and no bundles. The local embargo
branch `local/explorer-bundles` adds only the bundles, notes and tours, so both branches build
with the same code.

**Tech Stack:** Python 3.12+, MkDocs 1.6 + Material (pymdownx tabbed, attr_list, md_in_html),
pytest, ruff, jsonschema + referencing, vanilla JS for the map.

**Spec:** `docs/superpowers/specs/2026-12-02-docsite-explorer-design.md`. Section numbers below
(§n) refer to it.

---

## Ground rules for every task

- **Two worktrees.**
  - Public: `/Users/lbabb/Development/svcv4-model/.claude/worktrees/agent-af557f134588ad234`
    (branch `docs/explorer-design`). All code, tests and hand-written public pages go here.
  - Local: `/Users/lbabb/Development/svcv4-model.worktrees/explorer-bundles` (branch
    `local/explorer-bundles`, never pushed; a pre-push hook refuses it). It holds the 32
    `bundle.json` / `notes.md` files, `scripts/recover_pvs_bundles.py`,
    `scripts/validate_bundles.py`, and the prototype `scripts/_sample_explorer_pages.py`, which is
    the reference implementation for chunks 1–2.
- **Embargo.** Never copy a `bundle.json`, `notes.md`, a score, a class or a SM-derived call into
  the public worktree. Never read `source-material/`. Tests use the synthetic fixture from Task 2,
  never PVS data.
- **Commands** run from the public worktree root unless a step says otherwise. Use
  `uv run --quiet …`. If `uv` warns that `VIRTUAL_ENV` does not match, that is harmless.
- **Commits** end with the line
  `Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>`.
- **Style:** match the repo (ruff config in `pyproject.toml`; module docstrings; type hints).
  Docs prose is plain and understated, with no marketing adjectives.

## File structure

```
src/svcv4_model/explorer/
  __init__.py          public API: build_all()
  tree.py              Nodes: the registry tree + cell / hidden / page-host rules
  bundles.py           load bundles; LineRef index; pvs-index.json; notes; titles
  links.py             Linker: code -> URL / Markdown link; pointer -> anchor
  render.py            Compact | JSON windows (HTML)
  pages/
    __init__.py
    code_page.py       one code page (§3.2) incl. Cells and In practice
    codes_index.py     explore/codes/index.md (A–Z lookup, §3.4)
    variant_page.py    one bundle page (§6)
    catalog.py         examples/practice-variant-set/index.md (§6.4)
    blocks.py          building-block pages + index (§4)
    map_page.py        explore/map.md + explore/map-data.json (§5)
  build.py             Context; build_all(); write-if-changed
hooks/explorer.py      MkDocs on_pre_build -> build_all()
explorer/codes/<CODE>.md   hand-written "what it means" sidecars (Task 16)
explorer/tours/tour.md, tour-pfd.md   tour sources; build_all renders them to docs/explore/ (Task 19)
docs/assets/javascripts/explorer-map.js
docs/assets/stylesheets/explorer.css
schemas/vendor/gks/{gkm-core,va-spec,vrs,cat-vrs}/json/*   pinned GKS 1.1.0 schemas
tests/fixtures/explorer/tiny/bundle.json, notes.md          synthetic bundle (no PVS data)
tests/explorer/test_*.py
```

Gitignored generated outputs (Task 9): `docs/explore/codes/`, `docs/explore/blocks/`,
`docs/explore/map.md`, `docs/explore/map-data.json`, `docs/explore/tour.md`,
`docs/explore/tour-pfd.md`, `docs/_generated/pvs-index.json`,
`docs/examples/practice-variant-set/*.md`, `docs/examples/practice-variant-set/*.bundle.json`.

---

## Chunk 1: Generator core

### Task 1: Package skeleton and the tree model

**Files:**
- Create: `src/svcv4_model/explorer/__init__.py`, `src/svcv4_model/explorer/tree.py`
- Test: `tests/explorer/__init__.py`, `tests/explorer/test_tree.py`

Rules (§3.1, §12):
- A **cell** is a provisional node with `HOD` among its ancestors. There are 53 today.
- `PFD_ROUTER` is **hidden**. Its children are re-parented to `PFD` for display, and it has no
  page.
- The **page host** of a code is the code itself, or for a cell, the nearest ancestor that is
  not a cell.
- **Page codes** = every node that is neither hidden nor a cell. That is 107 − 53 − 1 = **53**.
  (The spec says 54 because it counted `PFD_ROUTER`. Fix the spec's number in Task 19.)

- [ ] **Step 1: Write the failing tests**

```python
# tests/explorer/test_tree.py
from svcv4_model.explorer.tree import Nodes, load_nodes


def test_counts():
    n = load_nodes()
    assert len(n.all_codes()) == 107
    assert len([c for c in n.all_codes() if n.is_cell(c)]) == 53
    assert len(n.page_codes()) == 53
    assert "PFD_ROUTER" not in n.page_codes()


def test_cell_host_and_ancestry():
    n = load_nodes()
    assert n.is_cell("CLN_AFF_MONO_SPEC_THOR")
    assert n.page_host("CLN_AFF_MONO_SPEC_THOR") == "CLN_AFF"
    assert n.page_host("CLN_AFF") == "CLN_AFF"
    assert not n.is_cell("NUL_PRD_FXN")  # PFD combination cap: own page
    assert n.ancestors("MIS") == ["SVCV4", "PFD", "MIS"]  # PFD_ROUTER hidden
    assert n.parent("MIS") == "PFD"
    assert "MIS" in n.children("PFD")


def test_unknown_code_hosted_by_bundle_parent():
    n = load_nodes()
    # a page-minted code beneath a leaf/cell is a row on that leaf's page
    assert n.page_host("NUL_INF_PLP", bundle_parent="NUL_INF") == "NUL_INF"
    assert not n.in_registry("NUL_INF_PLP")
```

- [ ] **Step 2: Run them; they fail** — `uv run --quiet pytest tests/explorer/test_tree.py -q`
  fails with `ModuleNotFoundError: svcv4_model.explorer`.

- [ ] **Step 3: Implement `tree.py`**

```python
"""The registry code tree, as the explorer sees it (spec §3.1, §12)."""

from __future__ import annotations

import json
from pathlib import Path

TREE_PATH = Path(__file__).resolve().parents[3] / "docs" / "_generated" / "explorer-tree.json"
HIDDEN = frozenset({"PFD_ROUTER"})


class Nodes:
    def __init__(self, tree: dict) -> None:
        self._node: dict[str, dict] = {}
        self._parent: dict[str, str | None] = {}
        self._kids: dict[str, list[str]] = {}
        self._walk(tree["tree"], None)

    def _walk(self, node: dict, parent: str | None) -> None:
        code = node["code"]
        self._node[code] = node
        shown_parent = parent
        while shown_parent in HIDDEN:
            shown_parent = self._parent[shown_parent]
        self._parent[code] = shown_parent
        self._kids.setdefault(code, [])
        if shown_parent is not None and code not in HIDDEN:
            self._kids[shown_parent].append(code)
        for child in node.get("children", []):
            self._walk(child, code)

    def all_codes(self) -> list[str]:
        return list(self._node)

    def node(self, code: str) -> dict:
        return self._node[code]

    def in_registry(self, code: str) -> bool:
        return code in self._node

    def parent(self, code: str) -> str | None:
        return self._parent.get(code)

    def children(self, code: str) -> list[str]:
        return list(self._kids.get(code, []))

    def ancestors(self, code: str) -> list[str]:
        out: list[str] = []
        c: str | None = code
        while c is not None:
            out.append(c)
            c = self._parent.get(c)
        return out[::-1]

    def is_cell(self, code: str) -> bool:
        return (
            code in self._node
            and bool(self._node[code].get("provisional"))
            and "HOD" in self.ancestors(code)[:-1]
        )

    def page_host(self, code: str, bundle_parent: str | None = None) -> str:
        if code not in self._node:
            # page-minted: a row beneath a registry leaf or a cell, else its own page
            if bundle_parent in self._node and (
                self._node[bundle_parent]["kind"] == "leaf" or self.is_cell(bundle_parent)
            ):
                return self.page_host(bundle_parent)
            return code
        c = code
        while self.is_cell(c):
            c = self._parent[c]
        return c

    def page_codes(self) -> list[str]:
        return [c for c in self._node if c not in HIDDEN and not self.is_cell(c)]


def load_nodes(path: Path = TREE_PATH) -> Nodes:
    return Nodes(json.loads(path.read_text()))
```

  Check first that `NUL_INF` is `kind == "leaf"` in `explorer-tree.json`:
  `grep -n '"code": "NUL_INF"' -A12 docs/_generated/explorer-tree.json`. If it is combining,
  change the test to a page-minted code whose bundle parent is a leaf.

- [ ] **Step 4: Run the tests; they pass.** `__init__.py` holds only a docstring for now.
- [ ] **Step 5: Commit** — `feat(explorer): registry tree model with cell and hidden rules`.

### Task 2: Synthetic fixture bundle

**Files:**
- Create: `tests/fixtures/explorer/tiny/bundle.json`, `tests/fixtures/explorer/tiny/notes.md`

This is a small, invented bundle (no PVS data) in the 0.1.0 shape (§2.2). It is used by every
generator test. Its content must be exactly the following.

- `bundleFormat` `"0.1.0"`.
- `variants`: one VRS `Allele`, key and id `ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST`,
  `name` `"NC_000001.11:g.1000A>G"`. Copy the field shape from any recovered bundle's VBC in the
  local worktree, but use only these invented values.
- `concepts`: `HGNC:0001` (conceptType Gene, name `TESTG`), `MONDO:0000001` (Disease, name
  `test disease`), `HP:0000006` (MOI, name `Autosomal dominant inheritance`), `NM_000001.1`
  (Transcript).
- `evidence`:
  - `svcv4.record:TINY.proband-1`, type `CaseObservation`;
  - `svcv4.record:TINY.gnomad`, type `CohortAlleleFrequencyStudyResult`;
  - `svcv4.record:TESTG-test.epidemiology`, type `DataItem`, name `epidemiologyRecord`.
- `classification`: `svcv4.classification:TINY`, a `Statement` with score `7.0`, classification
  code `likely_pathogenic`, `specifiedBy` `svcv4:SVCV4:4.0`, and this line tree:
  - `HOD` (sum_with_cap, 1.0)
    - `POP` (sum_with_cap, 0.0) → `POP_FRQ` (range_lookup, 0.0): DataItems `alleleFrequency`,
      `daft`
    - `CLN` (sum_with_cap, 1.0) → `CLN_AFF` (sum_with_cap, 1.0) → `CLN_AFF_MONO_SPEC_THOR`
      (count_times_points, 1.0): DataItem `affectedCaseObservation`
      `{case: "#/evidence/svcv4.record:TINY.proband-1", phenotypeSpecificity: "SPECIFIC",
      testingExtent: "THOROUGH", sourceRecords: [...]}`
    - `LOC` (sum_with_cap, 0.0) → `LOC_PHE` with `evidenceOutcome` ND, no score
  - `PFD` (select_one, 6.0) → `NUL` (sum_with_cap, 6.0, extension `svcv4Contributing` true) →
    `NUL_PRD_FXN` (sum_with_cap, 6.0) → `NUL_PRD` (product, 6.0) → `NUL_PRD_INIT`
    (value_by_path, 6.0) and `NUL_PRD_EXON_REL` (category_multiplier, 1.0); plus `NUL_INF`
    (sum_with_cap, 0.0) → `NUL_INF_PLP` (classify_and_combine, 0.0). `NUL_INF_PLP` is
    page-minted.

  Every line has `type`, `specifiedBy {type, id, name, description, methodType}`,
  `directionOfEvidenceProvided`, a score (or `evidenceOutcome` when ND), and `hasEvidenceItems`.
  The Statement's `proposition` points to the concepts and variant by JSON Pointer.
- `notes.md`: `# TINY TESTG c.1A>G` plus one paragraph, then `## HOD: human observational
  data {#l-HOD}` with one sentence, and `## Open questions {#s-open-questions}` with one bullet.

- [ ] **Step 1: Write both files.**
- [ ] **Step 2: Validate the fixture with the local validator.** Copy the fixture into a temp
  folder laid out as `<tmp>/examples/practice-variant-set/tiny/bundle.json` and run
  `scripts/validate_bundles.py` from the local worktree against it. The simplest way is
  `PVS` pointed at that folder: add a `--root` option to `validate_bundles.py` in the local
  worktree first. Expected: `tiny: ok`.
- [ ] **Step 3: Commit (public)** — `test(explorer): synthetic tiny bundle fixture`.

### Task 3: Bundle loader, line index, pvs-index

**Files:**
- Create: `src/svcv4_model/explorer/bundles.py`
- Test: `tests/explorer/test_bundles.py`

Port the line walk and anchors from `_walk_lines` in the prototype. Line anchors are
`line-<code path joined by '.'>`, with `-2`, `-3`… added for a repeat under the same parent
(§3.4). Status is `ND`/`NA` from `evidenceOutcome`, `not contributing` from extension
`svcv4Contributing: false`, else `scored`.

```python
@dataclass(frozen=True)
class LineRef:
    slug: str
    code: str
    id: str               # specifiedBy.id
    anchor: str
    pointer: str          # JSON Pointer from the bundle root
    parent_code: str | None
    parent_anchor: str | None
    status: str           # scored | ND | NA | not contributing
    score: float | None
    n_child_lines: int
    data_items: tuple[dict, ...]
    line: dict            # the raw line (or Statement)

def load_bundles(root: Path) -> dict[str, dict]: ...      # slug -> bundle; [] if none
def index_lines(bundles: dict[str, dict]) -> list[LineRef]: ...
def build_index(bundles, lines) -> dict: ...             # pvs-index.json (§2.4)
def notes_sections(path: Path) -> dict[str, str]: ...    # heading id -> markdown; "_intro"
def title_of(notes_path: Path) -> str: ...               # first "# " line
```

`build_index` returns `{"bundleFormat": "0.1.0", "lines": {code: [...]}, "dataItems": {name:
[{slug, pointer, lineCode, fields: [...]}]}, "records": {type: [{slug, key}]}, "concepts": {type:
[{slug, key}]}}`. Record type = `type`, or `name` when `type == "DataItem"`. Concept type =
`conceptType`, else `"MappableConcept"` (§12, Q6).

- [ ] **Step 1: Write the failing tests** against the fixture:
  - `index_lines` gives the anchors `line-SVCV4`, `line-SVCV4.HOD.CLN.CLN_AFF` and
    `line-SVCV4.HOD.CLN.CLN_AFF.CLN_AFF_MONO_SPEC_THOR`;
  - the `LOC_PHE` line's status is `ND` and its score is `None`;
  - `NUL`'s status is `scored`;
  - a bundle with two sibling lines of the same code gives anchors ending `-2` (build that bundle
    in the test by deep-copying the fixture and duplicating the cell line);
  - `build_index(...)["dataItems"]["affectedCaseObservation"][0]["fields"]` includes
    `phenotypeSpecificity`;
  - `records` has a key `epidemiologyRecord`;
  - `load_bundles` on an empty folder returns `{}`.
- [ ] **Step 2: Run them; they fail.**
- [ ] **Step 3: Implement** (port from the prototype: `_walk_lines`, `status_of`,
  `notes_sections`, `title_of`).
- [ ] **Step 4: Run them; they pass.** Then run the line index over the 32 real bundles from the
  local worktree, without committing anything:
  `uv run --quiet python -c "from pathlib import Path; from svcv4_model.explorer.bundles import *; b=load_bundles(Path('/Users/lbabb/Development/svcv4-model.worktrees/explorer-bundles/examples/practice-variant-set')); print(len(index_lines(b)))"`
  Expected: an integer above 900, and no exception.
- [ ] **Step 5: Commit** — `feat(explorer): bundle loader, line index and pvs-index`.

### Task 4: Links and the Compact | JSON window

**Files:**
- Create: `src/svcv4_model/explorer/links.py`, `src/svcv4_model/explorer/render.py`
- Test: `tests/explorer/test_render.py`

`Linker(nodes, site_rel: str)` is built per page. `site_rel` is the relative URL from the page to
the site root, e.g. `"../../../"` for `explore/codes/CLN_AFF/`.
- `code_url(code, bundle_parent=None)` → `"{site_rel}explore/codes/<HOST>/"`, plus `#<CODE>` when
  the code is a row on its host page.
- `code_md(code, from_docs_rel, bundle_parent=None)` → a Markdown link to
  `explore/codes/<HOST>.md#<CODE>`.
- `record_anchor(key)` = `"r-" + re.sub(r"[^A-Za-z0-9._-]", "-", key)`.

`render.window(obj, linker, label) -> str`: port `window`, `json_html` and `compact_html` from the
prototype. Each `specifiedBy.id` string links via `linker.code_url`. Each `#/variants|concepts|
evidence/<key>…` pointer links to `#` + `record_anchor(key)`. The tab-set counter must be
**per page**: pass a `Counter` object, not a module global, so output is deterministic.

- [ ] **Step 1: Failing tests:**
  - a window over the fixture's `CLN_AFF_MONO_SPEC_THOR` line contains
    `href="../../../explore/codes/CLN_AFF/#CLN_AFF_MONO_SPEC_THOR"`;
  - it contains `href="#r-svcv4.record-TINY.proband-1"`;
  - the JSON pane text, with the tags stripped and unescaped, parses back to the original object;
  - two windows on one page get distinct `__tabbed_N` ids, and re-rendering gives identical
    output.
- [ ] **Step 2: Run; fail.** **Step 3: Implement.** **Step 4: Run; pass.**
- [ ] **Step 5: Commit** — `feat(explorer): linker and Compact | JSON windows`.

---

## Chunk 2: Pages, hook, map

### Task 5: Code page

**Files:** Create `src/svcv4_model/explorer/pages/__init__.py`,
`src/svcv4_model/explorer/pages/code_page.py`; Test `tests/explorer/test_code_page.py`.

`render_code_page(code: str, ctx: Context) -> str` implements §3.2. `Context` is defined in Task 8;
write a minimal dataclass for it now in `build.py`, holding `nodes`, `bundles`, `lines`, `index`,
`sidecars: dict[str, str]`, `descriptions: dict[str, str]` and `published: bool`
(published = bundles present).

The page has these sections, in order:
1. Front matter `search: {boost: 2}`.
2. `# \`CODE\` — label`, then the line
   `**Method id:** \`svcv4:CODE:4.0\` · leaf|combining · pattern \`…\` · N lines in M practice variants`.
   Leave out the counts when not published.
3. Breadcrumb of linked ancestors.
4. Markers as admonitions: *No practice example yet*, *Not in registry*, *Provisional*.
5. **What it means:** the sidecar, else the one-line description.
6. **Where it sits:** parent, siblings and children, all linked.
7. **Line shape:** a JSON skeleton. A combining code holds child lines; a leaf code holds
   DataItems, or holds cell lines when it has cells.
8. **Children** (combining codes only).
9. **Data items** (leaf codes): the paths from the registry (Task 12), grouped by DataItem
   structure and linked to the building-block page, then "fields seen in practice" when
   published.
10. **Cells**: one anchored row per cell beneath this leaf, plus page-minted rows.
11. **Records it draws on.**
12. **Specification:** ruleset id, both `methodType` names, and derived overrides.
13. **Outcomes without a score.**
14. **In practice**: one row per line (§3.4), or *Practice examples not yet published*.
15. **Rules as documented:** a link to `reference/rules/<family>.md` for POP / CLN / LOC.

Port the formatting from the prototype's `code_page`. Remove the prototype's hard-coded
`REGISTRY_PATHS` and `WHAT_IT_MEANS`, which now come from the registry and the sidecars.

- [ ] **Step 1: Failing tests (fixture context):**
  - The `CLN_AFF` page contains `**Method id:** \`svcv4:CLN_AFF:4.0\``.
  - It contains `<span id="CLN_AFF_MONO_SPEC_THOR"></span>`.
  - It has an "In practice" row linking
    `examples/practice-variant-set/tiny.md#line-SVCV4.HOD.CLN.CLN_AFF`.
  - The `NUL_INF` page has a `NUL_INF_PLP` row marked *not in registry*.
  - The `MIS` page (no lines in the fixture) has the *No practice example yet* marker.
  - With `published=False`, the `CLN_AFF` page contains *Practice examples not yet published* and
    no `tiny` link.
- [ ] **Step 2: Fail. Step 3: Implement. Step 4: Pass.**
- [ ] **Step 5: Commit** — `feat(explorer): code pages with cells and back references`.

### Task 6: Variant page and practice-variant catalog

**Files:** Create `pages/variant_page.py`, `pages/catalog.py`; Test `tests/explorer/test_variant_page.py`.

`render_variant_page(slug, ctx)` implements §6.2, porting the prototype's `variant_page`:
- the header table, the class and score, and the Download link (`<slug>.bundle.json`, written by
  `build_all`);
- "At a glance" as a nested list;
- the Statement window;
- one heading per line, `#### CODE {#anchor}`, with a code-link badge, the id, score, status and
  pointer, the family note from `notes.md`, and the window;
- the Variants, Concepts and Evidence sections, each with a "used at" list;
- Changes and Open questions from the notes.

`render_catalog(ctx)` writes the catalog, §6.4:
- **Published:** a table of all bundles giving slug link, gene, condition, MOI, class, score and
  PFD family, with a text filter (`<input id="pvs-filter">` plus a small inline script that hides
  rows).
- **Not published:** the 32 entries listed from `examples/practice-variant-set/*/source.md` (PVS
  id, gene and condition from the existing README table) and the note *Practice examples not yet
  published*.

- [ ] **Step 1: Failing tests:**
  - the fixture page has `{#line-SVCV4.HOD.CLN.CLN_AFF}`;
  - it has `href="../../../explore/codes/CLN_AFF/"`;
  - it has the heading `### \`svcv4.record:TINY.proband-1\``, followed by a used-at link to
    `#line-SVCV4.HOD.CLN.CLN_AFF.CLN_AFF_MONO_SPEC_THOR`;
  - the catalog with `published=False` contains no `class` column.
- [ ] **Step 2–4:** fail, implement, pass.
- [ ] **Step 5: Commit** — `feat(explorer): bundle pages and practice-variant catalog`.

### Task 7: Building-block pages and code index

**Files:** Create `pages/blocks.py`, `pages/codes_index.py`; Test `tests/explorer/test_blocks.py`.

- `render_block(kind, name, ctx)`, where kind is `data-item`, `record` or `concept` (§4.2). It
  gives:
  - title and kind;
  - **Shape**: the fields seen, each with a count and an example value;
  - **Used by**: the codes whose lines carry it (data items), or the data items that cite it
    (records);
  - **In practice**: links to the block on each bundle page.
  - The page path is `explore/blocks/<kind>/<name>.md`.
- Without bundles, the block list comes from the registry. Data items come from Task 12's paths
  (the first path segment is the DataItem name); records and concepts come from a fixed list in
  `blocks.py`: `CaseObservation`, `CohortAlleleFrequencyStudyResult`,
  `ComputationalVariantFunctionalImpactAnalysisResult`,
  `ExperimentalVariantFunctionalImpactStudyResult`, `Statement` (other VCEP classifications),
  `epidemiologyRecord`, `locusPhenotypeRecord`; and concepts `Gene`, `Disease`, `Transcript`,
  `MappableConcept`. Pages then show *Practice examples not yet published*.
- `render_blocks_index(ctx)` is `explore/blocks/index.md`, three tables.
- `render_codes_index(ctx)` is `explore/codes/index.md` (§3.4): one row per page code and per cell
  (cells link to their rows), giving code, full id, description, kind and line/variant counts,
  with a text filter.

- [ ] **Step 1: Failing tests:**
  - the fixture gives a data-item page for `affectedCaseObservation` that lists `CLN_AFF` under
    Used by;
  - the codes index has a row for `CLN_AFF_MONO_SPEC_THOR` linking `CLN_AFF.md#CLN_AFF_MONO_SPEC_THOR`;
  - with no bundles, the blocks index still lists `CaseObservation`.
- [ ] **Step 2–4.** **Step 5: Commit** — `feat(explorer): building-block catalog and code index`.

### Task 8: build_all, write-if-changed, MkDocs hook, gitignore

**Files:**
- Modify: `src/svcv4_model/explorer/build.py`, `src/svcv4_model/explorer/__init__.py`, `.gitignore`, `mkdocs.yml`
- Create: `hooks/explorer.py`
- Test: `tests/explorer/test_build.py`

`build_all(repo_root: Path, docs_dir: Path) -> list[Path]` loads the nodes, bundles and sidecars
(`explorer/codes/*.md`) and the registry descriptions (Task 13). It renders every page, plus
`docs/_generated/pvs-index.json` and `docs/examples/practice-variant-set/<slug>.bundle.json`
(copies). It writes a file **only if its content changed**, deletes generated files that are no
longer produced, and returns the paths written.

```python
# hooks/explorer.py
"""MkDocs hook: generate the explorer pages before each build (spec §2.5)."""
from pathlib import Path

from svcv4_model.explorer import build_all


def on_pre_build(config, **kwargs):
    root = Path(config["config_file_path"]).parent
    build_all(root, Path(config["docs_dir"]))
```

`mkdocs.yml`: add `hooks: [hooks/explorer.py]`, add `explorer.css` to `extra_css` and
`explorer-map.js` to `extra_javascript`, and add `validation: {anchors: warn}` (§9). `.gitignore`:
add the generated paths listed under "File structure". Then `git rm --cached` the 32 old
`docs/examples/practice-variant-set/*.md` pages and `index.md`, which are now generated, and delete
`scripts/export_example_pages.py`. Check first that nothing else imports it:
`grep -rn export_example_pages . --include=*.py --include=*.yml`.

- [ ] **Step 1: Failing tests:**
  - `build_all` into a tmp `docs_dir`, with a tmp repo whose `examples/practice-variant-set/tiny`
    is the fixture, writes `explore/codes/CLN_AFF.md` and
    `examples/practice-variant-set/tiny.md`;
  - a second run returns `[]` (nothing changed);
  - with no bundles it writes 53 code pages and no variant pages.
- [ ] **Step 2–4.**
- [ ] **Step 5: Build the site.** `uv run --quiet mkdocs build --strict` must pass. With no
  bundles on the public branch, nav must not list per-variant pages: keep only the catalog
  `examples/practice-variant-set/index.md` in nav.
- [ ] **Step 6: Commit** — `feat(explorer): build_all and MkDocs hook; generated pages untracked`.

### Task 9: The map

**Files:** Create `pages/map_page.py`, `docs/assets/javascripts/explorer-map.js`,
`docs/assets/stylesheets/explorer.css`; Test `tests/explorer/test_map.py`.

§5. `render_map(ctx)` writes `explore/map.md`: a short intro, a filter `<input id="map-filter">`,
and a **static nested Markdown list** of every page code. Each item is a link to the code page,
with text badges (`leaf`/`combining`, `provisional`, `N lines`), and cells appear as child items
linking to their rows. It also writes `explore/map-data.json`:
`{code: {id, label, lines, variants}}`.

`explorer-map.js` runs only when `#explorer-map` is present (Material uses instant loading, so
subscribe through `document$.subscribe` if it exists, else `DOMContentLoaded`). It:
- turns the list into a collapsible ARIA tree, opening at depth 2;
- adds Expand all / Collapse all buttons;
- filters on code, full id or label, opening the ancestors of each match;
- keeps the selected code in `location.hash`;
- handles keyboard: arrows to move and open, Enter to follow the link.

Colour is never the only signal. No external libraries.

- [ ] **Step 1: Failing tests:**
  - `map.md` contains a link to `codes/CLN_AFF.md` nested under `codes/CLN.md`;
  - it contains no `PFD_ROUTER`;
  - `map-data.json` parses.
- [ ] **Step 2–4.** **Step 5: Manual check:** run `uv run --quiet mkdocs serve -a 127.0.0.1:8766`
  and open `http://127.0.0.1:8766/svcv4-model/explore/map/`. Filter "CLN_AFF_MONO"; the CLN_AFF
  branch opens. Turn JavaScript off: the list still shows. Stop the server.
- [ ] **Step 6: Commit** — `feat(explorer): interactive code map`.

---

## Chunk 3: Registry

### Task 10: Vendor the GKS schemas

**Files:** Create `schemas/vendor/gks/README.md` plus the copied JSON. Modify
`scripts/validate_bundles.py` in the **local** worktree (default `SCHEMA_DIR` → vendored path).

- [ ] **Step 1:** Copy the schemas:
  `cp -R ~/Development/gks/va-spec/schema/{gkm-core,va-spec,vrs,cat-vrs}/json` into
  `schemas/vendor/gks/<name>/json/`, from the va-spec checkout at tag `1.1.0`
  (`git -C ~/Development/gks/va-spec describe --tags` must print `1.1.0`). The README records the
  source repo, tag, commit SHA (`git -C … rev-parse HEAD`) and Apache-2.0 licence.
- [ ] **Step 2:** In the local worktree, after rebasing it onto the public branch (Task 18 Step
  1), set the default
  `SCHEMA_DIR = ROOT / "schemas" / "vendor" / "gks"`, and keep the `GKS_SCHEMA_DIR` override.
  Run `uv run --quiet python scripts/validate_bundles.py`; expected `32/32 bundles pass; 9 …
  pending`.
- [ ] **Step 3: Commit** (public): `chore(schemas): vendor GKS 1.1.0 JSON schemas`.

### Task 11: Move the bundle validator to the public branch

`validate_bundles.py` contains no PVS data, so it belongs with the code.
- [ ] **Step 1:** Copy it from the local worktree to the public worktree's `scripts/`, with the
  `--root` option from Task 2. Add `tests/explorer/test_validate_bundles.py`, which runs it on the
  fixture: exit 0. A copy of the fixture with `score` changed to `9.0` must give exit 1, mentioning
  `!= sum`.
- [ ] **Step 2:** `.github/workflows/ci.yml`: add a step,
  `uv run python scripts/validate_bundles.py`. It must pass with no bundles: print
  `0 bundles` and exit 0.
- [ ] **Step 3: Commit** — `feat(scripts): bundle validator (envelope, pointers, GKS schemas, sums)`.

### Task 12: Registry data items become paths (Q7)

**Files:** Modify `src/svcv4_model/assessment.py` (`DataItemSpec`, `_di`, every `_pat`);
Test `tests/test_assessment_paths.py`.

`DataItemSpec` gains `path: str | None = None`, the location in the bundle structure. `key` stays
as the legacy key for one release (§4.3). `_di(key, role, example=None, path=None)`.

Path forms:
- `<dataItemName>.<field>` for a DataItem on the line, e.g.
  `affectedCaseObservation.phenotypeSpecificity`;
- `proposition.<qualifier>`, e.g. `proposition.modeOfInheritanceQualifier`;
- `line:<CODE>.score` for another line's score, e.g. `line:POP_FRQ.score`;
- `evidence:<recordType>.<field>` for a record field read directly.

- [ ] **Step 1: Build the mapping table.** In the **local** worktree, list every
  `(code → DataItem name → field)` seen in the bundles:
  `uv run --quiet python -c "from pathlib import Path; from svcv4_model.explorer.bundles import *; …"`
  (iterate `index_lines`, print `code, di['name'], sorted(di['value'])`). Map each registry `_di`
  key (all 38 patterns; `grep -n "_di(" src/svcv4_model/assessment.py`) to a path. Put the table,
  `key | path | evidence`, in `docs/superpowers/plans/2026-12-02-registry-paths.md`. It holds field
  names only, no values, so it is public. A key with no counterpart in the bundles gets the path
  the spec's naming implies, flagged `unverified`.
- [ ] **Step 2: Failing test:** every `DataItemSpec` in `ASSESSMENT_TYPES` has a non-empty `path`
  matching `^(\w+\.\w+|proposition\.\w+|line:[A-Z_]+\.score|evidence:\w+\.\w+)$`.
- [ ] **Step 3:** Add `path=` to every `_di(...)` call.
- [ ] **Step 4:** Run the full suite, `uv run --quiet pytest -q`. Expected: everything passes
  (533 + the new tests). Add `path` to the explorer tree export (`scripts/export_explorer.py`
  `_node` → `dataItems` entries), bump `TREE_FORMAT` to `0.2.0`, and regenerate
  `explorer-tree.json`.
- [ ] **Step 5: Commit** — `feat(registry): data items carry a path into the bundle structure (Q7)`.

### Task 13: One-line descriptions for all 107 nodes (Q8)

**Files:** Modify `src/svcv4_model/assessment.py` (every `ruleset(...)` call); Test in `tests/test_assessment_paths.py`.

- [ ] **Step 1: Seed list.** In the local worktree, print `code → specifiedBy.description` from
  the bundles (first seen per code). Codes not in any bundle get a description written from the
  registry label and the pattern title, e.g. `CLN_AFF_BIAL_UNCM_CTV`:
  "Biallelic: uncommon allele, confirmed in trans, VUS second allele". Check the exact meaning of
  each cell token against `docs/workflows/hod/cln/cln-aff.md` and the other workflow pages before
  writing it.
- [ ] **Step 2: Embargo check.** Descriptions name what a code is. They must not state point
  values, thresholds or caps. Grep the final list for digits followed by `points`, `+` or `×`;
  expected: no hits.
- [ ] **Step 3: Failing test:** every master ruleset has a non-empty `description` of 120
  characters or fewer.
- [ ] **Step 4:** Add `description=` to every `ruleset(...)` call. Regenerate
  `explorer-tree.json`.
- [ ] **Step 5:** Full suite passes. **Commit** — `feat(registry): one-line description for every node (Q8)`.

---

## Chunk 4: Content and navigation

Prose tasks are writing tasks, not TDD. Each ends with `uv run --quiet mkdocs build --strict`
passing. Write in plain, understated language. Use "Classification Model" / "Method Model". Say
the Standards are "not yet finalized and still changing to varying degrees". Write "Summary Table",
never "rubric". No November 2026 SM content.

### Task 14: Start here

**Files:** Create `docs/start/index.md` (What this is), `docs/start/audience.md`,
`docs/start/the-problem.md` (with the depth ladder table of §7.3),
`docs/start/classification-vs-method.md`, `docs/start/reading-this-site.md`. Move
`docs/overview/svcv4-in-brief.md` to `docs/start/svcv4-in-brief.md` (`git mv`).

- [ ] **Step 1:** Write each page from the §7.1 outline, reusing the text of `docs/index.md`,
  `docs/overview/scope.md`, `docs/reference/cspec-interop.md` and `docs/overview/review-guide.md`.
  Each page stays under 150 lines.
- [ ] **Step 2:** `docs/index.md` becomes a short landing page: a one-paragraph purpose, the draft
  warning, and three cards (Start here / Foundations / Explore).
- [ ] **Step 3:** Build passes; commit — `docs: Start here section`.

### Task 15: Foundations

**Files:** Create `docs/foundations/index.md`, and under `docs/foundations/classified/`:
`proposition.md`, `variant.md`, `disease.md`, `gene.md`, `moi.md`, `transcript.md`,
`penetrance.md`. Under `docs/foundations/evidence/`: `statement.md`, `evidence-lines.md`,
`data-items.md`, `records-and-bundle.md`, `specs-and-namespaces.md`.

- [ ] **Step 1:** Group 1 pages follow the §7.2 table: meaning, Proposition slot, bundle entry and
  a link to the concept-type building-block page (`../../explore/blocks/concept/<Type>.md`). Take
  the text from `docs/reference/concepts.md` (VBC, MDE, Gene, MOI) and
  `docs/collecting/curation-activities.md`. Examples use the synthetic fixture's shapes, written
  inline, not PVS data.
- [ ] **Step 2:** Group 2 pages take their text from `docs/overview/alignment.md`,
  `docs/collecting/index.md` and `docs/reference/specialization.md` (narrative half). The evidence
  lines page explains `specifiedBy` and links to the code index.
- [ ] **Step 3:** Build passes; commit — `docs: Foundations section`.

### Task 16: Code sidecars ("what it means")

**Files:** Create `explorer/codes/<CODE>.md` for each of the 53 page codes.

- [ ] **Step 1:** For each code, write 2–4 short paragraphs: what the line represents, what it
  holds (child lines or data items, by name), and how a reader should read it. No point values,
  thresholds or caps; link "Rules as documented" for those. Sources: the matching workflow page
  under `docs/workflows/**` (capture content), `docs/reference/variant-impact-pathways.md`, and the
  registry. Split the work by family (POP / CLN / LOC / NUL / MIS / SPL / CDS / roll-ups) so it
  can be done in parallel.
- [ ] **Step 2:** Run `uv run --quiet python -c "from svcv4_model.explorer.build import missing_prose; print(missing_prose())"`
  (add `missing_prose()` to `build.py`: page codes with no sidecar). Expected: `[]`.
- [ ] **Step 3:** Build passes; commit — `docs(explorer): what-it-means prose for every code page`.

### Task 17: Rules as documented, pathways, nav, retirements

**Files:**
- Create: `docs/reference/rules/index.md`, `docs/reference/rules/pop.md`, `docs/reference/rules/cln.md`, `docs/reference/rules/loc.md`
- Move (`git mv`): `docs/workflows/pfd/*.md` (the ten variant-type pages, minus `index.md`) → `docs/explore/pathways/`; `docs/workflows/case-model.md` → `docs/reference/case-applicability.md` (and update `DOCS_PAGE` in `scripts/export_case_views.py`)
- Delete after merging: the pages §8 marks *Merge* or *Retire*
- Modify: `mkdocs.yml` nav per §8.7 (with Foundations, §1.4 decision 7), and every in-repo link that pointed at a moved page

- [ ] **Step 1: Rules pages.** Move the scoring tables (and only those) from
  `docs/workflows/hod/pop.md`, `docs/workflows/hod/cln/*.md` and `docs/workflows/hod/loc/*.md` into
  the three rules pages. Each starts with the banner from §8.3. The capture content has already
  gone into the sidecars (Task 16).
- [ ] **Step 2: Nav.** Write the §8.7 nav, with Foundations in place of Concepts. The Explore tab
  holds Map (`explore/map.md`), Guided tours (`explore/tour.md`, `explore/tour-pfd.md`), Codes
  (`explore/codes/index.md`), Building blocks (`explore/blocks/index.md`) and Variant-type
  pathways. On the public branch, the tour sources `explorer/tours/tour.md` and
  `explorer/tours/tour-pfd.md` are short placeholders: "This tour walks a practice variant from
  the classification down to its data items. It is published with the practice examples."
  `build_all` copies `explorer/tours/*.md` to `docs/explore/` (add that, with a test, here).
  Remove the "Explore (sample)" entries if present.
- [ ] **Step 3: Retire.** Delete the merged pages. Find dangling links with
  `uv run --quiet mkdocs build --strict` and fix each one to point at the new page.
- [ ] **Step 4:** `uv run --quiet pytest -q` (the case-views drift test uses the moved path) and
  the strict build both pass.
- [ ] **Step 5: Commit** — `docs: new nav; rules as documented; pathways; retire merged pages`.

---

## Chunk 5: Local embargo build and hand-off

### Task 18: Rebase the local branch and build with the real bundles

Run in the **local** worktree.

- [ ] **Step 1:** `git fetch` is not needed (same repo). Run `git rebase docs/explorer-design`.
  Resolve conflicts by keeping the public branch's version of code files. Then delete the
  prototype: `git rm scripts/_sample_explorer_pages.py docs/assets/stylesheets/explorer-sample.css`,
  remove the `explorer-sample.css` line and "Explore (sample)" from `mkdocs.yml`, and
  `git rm -r --cached docs/explore/codes docs/examples/practice-variant-set/v4-hnf4a.md docs/examples/practice-variant-set/v4-hnf4a.bundle.json`
  if they are still tracked.
- [ ] **Step 2:** `uv run --quiet python scripts/validate_bundles.py` → `32/32 bundles pass`.
- [ ] **Step 3:** `uv run --quiet mkdocs build --strict` passes, with anchor validation on.
  Then:
  - count the generated variant pages: `ls site/examples/practice-variant-set/*/index.html | wc -l`
    → 32;
  - check every code page's "In practice" rows against `pvs-index.json` (the test from §9 "Code
    links, back", written as `tests/explorer/test_backrefs.py`, which skips when no bundles are
    present).
- [ ] **Step 4: Search check** (§9): add `tests/explorer/test_search_tokens.py`. It reads
  `site/search/search_index.json`, skips if absent, and for every code page asserts that an entry
  under `explore/codes/<CODE>/` has `svcv4:<CODE>:4.0` in its text and `boost` 2. Run it after the
  build.
- [ ] **Step 5: Commit (local)** — `local: rebase onto explorer; drop prototype`.

### Task 19: Tours (local only)

**Files (local worktree):** Replace `explorer/tours/tour.md` and `explorer/tours/tour-pfd.md`; Modify `src/svcv4_model/explorer/build.py` (public worktree, the directive).

- [ ] **Step 1:** Write the HNF4A tour (§7.4). One section per rung of the depth ladder: the
  Statement, HOD/PFD, families, leaf lines, data items, records. Each step quotes one small JSON
  excerpt from the bundle, as a Compact | JSON window via a `{{ window: <slug> <pointer> }}`
  directive on its own line. First add the directive to `build_all`'s tour copy step **in the
  public worktree**, with a fixture test (`{{ window: tiny #/classification/svcv4.classification:TINY }}`
  renders a tab set), and commit it there. A directive naming a missing bundle renders
  *Practice examples not yet published*. Then rebase the local branch and write the tour text.
- [ ] **Step 2:** Write the FBN1 PFD tour: MIS and SPL both scored, MIS contributing; CLN_DNV; the
  NA inside a product.
- [ ] **Step 3:** Detours: MYH7 (looked at but not counted), ATM, FOXG1, DICER1 and USH2A, each one
  paragraph with a link.
- [ ] **Step 4:** Build passes; commit (local) — `local: guided tours (HNF4A, FBN1)`.

### Task 20: Hand-off

- [ ] **Step 1:** In the public worktree, fix the spec's page count (54 → 53) and mark §3–§10
  "implemented" where done. Commit, then `git push origin docs/explorer-design`. This is the public
  branch only; the pre-push hook refuses anything containing bundles.
- [ ] **Step 2:** In the local worktree, run `uv run --quiet mkdocs serve -a 127.0.0.1:8765` in
  the background and give Larry the URLs: Map, CLN_AFF, the HNF4A page and the tour.
- [ ] **Step 3:** Report:
  - test counts;
  - `validate_bundles.py` output;
  - `missing_prose()`;
  - pending gnomAD `locusCount` lookups (9);
  - registry paths flagged `unverified`;
  - the open follow-ups: `PFD_ROUTER` removal, ballot-era wording (Q14), `methodType` names
    (Q16).
