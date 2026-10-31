# Supplemental Materials Refresh (release Nov 16, 2026) — Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.
> Phases C–E get task-level detail only after Phase B's change register exists. Until then nobody knows what changed, so writing those tasks now would be guessing.

**Goal:**
- Ingest the updated SVCv4 Supplemental Materials (SMs) from Larry's Google Drive folder and work out exactly what changed.
- Carry those changes into the model, rules, codes, docs site and the shared author docs.
- Hold all public-facing changes on a **local-only branch** that is ready to push on **Nov 16, 2026**, when the updated SMs may be linked publicly.

**Architecture:**
- **Analysis (Phases A–B):** stays in the gitignored `source-material/`. Nothing unreleased reaches git or the published site early.
- **Changes to repo files (Phase D):** go on the local branch `docs/sm-2026-11-refresh`. It is cut from `main` *after* the `aacc-svc` namespace change lands (companion plan `2026-10-29-aacc-svc-namespace.md`), so the two efforts don't collide.
- **Release (Phase E):** swaps the link-outs, rebases, builds strict, and pushes.

**Tech Stack:** Google Drive connector (or `curl …/export?format=txt` for link-shared docs), `git diff --no-index --word-diff`, Python/pytest, MkDocs strict, Claude Docs MCP.

---

## Constraints

1. **No public link to the new SM docs before Nov 16.** `docs/reference/spec-alignment.md` keeps its 20 current link-outs until Phase E.
2. **Nothing unreleased is pushed.** The branch is never pushed before release; Phase A.2 adds a guard for this.
3. **Verbatim SM text stays out of git.** This is the same rule as the 2026-08 ingestion: text lives only under the gitignored `source-material/`.
4. **The shared author docs are read by other people.** Editing them follows the per-change decision made at triage (Phase C).

## Branches in play (as of 2026-10-29)

| Branch / worktree | State | Relation to this plan |
|---|---|---|
| `feat/svcv4-namespace-ids` (main checkout) | uncommitted | Lands first, after its namespace rework |
| `docs/svcv4-gkm-profile-design` (worktree `gkm-profile`) | Phase 1 uncommitted | Independent. Any change it needs from the SMs is logged in the register and done after rebase |
| `docs/sm-2026-11-refresh` | **to create** | This plan's branch, local only |

---

## Phase A: Access and ingestion

### A.1 Access (blocked: needs Larry)

- [ ] Larry reconnects the **Google Drive** connector in claude.ai connector settings. It currently returns "needs you to sign in again". If Google Docs reading is wanted too, reconnect that connector as well.
- [ ] Larry sends the **folder link**. Searching Drive by folder is unreliable (see the 2026-08 notes), so direct ids are better.
- [ ] Fallback if the docs are link-shared: `curl -L "https://docs.google.com/document/d/<ID>/export?format=txt"`. This gave verbatim text, including tables, last time.

### A.2 Create the branch with a push guard

The branch is cut from main once the namespace Chunk 1 has merged. If it is needed sooner, cut it from main and rebase later.

```bash
git switch -c docs/sm-2026-11-refresh main
git config branch.docs/sm-2026-11-refresh.pushRemote no-push-until-2026-11-16   # any push fails
```

Remove the guard in Phase E with `git config --unset branch.docs/sm-2026-11-refresh.pushRemote`.

Back up the local-only branch from time to time. The bundle goes outside the repo, so it is never committed:

`git bundle create ~/Backups/svcv4-sm-refresh-$(date +%F).bundle docs/sm-2026-11-refresh`

### A.3 Ingest into a new snapshot that sits beside the old one

- [ ] Create `source-material/svcv4-supplements-2026-11/` (gitignored) and copy the existing layout into it:
  - `SM##-<slug>.txt`, verbatim, one per supplement
  - `raw/<docId>.txt`
  - `figures/`, holding embedded images where the export drops them (see the old INDEX "verbatim-capture gaps")
  - `INDEX.md`, with columns SM, title, codes, file, docId, **modifiedTime**, **revisionId**, and **status vs 2026-08**: unchanged / changed / new / removed
