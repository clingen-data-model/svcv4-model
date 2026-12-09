# Docsite explorer — design spec

**Date:** 2026-12-02
**Branch:** `docs/explorer-design` (structure only; see §9)
**Status:** mixed. Each section is marked **APPROVED** or **PROPOSED — awaiting Larry's review**.
**Builds on:** `2026-07-29-docsite-review-readiness-design.md`, the leaf-code and namespace
decisions (`svcv4:<CODE>:4.0`), and the practice-variant evidence-line drafts (bundle format of
2026-11-26).

The first piece of code is in place: `scripts/export_explorer.py` walks the master registry and
writes `docs/_generated/explorer-tree.json` (§5.1). No pages, nav or existing docs are changed by
this branch.

---

## 1. Goal, audience, scope — APPROVED

### 1.1 Goal

Give implementers, producers and consumers of SVCv4 classifications a common baseline for the
**structure and semantics** of an SVCv4 classification, from a summary-level `Statement` down to
a fully evidenced one. The 32 Practice Variant Set (PVS) examples are a focal point, but not the
first or only focus: the site teaches the structure first and uses the PVS to show it in practice.

### 1.2 Audience

| Reader | What they need from the site |
|---|---|
| **Implementers** (tool builders: curation interfaces, scorers, exporters) | The full code tree, the line shape at each code, the data items and records a leaf line carries, the bundle format and its JSON Schema. |
| **Producers** (labs, VCEPs, curation groups emitting SVCv4 classifications) | What a valid classification must contain at each level of detail; which data items each leaf code expects; how to point to collected records. |
| **Consumers** (anyone reading or ingesting a classification) | How to read a `Statement` and walk down its lines; what ND/NA mean. |

### 1.3 Scope

| In scope | Out of scope |
|---|---|
| The structure and meaning of the Classification Model: `Statement`, `Proposition`, evidence lines, data items, collected records, concepts. | Customizing the rules (derived `<group>-svcv4` specifications), for now (§12, Q17). The methods and rules (the Method Model, ClinGen CSpec): point tables, ranges, caps, the arithmetic. Pages name the rule pattern and link out; they do not restate rules. |
| Every code in the master registry (`svcv4:4.0`), whether or not a PVS variant exercises it. | Authoring SVCv4 itself. The Standards belong to the SVCv4 Working Group. |
| The 32 PVS bundles as worked instances. | Text from the Supplementary Materials. Pages paraphrase structure; they do not copy SM text. |

### 1.4 Decisions already made (APPROVED)

1. **Approach C.** The explorer drills down the SVCv4 code tree:
   `SVCV4` Statement → `HOD` / `PFD` → family (`POP`, `CLN`, `LOC`; `MIS`, `NUL`, `CDS`, `SPL`) →
   sub-codes → leaf lines.
2. **Building-blocks catalog** beside the tree. Shared structures collected across all bundles —
   data-item types, record types, concept types — are each explained once, with a "used by" list.
   Code pages link to catalog entries instead of repeating them.
3. **Medium.** The explorer landing page is an interactive, collapsible tree ("the map"). Every
   node links to a generated MkDocs page that teaches that building block and shows PVS instances
   ("in practice").
4. **Per-variant pages.** The 32 "four ways" pages under `docs/examples/practice-variant-set/` are
   replaced by generated **bundle pages**: a tree at a glance, the `Statement` → evidence lines,
   then the variants / concepts / evidence sections, with a Compact | JSON switch per block. Every
   block links up to its explorer page and back.
5. **Full coverage.** The explorer covers every code. A code no variant exercises gets a page
   marked *no practice example yet*. A code used only in bundles (page-minted, e.g.
   `NUL_INF_PLP`) is marked *not in registry*.
6. **Method codes are searchable and linked both ways** (Larry, 2026-12-02). A line's
   `specifiedBy.id` (e.g. `svcv4:CLN_AFF:4.0`) and its bare code (`CLN_AFF`) can be found with site
   search. Every evidence line links to the page for its method code. That page links back to
   every evidence line, across all PVS bundles, that is specified by it. The mechanism is in §3.4.
7. **Foundations, not Concepts** (Larry, 2026-12-02). The hand-written section after Start here
   is called **Foundations** and has two groups. *What is being classified* comes first: variant
   (VBC), disease (MDE), gene, MOI, transcript and penetrance, each tied to its Proposition slot and
   its bundle `variants` / `concepts` entry. *How the evidence is structured* comes second. The
   word "concepts" is kept for the bundle's `concepts` section and the concept-type building
   blocks. Outline in §7.2.
8. **Draft IA:**

```
Start here         What this is · who it's for · the problem (summary → fully evidenced) ·
                   SVCv4 in brief · Classification vs Method model · how to read this site
Foundations        What is being classified: the Proposition · variant (VBC) · disease (MDE) ·
                     gene · MOI · transcript · penetrance
                   How the evidence is structured: Statement · Evidence lines (combining vs
                     leaf) · Data items · Records & the bundle
Explore            Map (interactive tree) · Guided tour (one anchor variant, likely HNF4A,
                   walked top to bottom, with detours for branches it lacks)
  code pages       SVCV4 → HOD/PFD → … → leaf: what it means · line shape · data items ·
                   records · in practice
  Building blocks  data-item types · record types · concept types (each with "used by")
Practice variants  catalog (filter by class / code / MOI) · 32 bundle pages
Workflows          existing HOD/PFD capture pages — proposed to be folded into, or linked
                   from, code pages (§6)
Reference          registry, schemas, glossary, known gaps, credits …
```

---

## 2. Data layer — APPROVED

### 2.1 Where the data lives

| Path | Content | Source of truth? |
|---|---|---|
| `examples/practice-variant-set/<slug>/bundle.json` | One bundle per PVS entry (32). | Yes — the repo becomes the source of truth for the examples. |
| `examples/practice-variant-set/<slug>/notes.md` | Page prose for that bundle: curation calls, caveats, open questions. | Yes (prose). |
| `docs/_generated/explorer-tree.json` | The registry as a tree (§5.1). | Generated. |
| `docs/_generated/pvs-index.json` | Derived index across all bundles (§2.4). | Generated. |

The bundles are recovered later, locally, from the draft evidence-line pages. This branch
contains none of them.

### 2.2 Bundle shape

Four top-level sections, each an object **keyed by id**:

| Section | Holds | Typical entries |
|---|---|---|
| `variants` | GA4GH VRS `Allele`s | the VBC; other variants the evidence names |
| `concepts` | `MappableConcept`s | gene, condition (MDE), MOI, transcript |
| `evidence` | collected records | `CaseObservation`; a gnomAD frequency result; an epidemiology or `locusPhenotypeRecord` `DataItem`; VCEP SCV summarized `Statement`s; predictor results |
| `classification` | the SVCv4 `Statement` | one per bundle |

Rules:

- **Every reuse is a JSON Pointer from the bundle root**, e.g. `#/concepts/HGNC:5024` or
  `#/evidence/svcv4.record:PVS-v4-HNF4A.epidemiology`. VA-Spec `iriReference` allows a fragment.
- Keys equal the entry's `id`. Keys avoid `/` and `~` (use `.`), so pointers need no escaping.
- **The `Statement` is the `SVCV4` root.** Its `specifiedBy.id` is `svcv4:SVCV4:4.0`; `HOD` and
  `PFD` sit directly in `Statement.hasEvidenceLines`. There is no separate `SVCV4` evidence line.
- **Every line's `specifiedBy`**: `id` = `svcv4:<CODE>:4.0`, `name` = the
  bare code, `description` = its readable name, `methodType` = the pattern.
- **Scored lines carry no `evidenceOutcome`.** The score and direction carry the result.
  Changed 2026-12-09: scored lines carry no `evidenceOutcome`; the line's `name` is `CODE(score)`.
  Changed 2026-12-09: PFD's `evidenceOutcome` names the selected family; `svcv4Contributing` dropped. A scored `select_one` line (`PFD`) is the one
  exception: its `evidenceOutcome` names the family it selected, coded in `SVCv4`.
- **ND / NA are coded outcomes** (system `SVCv4`) on lines that have no score.
- **Leaf lines carry `DataItem`s** whose `sourceRecords` point into `evidence`.
- Records name variants and concepts by pointer; records never point into `classification`.

