# `aacc-svc:4.0` Namespace and Versioning — Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the specification namespace scheme everywhere with `aacc-svc:4.0` for the master and `<group>-svc:<own version>` for derived specifications. Keep "SVCv4" and "SVC v4.0" as human shorthand in prose.

**Architecture:** Branch `feat/svcv4-namespace-ids` already holds an uncommitted `Specification` model:
- a master release with no base;
- derived releases with independent versions, each pinned to one master release by `base`;
- two levels at most.

This plan keeps that model and changes only the identifiers and their rules. Downstream copies are then moved to the new ids: fixtures, the GKM-profile worktree, the docs site, and the shared Claude docs.

**Tech Stack:** Python 3 / Pydantic v2 (`src/svcv4_model`), pytest, `scripts/export_schemas.py`, MkDocs (`strict: true`), Claude Docs MCP.

---

## Decisions this plan implements

| # | Decision | Source |
|---|---|---|
| D1 | The master namespace is **`aacc-svc`** and the first master release is **`4.0`**. The specification id is `aacc-svc:4.0`; a ruleset id looks like `aacc-svc:POP_FRQ:4.0`. | Larry, 2026-10-29 |
| D2 | **SVC** = ACMG/AMP/CAP/ClinGen Sequence Variant Classification. **AACC** = the four authorizing groups: ACMG, AMP, CAP and ClinGen. | Larry, 2026-10-29 |
| D3 | A derived namespace is `<group tokens>-svc`, all lowercase, e.g. `vcep-hl-svc` (ClinGen Hearing Loss VCEP). The `-svc` suffix tells a human that it derives from SVC. | Larry, 2026-10-29 |
| D4 | A derived version is **independent** of the master version and starts at `1.0`. Each derived release pins exactly one master release in `base` (e.g. `vcep-hl-svc:1.0` → `aacc-svc:4.0`). Moving to a new master release means issuing a new derived release. | Larry, 2026-10-29 |
| D5 | "SVCv4", "SVC v4.0" and "svcv4" stay as human shorthand in prose, titles, the package name `svcv4_model`, class names (`Svcv4EvidenceLine`), and the root code `SVCV4`. **Only identifiers change.** | Recommended; see open question Q2 |
| D6 | `aacc-svc` is reserved: no derived namespace may be `aacc-svc` or start with `aacc-`. | Needed because `aacc-svc` itself matches `<tokens>-svc` |
| D7 | **The namespace names the guideline family, and the version carries the major.** The namespace stays `aacc-svc` across major versions. Releases are `aacc-svc:4.0`, `aacc-svc:4.1`, `aacc-svc:4.2`, … The human label **"SVCv4"** means *the 4.x line*: in prose it refers to the current 4.x release, not 4.0 specifically. | Larry, 2026-10-30 |
| D8 | **Records always cite the exact release; prose may use the label.** A `specifiedBy.id`, a `Specification.base`, a fixture or an evidence line carries the full `aacc-svc:<CODE>:4.x` or `aacc-svc:4.x`, never "SVCv4". Docs may say "SVCv4" when no particular release matters. | Follows from D7 |
| D9 | The earlier major version can later be expressed in the same namespace, e.g. `aacc-svc:3.0` = "SVCv3". **Caveat:** the 2015 guideline (Richards et al.) was ACMG/AMP only, not CAP or ClinGen, and VA-Spec already has its own `acmg-2015` profile. Whether v3 should live under `aacc-svc` or keep its own name is for later. Nothing in this plan models v3. | Larry, 2026-10-30 (optional) |

### Open questions (raise before or during Chunk 1)

- ~~**Q1.** `aacc-svc` vs `acmg-svc`.~~ Resolved 2026-10-30: **`aacc-svc`**.
- ~~**Q2.**~~ Resolved 2026-10-30: keep `SVCV4`. Was: should the root code stay `SVCV4`, giving `aacc-svc:SVCV4:4.0`, or become `SVC`, giving `aacc-svc:SVC:4.0`?
  - Recommendation: keep `SVCV4` for now. The authors know it, and renaming a code is a change authors have to see.