- [ ] Check specifically:
  - Is **SM 17 (Non-Coding)** present now?
  - Has the **Workflow Images** folder (`1dMjLBmXo4dtIZA2PItWNvnAHiRyfvapG`) been filled?
  - Are there any SMs that are new or renumbered?
- [ ] Leave `source-material/svcv4-supplements/` (the 2026-08 snapshot) untouched. It is the baseline for the diff.

---

## Phase B: Diff and change register

### B.1 Mechanical diff, per SM

```bash
cd source-material
for f in svcv4-supplements-2026-11/SM*.txt; do
  old="svcv4-supplements/$(basename "$f")"
  [ -f "$old" ] && git diff --no-index --word-diff=plain --stat "$old" "$f"
done
git diff --no-index --word-diff=plain svcv4-supplements/SM03-population-frequency.txt \
  svcv4-supplements-2026-11/SM03-population-frequency.txt > svcv4-supplements-2026-11/diffs/SM03.diff
```

If a renamed slug breaks the pairing, pair files by SM number. Write one `diffs/SM##.diff` per changed SM.

### B.2 Change register

Write `source-material/svcv4-supplements-2026-11/CHANGES.md` (gitignored), with **one row per substantive change** and a separate tally of editorial-only edits.

| Column | Values |
|---|---|
| id | `SM03-01`, … |
| SM / section | |
| kind | **value** (points, thresholds, bands, caps) · **structure** (code or case type added, removed or renamed; table reshaped) · **rule logic** (gating, exclusivity, order) · **new content** · **removed** · **editorial** |
| old → new | paraphrase plus the section reference. No long verbatim quotes |
| codes affected | e.g. `POP_FRQ`, `CLN_AFF_MONO_*` |
| impact targets | tick each that applies (see the B.3 map) |
| proposed action | |
| decision | filled in at Phase C |

### B.3 Impact map: where each SM lands in this repo

Use it to fill "impact targets". Every row also implies the same SM's row in `docs/reference/spec-alignment.md`, and its link-out at release.