Skeleton (structure only; `…` marks values):

```json
{
  "bundleFormat": "0.1.0",
  "variants":   { "<VRS id>": { "type": "Allele", "…": "…" } },
  "concepts":   { "HGNC:5024": { "type": "MappableConcept", "conceptType": "Gene", "…": "…" } },
  "evidence":   { "svcv4.record:<PVS id>.<name>": { "type": "…", "…": "…" } },
  "classification": {
    "svcv4.classification:<PVS id>": {
      "type": "Statement",
      "specifiedBy": { "id": "svcv4:SVCV4:4.0", "name": "SVCV4", "…": "…" },
      "proposition": { "subject": "#/variants/<VRS id>", "object": "#/concepts/<MDE id>", "…": "…" },
      "hasEvidenceLines": [
        { "type": "EvidenceLine", "specifiedBy": { "id": "svcv4:HOD:4.0", "name": "HOD", "…": "…" },
          "hasEvidenceItems": [ "…child EvidenceLines…" ] },
        { "type": "EvidenceLine", "specifiedBy": { "id": "svcv4:PFD:4.0", "name": "PFD", "…": "…" },
          "hasEvidenceItems": [ "…child EvidenceLines…" ] }
      ]
    }
  }
}
```

### 2.3 Validation (each bundle)

1. Each `Statement` validates against upstream **VA-Spec 1.1.0** (final).
2. Sums, caps and the class are re-checked against the reference scorer.
3. Every JSON Pointer resolves.

### 2.4 Derived index — `docs/_generated/pvs-index.json`

| Key | Lists | Each entry gives |
|---|---|---|
| `lines` | lines by `specifiedBy.id` | `specifiedBy.id`, bare code, variant slug, pointer to the line, anchor on the bundle page (§3.4), parent line's code and anchor, status (scored / ND / NA / not selected; Changed 2026-12-09: PFD's `evidenceOutcome` names the selected family; `svcv4Contributing` dropped.), number of child lines or data items |
| `dataItems` | data items by type | variant, pointer, the fields seen |
| `records` | records by type | variant, pointer |
| `concepts` | concepts by type | variant, pointer |

### 2.5 Generator — revised 2026-12-02

The generator is a package, `src/svcv4_model/explorer/`, run by an MkDocs hook
(`hooks/explorer.py`, `on_pre_build`) on every build and serve. Its outputs are **not
committed**: `docs/explore/codes/`, `docs/explore/blocks/`, `docs/explore/map.md`,
`docs/examples/practice-variant-set/*.md` and `docs/_generated/pvs-index.json` are gitignored and
written only when their content changes, so `mkdocs serve` does not loop.

Why: the public branch and the local embargo branch then carry the **same code**. The local branch
adds only data (`bundle.json`, `notes.md`) and the embargoed hand-written pages (the tours). With
committed outputs, every rebase of the local branch would conflict on generated pages.

`scripts/export_explorer.py` keeps `build_tree()` and its `--check` drift gate for the committed
`explorer-tree.json`, which needs no bundles. With no bundles present, the generator still writes
every code and building-block page, with *Practice examples not yet published* in place of the
"In practice" sections (§10).

### 2.6 Bundle-format versioning

The requirement is **APPROVED** (Larry, 2026-12-02: the format is a draft and will see small to
medium changes, so it must be versioned and updatable). The mechanism below is
**PROPOSED — awaiting Larry's review**.

| Piece | Proposal |
|---|---|
| Version field | Top-level `"bundleFormat": "<semver>"` in every `bundle.json`. Starts at `0.1.0`. |
| Meaning while 0.x | `0.MINOR` bump = a breaking change (rename, move, removal, changed pointer target). `0.x.PATCH` bump = additive or clarifying only (new optional field, new record type). At `1.0.0` normal semver applies. |
| Schema | `schemas/json/bundle/<version>/bundle.schema.json`, one directory per released version, never edited after release. It checks the envelope: the four sections, keyed objects, key = `id`, key character rules, pointer syntax, `bundleFormat` const. The `Statement` inside is checked separately against upstream VA-Spec 1.1.0. |
| Generator gate | `export_explorer.py` holds `SUPPORTED_BUNDLE_FORMATS`. A bundle with an unknown version stops the run with an error naming the file. A known older version stops the run with "run the migration to <current>". The generator never reads two formats at once. |
| Migrations | `scripts/migrations/bundle_<from>_to_<to>.py`, each a pure `migrate(bundle: dict) -> dict` that also sets the new `bundleFormat`. A runner, `scripts/migrate_bundles.py --to <version>`, chains them and rewrites files in place. Each migration is idempotent and has a test on a small synthetic bundle (not PVS data). |
| Changelog | `schemas/json/bundle/CHANGELOG.md`: one entry per version with Added / Changed / Removed / Migration notes and the date. |
| Traceability | `pvs-index.json` and every generated bundle page record the `bundleFormat` they were built from. |
| Notes sidecar | `notes.md` is prose and carries no version; if a migration renames something a note mentions, the migration's changelog entry says so. |

---

## 3. Code pages — IMPLEMENTED 2026-12-02 — awaiting Larry's review

### 3.1 One page per code, down to the leaf codes — APPROVED

**Decided (Larry, 2026-12-02; was Q3).** The registry has **91 nodes** in `svcv4:4.0` (depth
0–6; 24 combining, 67 leaf). 38 of them are provisional HOD nodes beneath a leaf code: the
case-count cells (e.g. `CLN_AFF_MONO_SPEC_THOR`, `CLN_ALTV_ONE`). Under the
leaf-code policy these are the specification's rules beneath the leaf, so they do **not** get
pages of their own. That leaves **53 code pages**.

2026-12-03: band subcodes under POP_FRQ, POP_HMZ and LOC_PHE removed per the leaf-code decision;
the bands are rules (Reference › Rules as documented). The registry had 107 nodes, 53 of them
cells (9 bands, 4 subtotals, 40 case-count cells); the code-page count did not change.

2026-12-03: `PFD_ROUTER` folded into `PFD` (Q1); the registry went from 96 nodes (depth 0–7,
29 combining) to 95 (depth 0–6, 28 combining). It had no page, so the code-page count did not
change.

2026-12-03: the counting codes became rollups and the `CLN_AFF_MONO` / `CLN_AFF_BIAL` subtotal
layer was removed (Q4); the monoallelic and biallelic cells now sit directly under `CLN_AFF`. The
registry went from 95 nodes (28 combining) to 93 (26 combining), from 42 cells to 40, and from 58
provisional nodes to 56. Neither subtotal had a page, so the code-page count did not change.

2026-12-09: the `CLN_ALTV` / `CLN_ALTG` subtotal layer was removed the same way; the same-gene
and other-gene cells now sit directly under `CLN_ALT`, as in the bundles, and each cell's
description starts with "Same gene:" or "Other gene:". The registry went from 93 nodes
(26 combining) to 91 (24 combining), from 40 cells to 38, and from 56 provisional nodes to 54.
The `moi-table-subtotal-assessment` pattern, now unused, was removed. The code-page count did not
change.

- Each code page is generated at a flat path, `docs/explore/codes/<CODE>.md` (e.g.
  `codes/CLN_AFF.md`), so a URL does not change if a code moves in the tree. Breadcrumbs carry
  the tree position.
- A leaf code with nodes beneath it has a **Cells** section (§3.2 row 7a). Each subtotal or
  cell is an anchored row there, e.g. `codes/CLN_AFF/#CLN_AFF_MONO_SPEC_THOR`, with its full
  id, its one-line meaning and its own back references (§3.4). The bundles use these ids as line
  ids (18 distinct cell codes, in 24 of the 32 variants), so a line's link lands on the
  row, and site search indexes it.
- Page-minted codes found in bundles get a page, or a row if they sit beneath a leaf, with the
  *not in registry* marker.