- ~~**Q3.**~~ Resolved 2026-10-30: `vcep-cm-svc`. Was: which example name should replace the MYH7 example spec `myh7-svcv4`?
  - This plan uses `vcep-cm-svc` (ClinGen Cardiomyopathy VCEP, which covers MYH7). Swap it if a different group is the better example.
- ~~**Q4.**~~ Resolved 2026-10-30: **4.0**. Was: does the finalized Nov 16 Supplemental Materials release equal master `4.0`, or should it be `4.1`, with the pilot drafts as 4.0?
  - Presumed **4.0**. Larry spoke of 4.1 and 4.2 as later releases, and nothing has been published under 4.0 yet. See the companion plan `2026-10-29-sm-refresh-nov16.md`.
- **Q5.** In a new master release such as 4.1, does *every* code get a 4.1 id (`aacc-svc:POP_FRQ:4.1`, even if POP_FRQ is unchanged), or do unchanged codes keep their 4.0 id?
  - Recommendation: **every code carries its release's version.** A reader of `aacc-svc:POP_FRQ:4.1` then knows the release without a lookup, and the registry stays one flat set per release.
  - "Unchanged since 4.0" becomes a fact recorded in the release notes or registry, not something read from the id.
  - This matches how the branch already builds ids: `make_ruleset_id(namespace, code, version)`, with version = the release. So nothing changes in Chunk 1.

### Where the old forms live (inventory taken 2026-10-29)