| SM | Codes | Model / rules (`src/svcv4_model/`) | Docs site | Author doc tabs (lead-in VzqSF…) |
|---|---|---|---|---|
| 1 | bands, glossary | classification bands; `concepts.md` | getting-started roll-up pages | main tab |
| 2 | v3→v4 crosswalk | — | `spec-alignment.md`, overview | main tab |
| 3 | POP_FRQ, POP_HMZ | `assessment.py` POP rulesets; DAFT config | `workflows/hod/pop/*`, `reference/population-*.md` | POP_FRQ, POP_HMZ |
| 4 | CLN_AFF/UAF/DNV/ALT/CCS | Case model (`case.py`), CLN case-type cells, scoring | `workflows/hod/cln/*` | CLN_* (5 tabs) |
| 5 | LOC_PHE, LOC_SEG | Case model, LOC cells | `workflows/hod/loc/*` | LOC_PHE, LOC_SEG |
| 6 | MIS_* (+SPL dual path) | `InsilicoPredictorConfig` (SM 6 Fig 2 bands) | `workflows/pfd/mis/*` | MIS_PRD_INIT_INSILICO |
| 7 | critical amino acids | MIS_INF motif award (#108) | MIS pages | MIS_INF |
| 8–10, 13–16 | NUL_*, CDS_* | PFD initial-points tables, `variant-impact-pathways.md` | `workflows/pfd/{nul,cds}/*` | NUL/CDS_PRD_INIT, x_INF |
| 11–12 | SPL_* | SPL tree, SPL_SPA | `workflows/pfd/spl/*` | SPL_PRD_INIT and SPL_SPA |
| 17 | non-coding (if released) | new family? | new pages | new tab? |
| 18 | x_PRD_EXON_REL | mechanism × exon-relevance matrix | mechanism page | x_PRD_EXON_REL |
| 19 | x_INF | MIS_INF five-group model (#107) | INF pages | MIS_INF, x_INF |
| 20 | x_FXN, SPL_SPA | functional-assay config | FXN pages | x_FXN |
| 21 | MDE policy | aggregation | concepts | main tab |

Also check, for every change:
- the 33 practice-variant fixtures (`examples/practice-variant-set/`), where any value change can move a score or a class;
- the decks (`docs/presentations/`, author deck PB4W…);
- the evidence summary (817Va…);
- the GKM profile spec.

### B.4 Summary for Larry

- [ ] A one-page digest covering:
  - counts by kind;
  - the top changes that alter scores or classes;
  - the codes added, removed or renamed;
  - which practice variants change class;
  - SM 17 and image status.

  This is shown in chat, and as a Claude doc only if Larry wants to share it.

---

## Phase C: Triage (with Larry)

- [ ] Go through `CHANGES.md` and record a decision on each row:
  - apply now on the branch;
  - apply after release;
  - question for the SM authors;
  - no change needed.
- [ ] Decide how to handle the **author doc tabs**.
  - Recommended: update them now. They are shared privately with the people who already have the new SMs, and they exist to be current. Mark each updated tab "updated to the Nov 2026 SM drafts".
  - The alternative is to hold the edits until Nov 16.
- [ ] Decide whether the Nov 16 release is master `aacc-svc:4.0` or `4.1`. This is namespace-plan Q4.
- [ ] Expand Phase D into task-level steps (TDD per model change) from the rows marked "apply now", grouped into the slices below.

---

## Phase D: Apply on `docs/sm-2026-11-refresh` (one slice, one commit)

Slice order: cross-cutting first, then by family so each slice can be reviewed on its own.

1. **Cross-cutting**: SM 1, 2, 21. Bands, glossary, crosswalk, MDE policy.
2. **POP**: SM 3.
3. **CLN**: SM 4.
4. **LOC**: SM 5.
5. **MIS**: SM 6, 7, 18, 19, 20.
6. **NUL/CDS**: SM 8–10, 13–16.
7. **SPL**: SM 11, 12.
8. **SM 17**, if released.
9. **Fixtures and examples**: regenerate, re-score, and record every class change in the PR description.
10. **Author doc tabs and decks**, per the Phase C decision. These don't need a commit, but each one needs a log line in `CHANGES.md`.

Each slice follows the same steps:
1. Write failing tests for the value, rule or structure changes.
2. Implement them.
3. Run `uv run pytest -q` and `uv run python scripts/export_schemas.py`.
4. Update the docs pages.
5. Run `uv run mkdocs build --strict`.
6. Update the slice's rows in `spec-alignment.md`, leaving the links alone.
7. Commit.

Wording rule for docs pages before release: describe the *rule*, and don't cite the new SM by link. Where a page currently says "per SM n", that stays true.

---

## Phase E: Release (on or after Nov 16, once Larry confirms the SMs are final and shareable)

- [ ] Re-ingest the **final** SMs into `svcv4-supplements-2026-11/`. Diff them against the Phase A snapshot and apply any late changes.
- [ ] Swap the 20 link-outs in `docs/reference/spec-alignment.md`, and any other SM links (`grep -rn 'docs.google.com/document' docs`), to the final doc ids. Add SM 17 if it has been released.
- [ ] Make the 2026-11 snapshot canonical by replacing `source-material/svcv4-supplements/`. Archive the 2026-08 snapshot as `svcv4-supplements-2026-08/`.
- [ ] Rebase onto main, then run `uv run pytest -q && uv run mkdocs build --strict`.
- [ ] Remove the push guard, push, and open a PR. The PR body lists the register's applied rows and the fixture class changes.
- [ ] Update the memories `project_review_readiness` (the SM ingestion facts) and the new SM-refresh memory.