**"What it means" text — decided (Larry, 2026-12-02; was Q8): split by length.**
- **One-line description: in the registry**, for all 91 nodes, cells included. It is seeded
  from the `specifiedBy.description` values the bundles already carry (e.g. "Affected probands
  whose phenotype fits the MDE"), which replaces generated labels such as "Cln Aff Mono Spec
  Thor". The registry is the single source; bundle lines copy it, and a check flags a bundle whose
  description differs (§9). The registry change is part of the registry task in §4.3.
- **Teaching prose: in a sidecar**, `explorer/codes/<CODE>.md` at the repo root (outside
  `docs/`, so it is never built on its own): a few paragraphs, links, an optional diagram. The
  generator merges it in. With no sidecar, the page uses the registry description and the
  generator lists the code in a "missing prose" report (not a failure).

### 3.2 Sections

| # | Section | Combining code | Leaf code | Source |
|---|---|---|---|---|
| 1 | Title + badges | `CODE — label`; badges: combining, group, provisional, registry status, PVS count | same, badge "leaf" | registry, `pvs-index.json` |
| 2 | Breadcrumb | `SVCV4 › PFD › … › CODE`, each a link | same | tree |
| 3 | What it means | 2–4 sentences | 2–4 sentences | sidecar, else registry |
| 4 | Where it sits | parent, siblings, children (links) | parent, siblings | tree |
| 5 | Line shape | an `EvidenceLine` whose `hasEvidenceItems` holds child **lines** | an `EvidenceLine` whose `hasEvidenceItems` holds **`DataItem`s** | profile, shown as a skeleton with Compact \| JSON |
| 6 | Children | table: code, label, group, output kind; one line per child. How the children combine is named by the pattern (`methodType`) and defined in the specification; the page links out and does not restate it. | — | registry |
| 7 | Data items | — | table of the rule's inputs as paths into the bundle (§4.3), with role (input / gate / router / provenance) and example, grouped by `DataItem` structure and linked to its data-item-type page; plus "fields seen in practice" from `pvs-index.json` | registry paths + index |
| 7a | Cells | — | only for a leaf with subtotals or cells beneath it: one anchored row per node, giving full id, one-line meaning, parent cell, and its back references (§3.4) | registry + index |
| 8 | Records it draws on | — | record types reached through `sourceRecords`, linked to record-type pages | index |
| 9 | Specification | ruleset id, `methodType`, pattern title, output kind | same | registry |
| 10 | Outcomes without a score | when the line can be ND or NA, and what each means for this code | same | profile |
| 11 | In practice | one row per evidence line, across all bundles, whose `specifiedBy.id` is this code's id (§3.4); one JSON excerpt from the guided-tour variant if it has one | same, plus the data items from that excerpt | `pvs-index.json` |
| 12 | Rules as documented | link to the family's Reference page of scoring tables from the SVCv4 drafts (§8.3, Q9) | same | nav |

Markers, shown as admonitions under the title:

- *No practice example yet* — the code is in the registry; no bundle has a line for it.
- *Not in registry* — a bundle uses the code; the registry has no node for it.
- *Provisional* — the registry flags the node `provisional` (a deeper method-level subcode or
  a cell beneath a leaf code; 54 of 91 nodes today). The five combination-cap codes lost the
  flag on 2026-12-03 (Q2).

(A *Routing node* marker for `PFD_ROUTER` was dropped on 2026-12-03, when the node was folded
into `PFD`; see Q1.)

### 3.3 What a code page does not show

Point tables, thresholds, ranges, multipliers, caps and per-tool bands. These are the rule
beneath the code and belong to the specification (CSpec). The page names the pattern and links to
the registry page.

### 3.4 Method code search and two-way links

The requirement is **APPROVED** (Larry, 2026-12-02; decision 6 in §1.4). The mechanism below is
**PROPOSED — awaiting Larry's review**.

**Identity.** The key that joins a line to its code page is the line's full `specifiedBy.id`.
- A master id, `svcv4:<CODE>:4.0`, maps to `explore/codes/<CODE>.md`.
- A subtotal or cell id beneath a leaf, such as `svcv4:CLN_AFF_MONO_SPEC_THOR:4.0`, maps
  to its anchored row on the leaf's page, `explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_THOR`
  (§3.1).
- A page-minted id maps to a page, or a row, with the *not in registry* marker (§3.2).

**Search.**

| Piece | Proposal |
|---|---|
| Code page header | Under the title, a fixed line `Method id: svcv4:CLN_AFF:4.0`, in plain text so search indexes it. |
| Ranking | Code pages set `search: {boost: 2}` in front matter (Material for MkDocs supports this). A search for a code lists its page above the bundle pages whose JSON mentions it. |
| Tokens | Material's default English separator, `[\s\-]+`, does not split on `:`. `mkdocs.yml` sets `separator: '[\s\-:]+'`, so `svcv4:CLN_AFF:4.0` indexes as `svcv4`, `CLN_AFF` and `4.0`, and `_` is not split, so `CLN_AFF` stays whole. CI checks the separator and each code page's id (§9). |
| Code index | `explore/codes/index.md`, generated: one row per code, giving code, full id, label, combining or leaf, number of lines in the PVS and number of variants. Rows link to the code pages. The table has a text filter. This is the A–Z lookup when search is not enough. |
| Map | The map's filter box (§5.2) matches a code or a full id and opens the tree to that node. |

**Forward links (line → code page).** On each bundle page:
- In the Compact view and the JSON view, every `specifiedBy.id` value is a link to its code page. The JSON view is pre-rendered HTML, so the link wraps only the string
  value. The text stays valid JSON when copied, and the Download link (§6.2) gives the plain file.
- Each line's block header shows its code as a link badge.
- Each node in the "At a glance" tree links to both the code page and the line's own block.

**Line anchors.** A line's anchor is its code path from the root, not its JSON Pointer, so it
stays put when lines are reordered.
- Form: `#line-<code>.<code>…`, e.g. `#line-SVCV4.HOD.CLN.CLN_AFF`.
- A repeat of the same code under the same parent gets `-2`, `-3` in document order, e.g. two
  `CLN_AFF_BIAL_INCP_CTP` lines.
- The JSON Pointer is shown in the block header for anyone who needs it.

**Back references (code page → lines).** The code page's "In practice" section (§3.2 row 11) is
built from `pvs-index.json` `lines`. It has one row per line, not per variant:

| Column | Content |
|---|---|
| Variant | PVS id and gene + HGVS, linked to the bundle page |
| Line | link to the line's anchor on that bundle page |
| Parent | the parent line's code, linked to that parent's anchor |
| Status | scored / ND / NA / not selected. Changed 2026-12-09: PFD's `evidenceOutcome` names the selected family; `svcv4Contributing` dropped. |
| Score | the line's score. Embargo branch only (§10). |
| Contents | number of child lines (combining) or data items (leaf) |

- Rows are grouped by variant when one variant has several lines with the same id.
- The title badge shows the count, e.g. "7 lines in 5 variants".
- Combining codes get back references too, up to `SVCV4`, which lists every bundle's `Statement`.
- With no bundles present (the public structure branch), the section shows the *Practice examples
  not yet published* note (§10) and the count badge is left out.

---

## 4. Building-blocks catalog — IMPLEMENTED 2026-12-02 — awaiting Larry's review

### 4.1 Three kinds

| Kind | Path | Keyed by | Examples |
|---|---|---|---|
| Data-item types | `docs/explore/blocks/data-items/<type>.md` | the data item's profile name (see Q6) | `daft`, `alleleFrequency`, `homozygoteTally`, case-type observations |
| Record types | `docs/explore/blocks/records/<type>.md` | record `type`, or the profile name for plain `DataItem` records | `CaseObservation`, gnomAD frequency result, epidemiology, `locusPhenotypeRecord`, VCEP SCV summarized `Statement`, predictor result |
| Concept types | `docs/explore/blocks/concepts/<type>.md` | `conceptType` | Gene, Condition, MOI, Transcript |

Each kind has an index page with one table row per type: name, one-line meaning, number of
codes / types that use it, number of PVS variants that carry it.

### 4.2 Sections of a building-block page

1. **What it is** — one paragraph (sidecar `explorer/blocks/<kind>/<type>.md`, else generated).
2. **Underlying class** — the GKS / VA-Spec class it profiles (`DataItem`, `StudyResult`,
   `Statement`, `MappableConcept`, VRS `Allele`), with a link to the upstream page.
3. **Fields** — every field seen across the bundles, with "seen in N of M" from `pvs-index.json`,
   and the fields the profile requires. Absent fields are not padded (an omitted attribute means
   the curator did not find or report it).
4. **Points to / pointed to by** — the pointer edges: a data item points to records; a record
   points to variants and concepts.
5. **Used by** — data-item types: the leaf codes whose lines carry it. Record types: the
   data-item types whose `sourceRecords` reach it. Concept types: the propositions and records
   that point to it.
6. **In practice** — variants that carry it, each linked to the block on its bundle page, and one
   full JSON example.

### 4.3 One data-item vocabulary: the bundle's — APPROVED

**Decided (Larry, 2026-12-02; was Q7): the bundle names win.**

The registry (`src/svcv4_model/assessment.py`) and the bundles name data items differently:

| | Registry (Sept 2026) | Bundle (Nov 2026) |
|---|---|---|
| Asks | what does this rule need to compute a score? (method side) | what was recorded, and where did it come from? (classification side, the published profile) |
| Names | snake_case input keys: `faf`, `daft`, `pheno_specificity_for_mde`, `homozygote_count` | camelCase `DataItem` structures: `alleleFrequency`, `daft`, `affectedCaseObservation`, `homozygoteTally` |
| Shape | flat list of single values | named structures that group a value with its count, dataset, context and `sourceRecords` |
| Inputs that live elsewhere | `moi` and `pop_frq_points` are listed as data items (gates on CLN_AFF) | MOI is the Proposition's `modeOfInheritanceQualifier`; the POP_FRQ points are the score on the POP_FRQ line |

What follows from the decision:

- **The catalog, code pages and Foundations use only the bundle names.** A data-item-type page is
  keyed on the bundle `DataItem.name` and lists its fields as seen across bundles.
- **The registry's data items become paths into the published structure.** Each `DataItemSpec`
  gains a `path`, which says where the rule's input lives, e.g. for CLN_AFF:
  - `affectedCaseObservation.phenotypeSpecificity` (input)
  - `proposition.modeOfInheritanceQualifier` (gate)
  - `line:POP_FRQ.score`, the score on the `POP_FRQ` line (gate)

  Since Q4 (2026-12-03), `CLN_AFF` lists the two gates and its cells read the phenotype
  specificity; the `CLN_AFF` page shows all three.

  Path forms: `<dataItemName>.<field>`, `proposition.<qualifier>`, `line:<CODE>.score` and
  `evidence:<recordType>.<field>`; the DataItem and evidence forms may name one nested key as a
  third part (`proteinConsequencePrediction.alternativeStart.present`).

  `key` stays as the data item's stable id; existing tests and scorer code keep using it.
- **A code can override its pattern's path.** One pattern can serve codes in several families
  (exon relevance under MIS, NUL, CDS and SPL; the case-count cells under CLN and LOC), and
  each family records the input in its own structure. A ruleset's `paths`, keyed by `key`,
  replaces the pattern default for that code. A ruleset's `data_items` adds inputs its pattern
  does not list; the case-count cells use it for their family's own fields (Q4). The code pages
  show the path each code reads.
- **The code page's "Data items" table (§3.2 row 7) shows the paths.** It groups them by `DataItem`
  structure and links each structure to its building-block page. This shows where the Method
  Model reads from the Classification Model.
- **Paths no bundle carries are reported, not failed** (§9). Many registry codes have no line in
  the 32 bundles yet (the bundles fold the spectrum codes into one `<F>_PRD_INIT` line per family,
  and some cells sit only on their parent line), so a hard check would fail on coverage, not on
  error. `docs/superpowers/plans/2026-12-02-registry-paths.md` lists which paths are `unverified`,
  and the hand-off reports them.
- **This is a registry change, planned as its own task** before the code pages are generated. It
  touches `assessment.py`, its tests and the scoring package's input lookups. It does not change
  any score.
- **The `methodType` names drift the same way.** The registry uses pattern names
  (`affected-observation-assessment`); the bundles use `count_times_points`, `range_lookup`. See
  Q16.

---

## 5. The map widget — IMPLEMENTED 2026-12-02 — awaiting Larry's review

### 5.1 Data contract

The map reads `docs/_generated/explorer-tree.json`, written by `scripts/export_explorer.py`
(`treeFormat` `0.1.0`):

```json
{
  "treeFormat": "0.1.0",
  "specification": "svcv4:4.0",
  "generatedBy": "scripts/export_explorer.py",
  "nodeCount": 91,
  "tree": { "…node…" }
}
```

Each node:

| Field | Type | Meaning |
|---|---|---|
| `code` | string | SVCv4 code, e.g. `CLN_AFF` |
| `id` | string | ruleset id, `svcv4:<CODE>:4.0` |
| `parent` | string \| null | parent code |
| `depth` | int | 0 at `SVCV4` |
| `label` | string | registry label |
| `description` | string \| null | registry description (one line on every node) |
| `provisional` | bool | registry `provisional` flag |
| `kind` | `combining` \| `leaf` | has children or not |
| `group` | `rollup` \| `initial` \| `adjuster` \| `module` | the pattern's group |
| `methodType` | string | the pattern |
| `patternTitle` | string | the pattern's title |
| `outputKind` | `points` \| `multiplier` | the pattern's output kind |
| `dataItems` | list of `{key, path, role, example}` | the pattern's data items, then any of the node's own |
| `children` | list of nodes | registry order |

Fields added when pages exist (a `0.2.0` bump): `page` (site-relative URL), `inRegistry` (false
for page-minted codes), `pvsCount`. Keys are sorted in the file; children keep registry order
(parent-first, as written in `assessment.py`), which reads in Summary-Table order.

### 5.2 Behaviour

- **Progressive enhancement.** The generator writes the map page with a static, nested Markdown
  list of every node, each a real link to its code page. MkDocs `--strict` checks those links,
  search indexes them, and the page works with JavaScript off. The script turns the list into
  the interactive tree; the JSON is only needed for overlays.
- Opens at depth 2 (`SVCV4`, `HOD`/`PFD`, families). Per-node +/−; Expand all / Collapse all;
  "show to depth N" buttons (the same pattern as `docs/assets/javascripts/applicability.js`).
- A filter box matches code, full `specifiedBy.id` or label and opens the ancestors of each match.
- Filter chips: group, provisional, has a practice example.
- Each node shows code, label and text badges (leaf / combining, provisional, PVS count). Colour
  is never the only signal.
- Optional variant overlay (embargo branch only): pick a PVS variant and the map highlights the
  codes its bundle has lines for, from `pvs-index.json`.
- Keyboard: ARIA `tree` / `treeitem` roles; arrow keys move and open; Enter follows the link.
- The URL hash keeps the selected code, so a map view can be linked.

### 5.3 Assets and theming

- Vanilla JavaScript in `docs/assets/javascripts/explorer-map.js` and CSS in
  `docs/assets/stylesheets/explorer-map.css`, added to `extra_javascript` / `extra_css`.
- No new external scripts or CDNs. The site already loads only what MkDocs Material bundles (and
  Material's own Mermaid loader); the map adds nothing.
- Colours come only from Material's CSS custom properties (`--md-default-fg-color`,
  `--md-accent-fg-color`, `--md-code-bg-color`, …), so the light / dark palette toggle applies
  without extra rules.

---

## 6. Variant bundle pages — IMPLEMENTED 2026-12-02 — awaiting Larry's review

### 6.1 Paths

Generated from `bundle.json` + `notes.md` into the **same paths** as today
(`docs/examples/practice-variant-set/<slug>.md`), so existing links keep working. The
hand-authored `v5-myh7.md` exemplar is no longer skipped; it is generated like the rest.

### 6.2 Sections

| # | Section | Content |
|---|---|---|
| 1 | Header | PVS id, variant (gene + HGVS), condition, MOI, link to the source tab, `bundleFormat` |
| 2 | At a glance | collapsible tree of the lines present in the bundle, with status (scored / ND / NA); each node links to its code page and to its block below |
| 3 | Statement | proposition (SPOQ), classification, score, `specifiedBy` |
| 4 | Evidence lines | one subsection per second-tier family (`POP`, `CLN`, `LOC`, `NUL`, …): combining lines in full, leaf lines with their `DataItem`s |
| 5 | Variants | each `variants` entry, with a "used at" table of the pointers that reference it |
| 6 | Concepts | each `concepts` entry, with "used at" |
| 7 | Evidence records | each `evidence` entry, with "used at" |
| 8 | Notes | from `notes.md`: curation calls, caveats, open questions |
| 9 | Download | link to `bundle.json` |

### 6.3 Blocks

- Each JSON block has a **Compact | JSON** switch, built with the pure-CSS checkbox pattern
  already used by `export_case_views.py` (two pre-rendered views, no JavaScript needed). A small
  script adds a page-level "switch all".
- Compact is the default tab. It shows the object in two tiers (`render_compact.py`); the
  JSON tab is unchanged.
  - **Tier 1** holds what a reader needs, one field per row as `key: value`. Keys are in plain
    words (`phenotype specificity`), with the JSON key as the tooltip. Flags (`TRUE`, `FALSE`,
    `UNKNOWN`, `true`, `false`) read yes / no / unknown; uppercase enumerations such as
    `SPECIFIC` stay as they are. Text over about 200 characters is cut, with the full text in
    the fold.
  - **Tier 2** is a native `<details>` fold on each node, named by what it holds (`more:
    method, codes, source records`). It holds ids; a method's full id, `methodType` and
    `reportedIn`; concept codes and systems; the provenance labels; VRS and mapping detail
    (`expressions`, `location`, `state`, `mappings`, `constraints`, `digest`); `version`,
    `familyId`, `sourceDataSet`, `ancillaryResults`; every extension; and the types of nested
    objects. Changed 2026-12-09: PFD's `evidenceOutcome` names the selected family; `svcv4Contributing` dropped.
  - **Heads.** The window's root shows its type once, as a badge. An evidence line's head is
    `CODE · score · direction · [outcome] · description`; a `select_one` line's outcome
    reads `selected MIS`, the code linked to its code page. Changed 2026-12-09: PFD's `evidenceOutcome` names the selected family; `svcv4Contributing` dropped. The Statement's head
    is `classification · score points · direction`, then the proposition as `variant`,
    `condition` (with inheritance), `gene` (with transcript) and `qualifiers`. A concept's head
    is `conceptType name`. A data item shows its name, then the fields of its value.
  - **Labels.** A master method id shows its code, linked to its code page; an id in another
    namespace shows in full. A pointer to an evidence record shows the record's short key
    (`proband-1`, `HNF4A.clingen-dosage`); a pointer to a concept or variant shows its name.
    Both link to the record's block, with the full key as the tooltip, and a name's key is in
    the fold. A concept shows its name; its code is in the fold. Provenance (`sourceRecords`,
    `hasEvidence`, `reportedIn`, `contributions`) shows a count in tier 1 and the labels in the
    fold. Child lines cut short on the page show as `lines below: CODE, CODE`.
  - **Nothing is dropped.** Every scalar leaf of the object appears in tier 1 or tier 2, so the
    two tabs hold the same content. A test checks this for every window rendered from the test
    bundle and from the practice-variant bundles.
- Evidence-line blocks use the code-path anchors and the `specifiedBy.id` links of §3.4.
- Record, concept and variant blocks take their anchor from their key, e.g.
  `#evidence-svcv4.record-pvs-v4-hnf4a.epidemiology`.
- Code pages and building-block pages link to these anchors, and each block header links back up
  to its code or building-block page.

### 6.4 Catalog

`docs/examples/practice-variant-set/index.md` is regenerated as a catalog table of the 32 entries
with client-side filters by class, code and MOI. The class column and class filter appear only on
the embargo branch until the embargo lifts.

---

## 7. Start here and Foundations — IMPLEMENTED 2026-12-02 — awaiting Larry's review

### 7.1 Start here (hand-written)

| Page | Outline | Reuses |
|---|---|---|
| What this is | one-paragraph purpose; what you can do here; status (draft) | `index.md` |
| Who it's for | the three readers (§1.2), each with a short reading path | new |
| The problem | the same classification at increasing depth (§7.3); why the full tree matters (dependencies between codes can be traced and re-checked) | `collecting/index.md` (why structure) |
| SVCv4 in brief | points-based, codes carry type, Summary Table, bands figure | `overview/svcv4-in-brief.md`, `reference/summary-table.md` |
| Classification vs Method model | who owns what; where the two meet (`specifiedBy`) | `overview/scope.md`, `reference/cspec-interop.md` |
| How to read this site | badges and markers, Compact \| JSON, pointers, provisional nodes, ND / NA | `overview/review-guide.md` (reading path) |

### 7.2 Foundations (hand-written, short; each links into Explore)

The section name and its two groups are **APPROVED** (decision 7). The page outlines are
**PROPOSED**.

**Group 1 — What is being classified.** These are what every classification rests on, so they
come before the evidence structure. Each page gives three things: what the thing means in SVCv4;
its slot in the Proposition; and its entry in the bundle, linked to its concept-type
building-block page (§4), which holds the shape and the "used by" list. The Foundations page
teaches; the building-block page shows the structure and examples. Neither repeats the other.

| Page | Proposition slot | Bundle entry | Outline |
|---|---|---|---|
| The Proposition | — | `classification` → `proposition` | SPOQ in one picture: which slot each page below fills; why the same variant can have different classifications for different diseases or MOIs |
| Variant (VBC) | `subject` | `variants` (VRS Allele; ClinVar / CAID ids) | the variant being classified; other variants the evidence names also live in `variants` |
| Disease (MDE) | `object` | `concepts` (MONDO; a VCEP's own condition is its own concept) | Mendelian Disease Entity; why "don't assume the same condition" |
| Gene | `geneContextQualifier` | `concepts` (HGNC) | gene context; gene-level records (dosage, transcripts) point to it |
| MOI | `modeOfInheritanceQualifier` | `concepts` (HPO inheritance terms) | how MOI changes which codes apply (e.g. monoallelic vs biallelic CLN_AFF cells) |
| Transcript | `transcriptQualifier` (proposed for the next VariantPathogenicityProposition version) | `concepts` (RefSeq NM_) | the transcript the PFD evidence is read against |
| Penetrance | `penetranceQualifier` | inline HPO term | the HPO penetrance terms; relation to the DAFT on the POP code pages |

**Group 2 — How the evidence is structured.**

| Page | Outline |
|---|---|
| Statement | the `Statement` as the `SVCV4` root; classification and score; `specifiedBy` `svcv4:SVCV4:4.0`; `hasEvidenceLines` holds `HOD` and `PFD` |
| Evidence lines | combining vs leaf; `specifiedBy` (`id` / `name` / `description` / `methodType`); scored lines vs ND / NA coded outcomes; direction; links to code pages (§3.4) |
| Data items | the curated structure on a leaf line; `sourceRecords`; data items vs records |
| Records & the bundle | the four sections; keyed by id; JSON Pointers; key rules; what may point to what; `bundleFormat` |

### 7.3 The evidence-depth ladder

The Start-here "problem" page and the guided tour use one ladder. Each rung adds a layer to the
same `Statement`:

| Rung | Adds | A reader can answer |
|---|---|---|
| 0 | `Statement`: proposition, classification, score, `specifiedBy` `svcv4:SVCV4:4.0` | What was concluded, about which variant and condition, by which specification? |
| 1 | `HOD` and `PFD` lines | How much came from human observations vs predictive and functional data? |
| 2 | family and code lines down to the leaf lines | Which codes contributed, and which were ND / NA? |
| 3 | `DataItem`s on the leaf lines | What curated values was each leaf judged on? |
| 4 | collected records in `evidence`, reached by `sourceRecords` | Where did each value come from? |

Whether rungs 0–2 alone are a valid SVCv4 classification under the profile is Q11.

### 7.4 Guided tours — APPROVED

**Decided (Larry, 2026-12-02; was Q13): two tours.**

| Tour | Variant | Why | Codes |
|---|---|---|---|
| Main: `docs/explore/tour.md` | HNF4A c.421del | AD; gnomAD absence, DAFT, epidemiology record, `CaseObservation`, summarized VCEP Statements | 20: POP_FRQ; CLN_AFF with a cell; LOC_PHE and LOC_SEG with a cell; NUL with PRD, FXN, INF and `NUL_INF_PLP` |
| Second: `docs/explore/tour-pfd.md` | FBN1 (example tab) | how PFD selects one family among scored candidates; de novo evidence; a not-applicable line; predictor results | 30 |

Each tour walks its variant down the ladder (§7.3), linking each step to its code page or cell
row. Gaps neither tour covers get short detours to another variant, picked from
`pvs-index.json` once the bundles exist, e.g. MYH7 c.4909G>A for a case looked at but not counted,
and by variant type ATM c.5005+1G>A (canonical splice), FOXG1 c.234_236delGCC (in-frame
deletion), DICER1 c.2T>C (start loss), USH2A c.12295-?_14133+?del (multi-exon deletion). The
tours exist only on the embargo branch until the embargo lifts.

---

## 8. Migration table — APPLIED 2026-12-02 (Task 17)

**Applied** (Larry asked to continue with everything, 2026-12-02). Where the result differs from
the tables below:

- **Rules as documented** has a fourth page, `reference/rules/pfd.md`, beside POP, CLN and LOC. It
  holds the PFD pipeline caps and the SM 7 / 18 / 19 / 20 rules from `workflows/pfd/index.md` and
  `scoring-map/pfd.md`, which no other kept page carried. PFD code pages link to it.
- The rules pages also took the point tables of the retired scoring-map pages, the gates table and
  gene-disease validity gates (from `collecting/curation-activities.md`, `reference/concepts.md`),
  and the classification bands with their posteriors.
- `reference/gks-interop.md` and `reference/cspec-interop.md` stay in Reference (§8.6 "Reference"):
  they hold the GKS version table and the CSpec deliverables, which no other page carries.
- `reference/concepts.md` is retired; its "Specification release" section moved verbatim to the
  end of `reference/specialization.md` (Q17).
- `scoring-map/structuring-case-evidence.md` moved to
  `docs/superpowers/context/2026-09-01-structuring-case-evidence.md`.
- `collecting/curation-activities.md`'s sources table moved to Foundations › Records and the
  bundle.
- Three short "moved" stubs stay at `workflows/case-model.md`, `collecting/index.md` and
  `workflows/hod/cln/cln-aff.md`, because the tracked practice-variant pages (not edited on the
  public branch) link to them. Task 18 can remove them with those pages.
- The site home (`index.md`) is the site root and not in nav; Start here is the first tab.

Every current `mkdocs.yml` nav entry. **Keep** = stays, maybe retitled. **Move** = same content,
new section. **Merge** = content folded into the named page(s), old page removed from nav with a
redirect stub or deleted. **Retire** = removed.

### 8.1 Overview

| Current page | Action | Target | Reason |
|---|---|---|---|
| Home — `index.md` | Move | Start here › What this is | Already the front door; trim the "Start here" list to the new IA. |
| Reviewing this site — `overview/review-guide.md` | Merge | Start here › How to read this site; feedback list → `reference/known-gaps.md` | Written for the July review round; its reading path is superseded by the new IA. |
| SVCv4 Standards in brief — `overview/svcv4-in-brief.md` | Move | Start here › SVCv4 in brief | Still the right primer. |
| How SVCv4 maps to the model — `overview/alignment.md` | Merge | Foundations › Evidence lines; The Proposition; Statement | Its Summary-Table ↔ entity table is the core of Foundations group 2; it still uses ballot-era wording. |
| What this project is — and isn't — `overview/scope.md` | Move | Start here › Classification vs Method model | Still accurate; it is the scope page. |

### 8.2 Collecting the evidence

| Current page | Action | Target | Reason |
|---|---|---|---|
| `collecting/index.md` | Merge | Start here › The problem; Foundations › Evidence lines | The "one shape" story becomes the depth ladder. |
| 1 · Starting curation activities — `collecting/curation-activities.md` | Merge | Foundations › What is being classified (all pages); Foundations › Records & the bundle | VBC / MDE / MOI / gene / transcript are the Proposition's slots and the bundle's `variants` and `concepts` entries; the gates and sources sections go to the POP / CLN code pages. |
| 2 · Population observations — `collecting/population.md` | Merge | code pages `POP`, `POP_FRQ`, `POP_HMZ` | One page per code replaces the narrative. |
| 3 · Case & segregation — `collecting/case/index.md` | Merge | record-type page `CaseObservation`; code pages `CLN`, `LOC` | The Case superset is now a collected record; judged fields moved to leaf data items. The per-code subpages (`collecting/case/cln-*.md`, `loc-*.md`, not in nav) merge into the matching code pages. |
| 4 · Variant Impact — `collecting/variant-impact.md` | Merge | code pages `PFD`, families | The shared pipeline is the PFD subtree itself. |

### 8.3 Workflows

**Decided (Larry, 2026-12-02; was Q9): split the HOD workflow pages.** What gets recorded (case
fields, inputs, gates) folds into the code pages' data-item, cell and record sections. The
scoring tables move to Reference › *Rules as documented*, one page per family (POP, CLN, LOC),
under a banner: "SVCv4 rules as documented in the October 2026 drafts; the rules are owned by the
specification (CSpec), not this model." Code pages link there (§3.2 row 12). When the rules are
published in CSpec, these pages link out to it instead. The PFD variant-type pages move as a
set to Explore › Variant-type pathways, as below.

| Current page | Action | Target | Reason |
|---|---|---|---|
| Workflows overview — `workflows/index.md` | Retire | Explore › Map | The map is the overview. |
| HOD — `workflows/hod/index.md` | Merge | code page `HOD` | One page per code. |
| Population (POP) — `workflows/hod/pop.md` | Merge | code pages `POP`, `POP_FRQ`, `POP_HMZ` | Capture content goes to data-item sections; its SM 3 scoring tables are Method-Model content (see Q9). |
| CLN — `workflows/hod/cln/index.md` | Merge | code page `CLN` | One page per code. |
| CLN_AFF — `workflows/hod/cln/cln-aff.md` | Merge | code page `CLN_AFF` | Same. |
| CLN_DNV — `workflows/hod/cln/cln-dnv.md` | Merge | code page `CLN_DNV` | Same. |
| CLN_ALT — `workflows/hod/cln/cln-alt.md` | Merge | code page `CLN_ALT` | The same-gene and other-gene cells are rows on the `CLN_ALT` page. (The registry's `CLN_ALTV` / `CLN_ALTG` subtotals were removed on 2026-12-09, Q4.) |
| CLN_UAF — `workflows/hod/cln/cln-uaf.md` | Merge | code page `CLN_UAF` | Same. |
| LOC — `workflows/hod/loc/index.md` | Merge | code page `LOC` | Same. |
| LOC_PHE — `workflows/hod/loc/loc-phe.md` | Merge | code page `LOC_PHE`; record-type page `locusPhenotypeRecord` | Gene-level fields now live on the record. |
| LOC_SEG — `workflows/hod/loc/loc-seg.md` | Merge | code page `LOC_SEG` | Same. |
| PFD — `workflows/pfd/index.md` | Merge | code page `PFD`; `x_PRD_EXON_REL`, `x_INF`, `x_FXN` code pages; critical-amino-acid data-item page | Its SM 7 / 18 / 19 / 20 submodule sections map to these nodes. |
| Missense — `workflows/pfd/missense.md` | Move | Explore › Variant-type pathways | Variant types are entry paths, not codes (frameshift reaches `NUL` or `CDS`); they do not fit one code page. Linked from `PFD` and each family page. |
| Nonsense — `workflows/pfd/nonsense.md` | Move | Explore › Variant-type pathways | Same. |
| Frameshift — `workflows/pfd/frameshift.md` | Move | Explore › Variant-type pathways | Same. |
| In-Frame InDel — `workflows/pfd/inframe-indel.md` | Move | Explore › Variant-type pathways | Same. |
| Canonical Splice — `workflows/pfd/canonical-splice.md` | Move | Explore › Variant-type pathways | Same. |
| Intronic & Synonymous — `workflows/pfd/intronic-synonymous.md` | Move | Explore › Variant-type pathways | Same. |
| Exon Deletion — `workflows/pfd/exon-deletion.md` | Move | Explore › Variant-type pathways | Same. |
| Exon Duplication — `workflows/pfd/exon-duplication.md` | Move | Explore › Variant-type pathways | Same. |
| Start Lost — `workflows/pfd/start-lost.md` | Move | Explore › Variant-type pathways | Same. |
| Stop Lost — `workflows/pfd/stop-lost.md` | Move | Explore › Variant-type pathways | Same. |
| Case model & applicability — `workflows/case-model.md` | Move | Reference › Case applicability matrix | Generated reference table; linked from the `CaseObservation` page. `export_case_views.py` writes to this path, so its `DOCS_PAGE` constant moves with it. |

### 8.4 Examples

| Current page | Action | Target | Reason |
|---|---|---|---|
| `examples/practice-variant-set/index.md` | Keep (regenerated) | Practice variants › Catalog | Becomes the filterable catalog (§6.4). |
| The 32 entry pages (`v1-actc1.md` … `v30-ryr1.md`, `pkp2.md`, `example-fbn1.md`) | Keep paths, replace content | Practice variants › bundle pages | Approved: four-ways pages replaced by generated bundle pages at the same URLs. Replacement waits for the embargo (§9). |

### 8.5 Reference

| Current page | Action | Target | Reason |
|---|---|---|---|
| Spec coverage — `reference/spec-alignment.md` | Keep | Reference | Coverage against the SM set is still useful. |
| Workflow scoring map — `reference/scoring-map/index.md` | Merge, then retire | Foundations › Evidence lines (its structural principles); code pages (its per-cell catalogue) | Predates the bundle format (`method.code`, `hasEvidenceItems` + `data`); most of it is rule content. |
| Structuring case evidence — `scoring-map/structuring-case-evidence.md` | Retire | decision record → `docs/superpowers/context/` | The three approaches are settled by the bundle format. |
| Scoring map: Population / Clinical / Locus / PFD (4 pages) | Retire | code pages | Superseded by per-code pages; the point tables are Method-Model content. |
| Summary Table — `reference/summary-table.md` | Merge | Start here › SVCv4 in brief; map page (figure) | Short; restates the hierarchy found elsewhere. |
| Variant-impact pathways — `reference/variant-impact-pathways.md` | Move | Explore › Variant-type pathways (index) | It is already the index for the ten variant-type pages. |
| VA-Spec community profile — `reference/va-spec-profile.md` | Keep | Reference | Needs updating to VA-Spec 1.1.0 final (it still describes the ballot shape). |
| Specialization & the registry — `reference/specialization.md` | Keep, unchanged | Reference | Customizing the SVCv4 rules is held back for now (§12, Q17). The page stays where it is; the explorer work does not touch it, draw on it or link to it. |
| Core concepts — `reference/concepts.md` | Merge | Foundations › What is being classified (VBC, MDE, Gene, MOI); building blocks (the rest) | VBC, MDE, Gene and MOI become Foundations pages. Zygosity & phase and Case go to the Case record-type page; Cohort Allele Frequency to the gnomAD record type; DAFT to its data-item type; Gene-Disease Validity to its record type; Specification release stays out of scope (§12, Q17). |
| Glossary — `reference/glossary.md` | Keep | Reference | Still needed; entries link to building-block pages. |
| Presentations — `reference/presentations.md` | Keep | Reference | Unchanged. |
| Credits & acknowledgements — `reference/credits.md` | Keep | Reference | Unchanged. |

### 8.6 Pages that exist but are not in nav

| Page | Proposal | Reason |
|---|---|---|
| `reference/known-gaps.md` | Add to Reference | The draft IA lists it; it holds the backlog. |
| `reference/schemas.md` | Add to Reference, with the bundle schema versions | The draft IA lists schemas. |
| `reference/model.md` (mkdocstrings) | Add to Reference as "Python API" | Implementers need it. |
| `reference/evidence-structures.md` | Merge into data-item and record-type pages | It catalogues the same structures one model at a time. |
| `reference/scoring.md` | Add to Reference, marked non-authoritative | Documents the reference scorer used for the re-checks. |
| `reference/gks-interop.md`, `reference/cspec-interop.md` | Merge into Start here › Classification vs Method model; Reference | Short; overlap with `scope.md`; GKS page still cites the ballot version. |
| `reference/contributing.md` | Add to Reference | Developer setup, including how to run the generator. |

### 8.7 Proposed nav (applied; the final nav is in `mkdocs.yml`)

```yaml
nav:
  - Start here: [what this is, who it's for, the problem, SVCv4 in brief,
                 Classification vs Method model, how to read this site]
  - Foundations:
      - What is being classified: [The Proposition, Variant (VBC), Disease (MDE),
                                   Gene, MOI, Transcript, Penetrance]
      - How the evidence is structured: [Statement, Evidence lines, Data items,
                                         Records & the bundle]
  - Explore:
      - Map: explore/index.md
      - Guided tour: explore/tour.md
      - Codes: explore/codes/…          # generated, listed by the generator
      - Building blocks: explore/blocks/…
      - Variant-type pathways: …        # the ten PFD pages
  - Practice variants: [catalog, 32 bundle pages]
  - Reference: [registry & configuration, specialization & the registry (unchanged, Q17),
                rules as documented (POP, CLN, LOC),
                VA-Spec profile, schemas, Python API, case applicability matrix,
                spec coverage, glossary, known gaps, presentations, credits, contributing]
```

The 53 code pages are too many for a sidebar. The generator writes an `explore/codes/index.md`
grouped by family; nav lists only that index, and code pages are reached through the map, the
index and breadcrumbs (MkDocs reports them as "not in nav", which is not a strict-mode failure).

---

## 9. Testing and CI — IMPLEMENTED 2026-12-02 — awaiting Larry's review

| Check | Where | Fails when |
|---|---|---|
| Strict build | `docs.yml`: `uv run mkdocs build --strict` (exists) | a broken link, a missing page, a bad nav entry |
| Anchor links | add `validation: {anchors: warn}` to `mkdocs.yml` | a link to a missing heading or block anchor (strict turns the warning into a failure) |
| Tree drift | `ci.yml`: `uv run python scripts/export_explorer.py --check` (**added on this branch**) and `tests/test_export_explorer.py` | `docs/_generated/explorer-tree.json` differs from the registry |
| Page drift | the same `--check`, extended to every generated page and `pvs-index.json` | a committed generated file differs from a fresh run |
| Bundle validation | `scripts/validate_bundles.py`, run in CI on the embargo branch only | unknown `bundleFormat`; envelope schema fails; a key ≠ `id`; a key contains `/` or `~`; a pointer does not resolve; a `Statement` fails upstream VA-Spec 1.1.0; a `specifiedBy.id` neither resolves in the registry nor is on the page-minted list; a scored line has an `evidenceOutcome` or a `name` other than `CODE(score)`; an ND / NA line has a score or a `name`; sums, caps or class disagree with the reference scorer |
| Code links, forward | `validate_bundles.py` and the generator | a `specifiedBy.id` in a bundle has no code page to link to |
| Code links, back | generator unit test, plus `--check` on the embargo branch | a code page's "In practice" rows are not exactly the `pvs-index.json` lines with that id; one is missing, one extra, or one duplicated |
| Line anchors | strict build with `validation: {anchors: warn}` | a back reference points at a line anchor that is not on the bundle page |
| Code search | `tests/test_search_tokens.py`, which runs the built `search_index.json` | a search for `CLN_AFF`, or for `svcv4:CLN_AFF:4.0`, does not return `explore/codes/CLN_AFF/` (sampled over every code page) |
| Unused entries | the same script, as a warning | an entry in `variants`, `concepts` or `evidence` that nothing points to |
| Migrations | `tests/test_bundle_migrations.py` on synthetic bundles | a migration is not idempotent or does not reach the target schema |
| Generator units | tests for page rendering on a small synthetic bundle (not PVS data) | section order, markers, Compact rendering, anchors |
| Map widget | the static list is checked by the strict build; the script has no build-time test | — |
| Lint | `ruff check` / `ruff format --check` (exists) | style |

Generated pages start with an HTML comment, `<!-- generated by scripts/export_explorer.py; do
not edit -->`.

---

## 10. Branches and the embargo — IMPLEMENTED 2026-12-02; bundles cleared 2026-12-03

The November 2026 SVCv4 Supplementary Materials are under an ACMG embargo. The bundles are
derived from them.

| Content | Branch | Pushed? |
|---|---|---|
| Generator code, `explorer-tree.json`, page templates, map widget, Start here and Foundations prose with no PVS values, building-block and code pages generated **without** bundles | `docs/explorer-design` and follow-ups | Yes |
| `bundle.json`, `notes.md`, `pvs-index.json`, generated bundle pages, "in practice" sections, the guided tour, the catalog's class column, the map's variant overlay | a local branch, e.g. `local/explorer-bundles`, rebased onto the structure branch | **No**, until the embargo lifts |

Rules:

1. With no bundles present, the generator renders "in practice" as *Practice examples not yet
   published* — a different marker from *no practice example yet*, so the public build never
   claims a code is unexercised.
2. A `pre-push` hook (`scripts/hooks/pre-push`, installed by hand) refuses a push to `origin`
   when the pushed commits add or change `examples/practice-variant-set/*/bundle.json`,
   `*/notes.md` or `docs/_generated/pvs-index.json`.
3. The current four-ways pages stay as they are on `main` until the embargo lifts; the bundle
   pages replace them in one change after that.
4. Nothing copies SM text into prose; bundle `notes.md` paraphrases and cites the SM by number.

**2026-12-03:** the maintainer cleared the practice-variant bundles for publication; the SM
documents themselves remain under embargo (no links, no long quotes). The local/public
two-worktree split above is no longer needed for the bundles: they, `notes.md`, the generated
variant pages, the catalog and the tours go public on `docs/pvs-bundles`, which also retires
the older per-variant files (rule 3). Rule 1's marker stays as a fallback for a build with no
bundles. Rule 2's `pre-push` hook still refuses a push that adds or changes the bundles, so it
has to be retired or bypassed by hand before that branch is pushed. Rule 4 still holds.

---

## 11. Open questions for Larry

1. ~~**`PFD_ROUTER`.**~~ **Decided 2026-12-03: folded into PFD; routing data on
   `variantConsequence`.** `PFD`'s params carry the route map (entry type to families) and the
   gates per entry type; the families are `PFD`'s children.
2. ~~**Combination-cap nodes.**~~ **Decided 2026-12-03: every bundle carries these lines; no
   longer provisional.** `MIS_PRD_FXN` (15 bundles), `NUL_PRD_FXN` (6), `CDS_PRD_FXN` (5),
   `SPL_PRD_SPA` (22) and `SPL_PRD_SPA_FXN` (22) each have a scored line under every family
   line of their family.
3. ~~**Cells beneath leaf codes.**~~ **Decided 2026-12-02:** rows on the leaf's page, 53 code
   pages (§3.1).
4. ~~**Group vs position.**~~ **Decided 2026-12-03: counting codes are rollups (sum with cap) by
   tree position; count × points sits on the case-type cells; the CLN_AFF_MONO/BIAL subtotal
   layer is removed.** `CLN_AFF`, `CLN_UAF`, `CLN_ALT`, `CLN_DNV` and `LOC_SEG` keep their
   `methodType` names (Q16 is open); their patterns' group is now `rollup`. Each keeps only the
   gates that apply to it as a whole (`CLN_AFF`: MOI and the `POP_FRQ` score; `LOC_SEG`: MOI and
   non-segregation); the fields the cells read are listed on the cells (`Ruleset.data_items`).
   The mode of inheritance picks the monoallelic or biallelic cells of `CLN_AFF` (its `moi` gate
   and `mono_table` / `biallelic_table` params). Every node's group now matches its position.
   2026-12-09: the `CLN_ALTV` / `CLN_ALTG` subtotal layer was removed too; `CLN_ALT`'s cells
   split by where the alternate variant lies (same gene or other gene), stated in each cell's
   description. No subtotal nodes remain.
5. **Page-minted codes.** Register `NUL_INF_PLP`, `SPL_INF_PLP`, `MIS_INF_PLP_SAME_AA` and the
   like, or keep them as *not in registry* pages?
6. **Type keys.** Which bundle field names a data item's type (its profile name), and which names
   a record's type when the record is a plain `DataItem` (epidemiology, `locusPhenotypeRecord`)?
7. ~~**Two data-item vocabularies.**~~ **Decided 2026-12-02: the bundle names win**; registry
   inputs become paths into the bundle structure (§4.3).
8. ~~**"What it means" prose.**~~ **Decided 2026-12-02:** one-line description in the registry
   for all 91 nodes; teaching prose in sidecars (§3.1).
9. ~~**Workflow pages.**~~ **Decided 2026-12-02:** split; capture content into code pages,
   scoring tables to Reference › Rules as documented (§8.3).
10. **Bundle format start.** Is the 2026-11-26 shape `0.1.0`? Does `transcriptQualifier` (not in
    `VariantPathogenicityProposition` 1.1.0) go in with a validator exception?
11. **Minimum valid classification.** Is a `Statement` with lines but no data items (ladder rungs
    0–2) a valid SVCv4 classification under the profile, or only a summary?
12. **Upstream VA-Spec schemas.** Vendor a pinned copy of VA-Spec 1.1.0 under `schemas/vendor/`,
    or fetch it in CI?
13. ~~**Guided tour.**~~ **Decided 2026-12-02:** HNF4A main tour plus an FBN1 PFD tour (§7.4).
14. **Ballot-era wording.** Several kept pages (`va-spec-profile.md`, `gks-interop.md`,
    `glossary.md`, `collecting/index.md`) still describe the 1.1.0 ballot shape. Fix them in this
    refactor or separately?
15. **Code page paths.** Flat `explore/codes/<CODE>.md` (proposed) or nested by tree position?
16. **`methodType` names.** The registry's patterns are named like
    `affected-observation-assessment`; the bundles' `specifiedBy.methodType` values are
    `count_times_points`, `range_lookup`, `sum_with_cap`. Which set does the profile publish, and
    does the other become a mapping? (Same kind of drift as Q7.)

## 12. Defaults taken 2026-12-02 — revisit

Larry asked to continue with everything (2026-12-02). These open questions were settled with the
defaults below so the build can proceed. Each can be changed later; the plan notes where.

| Q | Default | Why |
|---|---|---|
| 1 `PFD_ROUTER` | Superseded 2026-12-03 (decided, §11): folded into `PFD`; the routing data is on `variantConsequence`. Before that it was hidden on the map and given no page. | The shared doc collapsed it into PFD on 2026-11-04. |
| 2 Combination-cap nodes | Own code pages. Bundles carry these lines (e.g. `NUL_PRD_FXN`, `SPL_PRD_SPA_FXN`). Decided 2026-12-03 (§11): no longer provisional. | They are lines with their own `specifiedBy.id`. |
| 4 Group vs position | Combining / leaf by position; the pattern's group shown as a small badge. Decided 2026-12-03 (§11): the counting codes are rollups, so group and position agree. | Position is what a reader sees in a bundle. |
| 5 Page-minted codes | Shown as rows (beneath a leaf) or pages with the *not in registry* marker; not added to the registry yet. | Adding codes to the registry is a specification decision. |
| 6 Type keys | Data-item type = `DataItem.name`. Record type = `type`, or `name` when `type` is `DataItem` (e.g. `epidemiologyRecord`). Concept type = `conceptType`, else `MappableConcept`. | These are what the 32 bundles use. |
| 10 Bundle format | The 2026-11-26 shape is `0.1.0`. `transcriptQualifier` is set aside by the validator before the upstream Statement check. | `validate_bundles.py`: 32/32 pass. |
| 11 Minimum classification | Deferred; the depth ladder (§7.3) describes the rungs without ruling on validity. | Not needed for the build. |
| 12 Upstream schemas | Vendored: a pinned copy of the GKS 1.1.0 schemas under `schemas/vendor/gks/` (gkm-core, va-spec, vrs, cat-vrs). | CI must not depend on a sibling checkout. |
| 14 Ballot-era wording | A separate task after the explorer lands. | Keeps this change reviewable. |
| 15 Code page paths | Flat, `explore/codes/<CODE>.md`. | URLs survive tree moves. |
| 16 `methodType` names | Code pages show both (registry pattern; bundle `methodType`). | Needs a profile decision. |
| 17 Customizing the rules | Out of scope for now (Larry, 2026-12-02). No derived-specification (`<group>-svcv4`) content: no override sections on code pages, no derived-id links, no Foundations page on namespaces, no examples. Only master `svcv4:<CODE>:4.0` ids are linked; any other id is left as plain text. The registry's existing derived-specification model is untouched. | Held back until the rules-customization work is ready to publish. |

Also decided 2026-12-02 (Larry): POP_HMZ carries one `homozygoteTally` per line: `count`, plus
optional `observations` (zygosity, group, karyotypicSex) when individuals are recorded. Recovery
validation: 32/32 bundles pass; 9 gnomAD `locusCount` values (required by VA-Spec) are placeholders
pending a gnomAD lookup.