| Form | Where | Notes |
|---|---|---|
| `svcv4` / `1.0` / `<scope>-svcv4` | `src/svcv4_model/assessment.py`, `config.py`, `__init__.py`; `tests/test_assessment.py`, `tests/test_config.py`; `schemas/json/{Ruleset,Specification,InfGroup,InformativeVariantsConfig}.schema.json`; `docs/reference/specialization.md` | Uncommitted on `feat/svcv4-namespace-ids` |
| `svc:<CODE>:4.0` | `main` (PR #96); worktree `gkm-profile` (33 fixtures + tests + spec, uncommitted); `docs/reference/population-{frequency,homozygote}-assessment.md` (untracked) | One token from the target (`svc` → `aacc-svc`) |
| `"code": "svcv4:baseline"` | 33 `examples/practice-variant-set/*/classification*.json` on main; `docs/examples/practice-variant-set/*.md` | Already replaced in the gkm-profile worktree (Phase 1) |
| `svcv4:SVCV4` | `docs/presentations/svcv4-deck-20min.html` | 2 hits |
| Prose "svcv4 release 1.0", "hl-svcv4" | Claude doc lead-in + 16 rule tabs (https://claude.ai/artifact/VzqSFfGUh4XxdWJZzvdymP); author deck https://claude.ai/artifact/PB4WSpH86LFJK6j4EuW5vT; evidence summary https://claude.ai/artifact/817Va2LXiKuFJRR15BNzQf | Shared with reviewers; edit only with approval (Chunk 4) |

**Leave alone:** historical plans and context under `docs/superpowers/{plans,context}/`, and `x-svcv4-*` JSON-Schema annotation keys, which are vendor extensions and not namespaces.

---

## Chunk 1: Model (`feat/svcv4-namespace-ids`, main checkout)

**Files:**
- Modify: `src/svcv4_model/assessment.py` (header docstring lines 14–20; constants lines 48–66; `Specification` lines 97–145; `make_ruleset_id` docstring line 193; example derived spec lines 1207–1235)
- Modify: `src/svcv4_model/config.py:7` (docstring example)
- Modify: `tests/test_assessment.py:40-115` and the `hl_spec` fixture
- Modify: `tests/test_config.py:28-29`
- Regenerate: `schemas/json/*.schema.json`

### Task 1.1: Update the tests to the new ids (they should fail)

- [x] **Step 1: Edit the tests in `tests/test_assessment.py`**

```python
def test_id_round_trips() -> None:
    rid = make_ruleset_id("vcep-cm-svc", "MIS_PRD_INIT_INSILICO", "1.0")
    assert rid == "vcep-cm-svc:MIS_PRD_INIT_INSILICO:1.0"
    assert parse_ruleset_id(rid) == ("vcep-cm-svc", "MIS_PRD_INIT_INSILICO", "1.0")


def test_master_ids_default_to_aacc_svc_4_0() -> None:
    assert make_ruleset_id(MASTER_NAMESPACE, "POP_FRQ") == "aacc-svc:POP_FRQ:4.0"
    assert MASTER_NAMESPACE == "aacc-svc" and MASTER_VERSION == "4.0"


@pytest.mark.parametrize(
    "namespace",
    [
        "svc", "svcv4", "hl-svcv4", "svc-gene-MYH7", "VCEP-hl-svc", "vcep_hl_svc",
        "svc-hl", "-svc", "vcep--hl-svc", "aacc-hl-svc",  # aacc- is reserved
    ],
)
def test_bad_namespace_is_rejected(namespace: str) -> None:
    with pytest.raises(ValueError):
        parse_ruleset_id(f"{namespace}:POP:1.0")


def test_master_namespace_cannot_be_a_derived_one() -> None:
    with pytest.raises(ValueError):
        Specification(namespace="aacc-svc", version="1.0", base="aacc-svc:4.0")


def test_master_specification_is_registered() -> None:
    master = SPECIFICATIONS["aacc-svc:4.0"]
    assert master.namespace == "aacc-svc" and master.version == "4.0"
    assert master.base is None


def test_derived_version_is_independent_of_the_master() -> None:
    cm = SPECIFICATIONS["vcep-cm-svc:1.0"]
    assert cm.version == "1.0" and cm.base == "aacc-svc:4.0"
```

Replace every remaining `svcv4:<X>:1.0` in the file with `aacc-svc:<X>:4.0`, every `svcv4:1.0` with `aacc-svc:4.0`, `myh7-svcv4` with `vcep-cm-svc`, `hl-svcv4` with `vcep-hl-svc`, and `test-hl-svcv4` with `test-hl-svc`. Derived versions stay at `1.0`.

Also delete the old `test_derived_specification_links_to_a_master_release`, which `test_derived_version_is_independent_of_the_master` replaces.

- [x] **Step 2: Edit `tests/test_config.py:28-29`**

```python
BASELINE_ID = "aacc-svc:MIS_PRD_INIT_INSILICO:4.0"
MYH7_ID = "vcep-cm-svc:MIS_PRD_INIT_INSILICO:1.0"
```

- [x] **Step 3: Run the tests and confirm they fail**

Run: `uv run pytest tests/test_assessment.py tests/test_config.py -q`
Expected: FAIL. `MASTER_NAMESPACE` is still `svcv4`, and `KeyError: 'aacc-svc:4.0'`.

### Task 1.2: Implement

- [x] **Step 1: Change the constants and the namespace check in `assessment.py`**

```python
MASTER_NAMESPACE = "aacc-svc"
MASTER_VERSION = "4.0"
# derived: lowercase group tokens joined by single hyphens, ending in -svc (e.g. vcep-hl-svc);
# the aacc- prefix is reserved for the master
_DERIVED_NAMESPACE = re.compile(r"^(?!aacc-)[a-z0-9]+(?:-[a-z0-9]+)*-svc$")


def _check_namespace(namespace: str) -> str:
    if namespace != MASTER_NAMESPACE and not _DERIVED_NAMESPACE.match(namespace):
        raise ValueError(
            f"namespace '{namespace}' must be '{MASTER_NAMESPACE}' (master) or "
            "'<group>-svc' with lowercase tokens, e.g. 'vcep-hl-svc' (derived)"
        )
    return namespace
```

`_check_version`: change the example in the error message to `'4.0'`.

- [x] **Step 2: Rewrite the prose in the module docstring (lines 14–20), the `Specification` docstring and field descriptions, and the `make_ruleset_id` docstring**

Use the D1–D4 wording:
- "`aacc-svc` is the reserved master namespace (release `4.0`)."
- "A derived specification (`<group>-svc`, e.g. `vcep-hl-svc`) has its own version, independent of the master's, and pins exactly one master release in `base` (`aacc-svc:4.0`)."
- `make_ruleset_id` examples: `aacc-svc:POP_FRQ:4.0` and `vcep-hl-svc:POP_FRQ:1.0`.

Update the `_two_levels` error message to `'aacc-svc:<version>'`.

- [x] **Step 3: Rename the example derived spec (lines 1207–1235)**

Change `"myh7-svcv4"` to `"vcep-cm-svc"`. Update the comment: "A derived release is a lazy full copy of aacc-svc 4.0 … under vcep-cm-svc:\<CODE\>:1.0."

- [x] **Step 4: Fix the `config.py:7` docstring**

The example `hl-svcv4` becomes `vcep-hl-svc`.

- [x] **Step 5: Run the whole suite**

Run: `uv run pytest -q`
Expected: all pass. If a failure names `svcv4:` or `-svcv4`, it is a missed literal: `grep -rnE 'svcv4:|-svcv4\b' src tests` should print nothing.

- [x] **Step 6: Regenerate the schemas and check them**

Run: `uv run python scripts/export_schemas.py && git diff --stat schemas/`
Expected: `Ruleset`/`Specification` descriptions now say `aacc-svc`. `grep -rn 'svcv4:' schemas/json/*.schema.json` prints nothing.

- [x] **Step 7: Commit (only once Larry says to commit)**

```bash
git add src tests schemas/json docs/reference/specialization.md
git commit -m "feat(assessment): aacc-svc:4.0 master namespace; <group>-svc derived specs with independent versions"
```

The branch also carries the earlier uncommitted Specification work. Review `git diff --stat` with Larry and decide whether that work lands as its own commit first.

> **Out of scope, but noted.** The branch implements a *lazy full copy* for derived releases. The agreed model is *copy-on-change*: only a changed leaf and its ancestors get derived ids. That is a separate follow-up and does not block this rename.

---

## Chunk 2: Docs site (same branch)

**Files:**
- Modify: `docs/reference/specialization.md` (all ids and the narrative)
- Modify: `docs/reference/population-frequency-assessment.md` and `docs/reference/population-homozygote-assessment.md` (`svc:` becomes `aacc-svc:`)
- Modify: `docs/reference/concepts.md` (glossary: SVC, AACC, namespace, specification release)
- Create: a section "Namespaces and versions" in `docs/reference/specialization.md` (no new page unless it outgrows that one)
- Modify: `docs/presentations/svcv4-deck-20min.html` (`svcv4:SVCV4` becomes `aacc-svc:SVCV4:4.0`)

### Task 2.1: Glossary entries

- [x] Add to `concepts.md`:
  - **SVC**: ACMG/AMP/CAP/ClinGen Sequence Variant Classification.
  - **AACC**: ACMG, AMP, CAP and ClinGen, the groups that author SVC.
  - **SVCv4**: the human label for the **4.x line**, meaning the current 4.x release: `aacc-svc:4.0` today, and later `4.1` or `4.2`. Use it in prose. Records always cite the exact release (D8).
  - **Specification release**: a namespace plus a version, e.g. `aacc-svc:4.0`. The major number (4) is what the label "SVCv4" names.
  - **Ruleset id**: `<namespace>:<CODE>:<version>`.

### Task 2.2: "Namespaces and versions" section, including the guidance for derived groups

- [x] Write the section in `specialization.md`, covering:
  1. Master `aacc-svc`, releases `4.0`, `4.1`, … A ruleset id looks like `aacc-svc:MIS_PRD_INIT_INSILICO:4.0`.
     - "SVCv4" is the label for the 4.x line.
     - Every code in a release carries that release's version (Q5).
     - Records cite the exact release; prose may say "SVCv4".
  2. Derived `<group>-svc`, e.g. `vcep-hl-svc`. Lowercase tokens; the `-svc` suffix marks it as an SVC derivative; `aacc-` is reserved.
  3. **A derived version is the group's own** and starts at `1.0`. It is not tied to the master version, because a group may publish several releases on the same master release:
     - `vcep-hl-svc:1.0` → `aacc-svc:4.0`
     - `vcep-hl-svc:1.1` → `aacc-svc:4.0` (a hearing-loss rule fix)
     - `vcep-hl-svc:2.0` → `aacc-svc:4.1` (rebased onto a new master release)

     The pin lives in the `Specification` record's `base`, not in the id. To learn which master release a derived id rests on, read its specification record.
  4. **Advice for groups from day 1:**
     - Never reuse a released version number.
     - Issue a new derived release whenever you change a rule *or* move to a new master release.
     - Record the base in the release.
     - Don't encode the master version in your own version number (for example, not `4.0.1`). That conflates the two, and it breaks the first time you ship two releases on one master.
- [x] Rewrite the existing worked example in `specialization.md` with `aacc-svc:…:4.0` and `vcep-cm-svc:…:1.0`.

### Task 2.3: Build

- [x] Run: `uv run mkdocs build --strict 2>&1 | tail -5`. Expected: no warnings.
- [x] Run: `grep -rnE '\bsvcv4:[A-Z]|\b[a-z0-9]+-svcv4\b|\bsvc:[A-Z_]+:4\.0' docs --include=*.md --include=*.html | grep -v superpowers/`. Expected: no output.
- [x] Commit (on Larry's go-ahead): `docs: aacc-svc namespace, SVC/AACC glossary, derived-version guidance`.

---

## Chunk 3: Fixtures and the GKM profile (worktree `gkm-profile`, after Chunk 1 lands on main)

The worktree's Phase 1 work already rewired the 33 fixtures to `svc:<CODE>:4.0` method ids. After Chunk 1 merges:

- [ ] **Step 1:** Commit Phase 1 in the worktree, if Larry has approved it. Then rebase `docs/svcv4-gkm-profile-design` onto main.
- [ ] **Step 2:** Rewrite the ids mechanically, in the worktree only:
  `grep -rlE 'svc:[A-Z_]+:4\.0' examples tests src docs | xargs sed -i '' -E 's/(^|[^a-z-])svc:([A-Z_]+):4\.0/\1aacc-svc:\2:4.0/g'`
  Then `grep -rnE '(^|[^a-z-])svc:[A-Z]' examples tests src docs`. Expected: no output.
- [ ] **Step 3:** Run `uv run pytest -q`, `uv run python scripts/validate_examples.py`, and the upstream VA-Spec 1.1.0 check. All must pass.
- [ ] **Step 4:** Regenerate the example pages with `uv run python scripts/export_example_pages.py`. This replaces `svcv4:baseline` in `docs/examples/practice-variant-set/*.md`.
- [ ] **Step 5:** Update `docs/superpowers/specs/2026-10-28-svcv4-gkm-profile-design.md`, the spec in this worktree. Wherever it names ids it should say `aacc-svc:<CODE>:4.0`; add D1–D4 to its decisions.
- [ ] **Step 6:** Commit on Larry's go-ahead.

---

## Chunk 4: Shared Claude docs (only with Larry's approval; other people are reading these)

- [ ] **Step 1: Find every occurrence before editing anything.**
  - Lead-in doc, all 18 tabs: run `query` for `svcv4`, `hl-svcv4`, `release 1.0` and `-svcv4`.
  - Author deck PB4W… and evidence summary 817Va…: `read` and grep.
  - Show Larry the list of hits.
- [ ] **Step 2: Wording rules.**
  - In ids: `svcv4` → `aacc-svc`; `svcv4:<CODE>:1.0` → `aacc-svc:<CODE>:4.0`; `hl-svcv4` → `vcep-hl-svc`.
  - "the master specification svcv4 release 1.0" → "the master specification `aacc-svc` release 4.0".
  - Where these terms first appear, add one sentence: "SVC = ACMG/AMP/CAP/ClinGen Sequence Variant Classification; AACC = the four authoring groups."
  - On the main tab, add a short paragraph with the derived-version advice (Task 2.2 item 4). This is a point Larry wants raised with groups.
- [ ] **Step 3: Apply** with find-target replaces (`as: "markdown"`), one batch per doc. Re-run the queries; expect zero hits for the old forms.

---

## Chunk 5: Memory

- [ ] Update these memories with D1–D6 and remove the stale scheme each one states:
  - `project_subcode_naming_policy.md` (states `svcv4` 1.0 / `hl-svcv4`)
  - `project_assessment_registry.md` (states `svc`/`svc-<scope>`)
  - `project_svcv4_gkm_profile.md` (states `svc:<CODE>:4.0`)
