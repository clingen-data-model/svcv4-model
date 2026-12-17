# ClinVar-GKM Queries Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A shared set of readable DuckDB `.sql` queries over the ClinVar-GKM 1.3 parquet. A curator runs them for any VBC to get the ClinVar data the SVCv4 codes read.

**Architecture:**
- Folder `queries/clinvar-gkm/` holds one `.sql` file per kind of lookup.
- `setup.sql` defines views over the release, a few macros, and a per-session gene working set (`gv`, `gv_scv`, `gv_vcv`, `gv_rcv`, `gv_eligible`).
- Curators set parameters with `SET VARIABLE`.
- Tests drive the same `.sql` files through the `duckdb` Python package, against a small committed fixture and, optionally, against the full release.

**Tech Stack:** DuckDB ≥ 1.5 (CLI and Python package), pytest, uv.

**Spec:** `docs/superpowers/specs/2026-12-16-clinvar-gkm-queries-design.md`

## Global Constraints

- DuckDB 1.5 or later. Use `SET VARIABLE` / `getvariable()` and macros. Lambdas use the `lambda x: …` syntax, because `->` is deprecated in 1.5.
- No query assumes a data location. Every file read goes through `getvariable('release_dir')`.
- Public repo:
  - cite SMs as "SM n" only, with no quotes;
  - attribute ClinVar and ClinVar-GKM as `manifest.json` asks.
- Git:
  - commit on the feature branch only, and never push without Larry's OK;
  - no Claude, Claude Code or Anthropic attribution in commits.
- Wording is plain and understated. Say "the code list", not "registry".
- Output column names follow the data-item attributes: `classification`, `reviewStatus`, `aminoAcid`, `granthamDistance`, `vbcGranthamDistance`, `position`, `consequence`, `exonAndMotif`.
- `star_rule` is `'strict'` (default) or `'fallback'`. `admitted_by` is `'svcv4_star_3_4'`, `'fallback_concordant'` or NULL.
- Query ids take the form `svcv4-clinvar-gkm:<query>:<version>`, starting at version `1.0`.
- Every query file (except `setup.sql`) ends with two statements: `SELECT * FROM provenance('<query id>');`, then the result rows. It opens with a header comment giving what it finds, the codes served (SM n), the parameters it reads, and what the curator still checks.
- `reviewStatus` is text in the bundles' form: `'0 stars'`, `'1 star'`, `'2 stars'`, `'3 stars'` or `'4 stars'`.

## Review Focus

1. **Transcript version mismatch.** The USH2A bundle names `NM_206933.3`, but ClinVar's MANE is `NM_206933.4`. Match the transcript on the accession without its version, and report the version found. Test in Task 3.
2. **Variants with no MANE HGVS.** Examples are CNVs and `?` breakpoints, such as `clinvar:177859`. They stay in `gv` with NULL positions and are never silently dropped, and `vbc_record` still finds them. Tests in Task 3 and Task 5.
3. **Classification strings ClinVar varies.** These include mixed case, compounds like `Pathogenic/Likely pathogenic`, and `Pathogenic, low penetrance`. They map to P, LP, VUS, LB or B. Anything else maps to `other`, and nothing raises an error. Test in Task 2.
4. **SCVs whose condition is a condition set.** Such an SCV matches when any member is in `condition_ids`. Test in Task 3.
5. **A new VBC with no ClinVar record and unset `vbc_hgvs`.** Queries still run. `mentions_vbc` is NULL, not false, and `vbc_record` returns zero rows without an error. Tests in Task 3 and Task 5.

---

### Task 0: Branch, dependency, spec

**Files:**
- Create: worktree `/Users/lbabb/Development/svcv4-model.worktrees/clinvar-queries` on branch `feat/clinvar-gkm-queries`, from `main`
- Copy in: `docs/superpowers/specs/2026-12-16-clinvar-gkm-queries-design.md` and `docs/superpowers/plans/2026-12-16-clinvar-gkm-queries.md`. Both are untracked in the main checkout today.
- Modify: `pyproject.toml`, adding `"duckdb~=1.5"` to `[dependency-groups] dev`
- Modify: `uv.lock`

- [ ] **Step 1:** `git -C /Users/lbabb/Development/svcv4-model worktree add ../svcv4-model.worktrees/clinvar-queries -b feat/clinvar-gkm-queries main`. Then copy the two docs in.
- [ ] **Step 2:** Add the dependency and run `uv sync`. Check that `uv run python -c "import duckdb; print(duckdb.__version__)"` prints `1.5.x`.
- [ ] **Step 3:** Run `uv run pytest -q`. Expected: the suite passes as it does on `main`.
- [ ] **Step 4:** Commit: `Add the ClinVar-GKM query design and plan; add duckdb for tests`.

### Task 1: Fixture and test harness

**Files:**
- Create: `queries/clinvar-gkm/tools/make_fixture.sql`
- Create: `tests/fixtures/clinvar_gkm/` (the generated subset parquet plus a copy of `manifest.json`)
- Create: `tests/clinvar_gkm/__init__.py`, `tests/clinvar_gkm/conftest.py`, `tests/clinvar_gkm/test_fixture.py`

**Interfaces:**
- Produces (in `conftest.py`):
  - `QUERIES_DIR: Path`, pointing at `queries/clinvar-gkm`.
  - `run_query(name: str, params: dict, release_dir: Path) -> list[dict]`. It opens an in-memory DuckDB connection and turns each param into a `SET VARIABLE` (Python lists become DuckDB lists). It runs `setup.sql`, then `<name>.sql`, and returns the rows of the file's last statement as dicts.
  - `run_sql(sql: str, params: dict, release_dir: Path) -> list[dict]`. It does the same with inline SQL after `setup.sql`, and is used for macro and working-set tests.
  - Pytest fixtures: `fixture_release -> Path` (the committed fixture) and `full_release -> Path`. `full_release` reads env `CLINVAR_GKM_RELEASE` and skips when it is unset or the path is missing.

- [ ] **Step 1: Write the fixture script.** `make_fixture.sql` reads `release_dir`, `out_dir` and `genes` (list of symbols). For each table, it `COPY`s to `out_dir` the rows reachable from those genes:
  - variations whose `name` contains `(<GENE>):`;
  - their `propositionPathogenicity`;
  - the `scv`, `vcv` and `rcv` records on those propositions;
  - the `condition` and `conditionSet` records those propositions cite;
  - the members of those condition sets;
  - `submitter` in full;
  - `allele` and `location` for the variation members;
  - `sequenceReference` in full.

  Run it for `['PAH', 'HNF4A', 'RS1']` against `~/clinvar-gkm-data/1.3/2026-12-08`, then copy `manifest.json`. If the output is over 15 MB, report it, but don't trim it.
- [ ] **Step 2: Write `test_fixture.py::test_fixture_has_known_variants`.** It asserts that `variation.parquet` in the fixture contains `clinvar:102882`, `clinvar:458082`, `clinvar:3068531`, `clinvar:99021` and `clinvar:596`, and that the manifest's `release` is `'2026-12-08'`.
- [ ] **Step 3:** Run `uv run pytest tests/clinvar_gkm -q`. Expected: PASS. `run_query` is not used yet.
- [ ] **Step 4:** Commit: `Add a ClinVar-GKM test fixture for PAH, HNF4A and RS1`.

### Task 2: `setup.sql`: release views and macros

**Files:**
- Create: `queries/clinvar-gkm/setup.sql` (part 1), `queries/clinvar-gkm/params.example.sql`
- Test: `tests/clinvar_gkm/test_macros.py`

**Interfaces:**
- Produces views `cv_variation`, `cv_pp` (propositionPathogenicity), `cv_scv`, `cv_vcv`, `cv_rcv`, `cv_condition`, `cv_condition_set`, `cv_submitter`, `cv_allele`, `cv_location` and `cv_sequence_reference`. Each is `read_parquet(getvariable('release_dir') || '/<table>.parquet')`.
- Produces scalar macros:
  - `cv_class(name VARCHAR) -> VARCHAR`, one of `P|LP|VUS|LB|B|other`. Compounds take the less certain side: `Pathogenic/Likely pathogenic`→`LP` and `Benign/Likely benign`→`LB`. `Pathogenic, low penetrance`→`P`.
  - `cv_stars(review_status VARCHAR) -> INTEGER`. It takes ClinVar's review-status text and maps:
    - `practice guideline` → 4;
    - `reviewed by expert panel` → 3;
    - `criteria provided, multiple submitters, no conflicts` → 2;
    - `criteria provided, single submitter` and `criteria provided, conflicting classifications` → 1;
    - everything else → 0.

    It also accepts the SCV `quality.name` forms: `practice guidelines` → 4, `expert panel` → 3, `criteria provided` → 1.
  - `acmg_codes(text VARCHAR) -> VARCHAR[]`. It returns codes in the order they first appear, without duplicates, keeping strength suffixes. The pattern is `(PVS1|PS[1-4]|PM[1-6]|PP[1-5]|BA1|BS[1-4]|BP[1-7])(_[A-Za-z]+)?`. When the text has a line matching `criteria applied:` (any case), only that line is read.
  - `acmg_codes_source(text VARCHAR) -> VARCHAR`. It returns `'applied list'`, `'narrative'`, or NULL when there are no codes.
  - `mentions_any(text VARCHAR, terms VARCHAR[]) -> BOOLEAN`. It does a case-sensitive substring test on each term. NULL `terms` gives NULL.
  - `cites_same_residue(text VARCHAR) -> BOOLEAN`. It is a case-insensitive match for a summary that rests on other variants at the same residue or codon, such as "other variant(s) that disrupt this residue" or "a different (missense) change at the same (amino acid|codon|residue)". NULL text gives NULL. Keep the patterns in one regex with a comment listing the phrasings it matches.
  - `grantham(aa1 VARCHAR, aa2 VARCHAR) -> INTEGER`. It takes three-letter codes and looks them up in the Grantham (1974) 20×20 table, held as a `VALUES` list in a table `cv_grantham`. Equal amino acids give 0, and unknown codes give NULL.
  - `clinical_or_functional_codes() -> VARCHAR[]`. It returns `['PS2','PS3','PS4','PM3','PM6','PP1','PP4','BS2','BS3','BS4','BP2','BP5']`. A comment marks it as open with Larry.
- Produces a table macro `provenance(query_id VARCHAR)`. It returns one row with `query_id`, `release` (read from `manifest.json` with `read_json`) and every variable the session has set (`duckdb_variables()`).

- [ ] **Step 1: Write the failing tests.**

```python
@pytest.mark.parametrize("name,expected", [
    ("Pathogenic", "P"), ("pathogenic", "P"), ("Likely Pathogenic", "LP"),
    ("Pathogenic/Likely pathogenic", "LP"), ("Pathogenic, low penetrance", "P"),
    ("Uncertain Significance", "VUS"), ("Benign/Likely benign", "LB"), ("Benign", "B"),
    ("Conflicting classifications of pathogenicity", "other"), ("drug response", "other"),
])
def test_cv_class(fixture_release, name, expected): ...

def test_cv_stars(fixture_release):  # 'reviewed by expert panel'→3, 'expert panel'→3,
    ...                              # 'criteria provided, single submitter'→1, 'practice guideline'→4, 'flagged submission'→0

def test_acmg_codes_prefers_applied_list(fixture_release):
    text = ("... the expert panel felt PP1 should not be applied ... "
            "PAH-specific ACMG/AMP criteria applied: PP4_Moderate, PS1, PM2, PM3, PP3.")
    # codes == ['PP4_Moderate','PS1','PM2','PM3','PP3']; source == 'applied list'

def test_acmg_codes_narrative(fixture_release):
    # "reported in >12 individuals (PS4; PMID:1) ... absent (PM2)" -> ['PS4','PM2'], 'narrative'

def test_mentions_any(fixture_release):
    # ('... (c.865G>A; p.Gly289Arg) ...', ['c.865G>A']) -> True; (..., ['c.865G>T']) -> False; (..., NULL) -> NULL

def test_cites_same_residue(fixture_release):
    # DYSF SCV004511316 wording: "This variant disrupts the p.Asp1837 amino acid residue in DYSF. Other variant(s)
    # that disrupt this residue have been determined to be pathogenic" -> True; "absent from gnomAD (PM2)" -> False; NULL -> NULL

def test_grantham(fixture_release):
    # ('Gly','Arg')=125, ('Gly','Glu')=98, ('Gly','Trp')=184, ('His','Arg')=29, ('Gly','Gly')=0, ('Xaa','Gly') is NULL
```

- [ ] **Step 2:** Run `uv run pytest tests/clinvar_gkm/test_macros.py -q`. Expected: FAIL, because `setup.sql` is missing.
- [ ] **Step 3: Write `setup.sql` part 1 and `params.example.sql`.** Put a comment above each macro with two examples of input and output. `params.example.sql` sets every variable from the spec's parameter table, using PAH c.865G>A values, with a comment on each line.
- [ ] **Step 4:** Run the tests again. Expected: PASS.
- [ ] **Step 5:** Commit: `Add ClinVar-GKM release views and shared macros`.

### Task 3: `setup.sql`: gene working set and eligibility

**Files:**
- Modify: `queries/clinvar-gkm/setup.sql` (part 2)
- Test: `tests/clinvar_gkm/test_working_set.py`

**Interfaces:**
- Consumes the Task 2 views and macros.
- Reads `gene_symbol`, `mane_transcript`, `extra_transcripts` (default `[]`), `condition_ids`, `star_rule` (default `'strict'`) and `vbc_hgvs` (default NULL). Defaults are applied with `coalesce(getvariable(...), …)`.
- Produces temp tables:
  - `gv(variation_id, name, variation_type, transcript, transcript_version, hgvs_c, hgvs_p, c_pos INTEGER, c_offset INTEGER, codon INTEGER, ref_aa, alt_aa, consequence VARCHAR[], genes VARCHAR[])`.
    - There is one row per variation per requested transcript. Transcripts are matched on the accession without its version.
    - A variation with no HGVS on any requested transcript still gets one row, with NULL transcript fields.
    - `c_pos` and `c_offset` come from the first position in `hgvs_c`: `c.123+1G>A` gives 123 and +1; `c.-5C>T` gives −5 and 0. A `c.*` (3′ UTR) position keeps `c_pos` NULL, and `hgvs_c` still shows it.
  - `gv_scv(scv_id, variation_id, classification, scv_stars, condition_id, condition_name, moi, submitter, date, summary, codes_met VARCHAR[], codes_source)`.
  - `gv_vcv(variation_id, vcv_id, classification, review_status, stars, conflicting BOOLEAN)`. It uses the `-G-PATH` record only. Review status comes from the `clinvarReviewStatus` extension. `conflicting` is true when the review status says `conflicting`.
  - `gv_rcv(variation_id, rcv_id, condition_id, classification, review_status, stars, conflicting)`. It uses `RCV…-G-PATH` records only.
  - `gv_eligible`: the rows of `gv_scv` where `condition_id` is in `condition_ids`, or where the condition is a set with any member in `condition_ids`, plus these columns:
    - `admitted_by`: `'svcv4_star_3_4'` when `scv_stars >= 3`. Otherwise, with `star_rule = 'fallback'`, it is `'fallback_concordant'` when a matching `gv_rcv` row has `stars >= 1` and is not conflicting. Otherwise NULL.
    - `reviewStatus`: `scv_stars` in the Global Constraints form, or the RCV's stars for `fallback_concordant` rows.
    - `mentions_vbc`: `mentions_any(summary, vbc_hgvs)`.
    - `cites_same_residue`: `cites_same_residue(summary)`.
    - `predictiveEvidenceOnly`: for LP rows only, true when `codes_met`, with strength suffixes removed (`PP4_Moderate` → `PP4`), shares nothing with `clinical_or_functional_codes()`; NULL when `codes_met` is empty. The name matches the bundles' data-item attribute.
  - The data item's `circularity` (`none found`, `found`, `could not be checked`) stays the curator's; no query sets it. The README says how the two hint columns bear on it.

- [ ] **Step 1: Write the failing tests.** Use PAH params: `gene_symbol='PAH'`, `mane_transcript='NM_000277.3'`, `condition_ids=['clinvar.trait:3795']`, `vbc_hgvs=['c.865G>A','p.Gly289Arg']`.
  - `test_gv_parses_positions`: `clinvar:102882` has `c_pos=865`, `codon=289`, `ref_aa='Gly'`, `alt_aa='Arg'` and `'missense_variant' in consequence`.
  - `test_gv_matches_transcript_without_version`: with `mane_transcript='NM_000277.2'`, `clinvar:102882` still has `c_pos=865` and `transcript_version='NM_000277.3'`.
  - `test_gv_keeps_variants_without_hgvs`: every PAH `variation_id` in `cv_variation` (name contains `(PAH):`) appears in `gv`.
  - `test_strict_admits_expert_panel_only`: `clinvar:102882` and `clinvar:458082` have `admitted_by='svcv4_star_3_4'`, and `clinvar:3711572` has NULL.
  - `test_fallback_admits_concordant_rcv`: with `star_rule='fallback'`, `clinvar:3711572` has `'fallback_concordant'`.
  - `test_mentions_vbc_flags_circularity`: `clinvar:102882`'s SCV `SCV000886623.2` has `mentions_vbc=True`.
  - `test_mentions_vbc_null_without_hgvs`: with `vbc_hgvs` unset, every `mentions_vbc` is NULL.
  - `test_condition_set_member_matches`: build a one-row check from the fixture. Pick any PAH SCV whose proposition object is a `conditionSet` with a member in `['clinvar.trait:3795']`, and assert it is in `gv_eligible`. If the fixture has none, add a synthetic row to a temp copy of the views; the test comment says which was used.
  - `test_predictiveEvidenceOnly` (fixture RS1): set `gene_symbol='RS1'`, `mane_transcript='NM_000330.4'`, `condition_ids=['clinvar.trait:6163']`, and assert `clinvar:99021`'s expert-panel SCV has `predictiveEvidenceOnly=True`. If its summary turns out to carry clinical codes, assert the actual value and record the codes in the test comment.
- [ ] **Step 2:** Run the tests. Expected: FAIL.
- [ ] **Step 3:** Implement `setup.sql` part 2. Build `gv` from a gene-name prefilter (`name LIKE '%(' || gene_symbol || '):%'`), unioned with variations whose `clinvarGeneList` names the gene's NCBI gene id, which is read from `cv_gene` where `name = gene_symbol`.
- [ ] **Step 4:** Run the tests. Expected: PASS. Then time `.read setup.sql` on the full release for PAH with the CLI. Expected: under about 30 s. Record the time in the README later.
- [ ] **Step 5:** Commit: `Build the gene working set and SM 19 eligibility columns`.

### Task 4: `condition_lookup.sql`

**Files:** Create `queries/clinvar-gkm/condition_lookup.sql`; Test `tests/clinvar_gkm/test_condition_lookup.py`

**Interfaces:**
- Reads `condition_query`, which is a MONDO id (`MONDO:…`) or name text, plus `gene_symbol`.
- Returns `condition_id`, `condition_name`, `mondo_mappings VARCHAR[]`, `match_type` (`'mapping'|'name'`) and `scv_count_in_gene`, sorted by `scv_count_in_gene` descending.
- It does not set `condition_ids`; the curator copies them.

- [ ] **Step 1: Write the failing tests.** `test_mondo_finds_trait`: `MONDO:0009861` with `PAH` returns a row with `condition_id='clinvar.trait:3795'`, `match_type='mapping'` and `scv_count_in_gene > 0`. `test_name_search`: `'phenylketonuria'` returns `clinvar.trait:3795`.
- [ ] **Step 2:** Run the tests. Expected: FAIL.
- [ ] **Step 3:** Implement it. Header comment: Larry's decision that queries take trait ids, and why (`relatedMatch` only).
- [ ] **Step 4:** Run the tests. Expected: PASS.
- [ ] **Step 5:** Commit: `Add condition_lookup`.

### Task 5: `vbc_record.sql` and `case_variant_lookup.sql`

**Files:** Create both `.sql` files; Test `tests/clinvar_gkm/test_record_lookups.py`

**Interfaces:**
- `vbc_record` reads `vbc_clinvar_id` and, if that is unset, `vbc_hgvs` (matched against `gv.hgvs_c`). It returns one row per SCV, with columns `variation_id`, `scv_id`, `classification`, `reviewStatus`, `condition_id`, `condition_name`, `summary`, `codes_met`, `vcv_classification`, `vcv_review_status` and `vcv_conflicting`. It ends with `provenance('svcv4-clinvar-gkm:vbc_record:1.0')`.
- `case_variant_lookup` reads `case_variant_ids VARCHAR[]` and `vbc_hgvs`. It does not use `gv`; it builds its own working set from those ids in any gene. It returns the `vbc_record` columns plus `mentions_vbc` and `cites_same_residue`.
- Each file ends with two statements: `SELECT * FROM provenance(...)`, then the rows. `run_query` returns the last one.

- [ ] **Step 1: Write the failing tests.**
  - `test_vbc_record_pah`: `vbc_clinvar_id='clinvar:458082'` returns `SCV001448292.1` with `reviewStatus` 3 stars and `vcv_classification='Pathogenic'`.
  - `test_vbc_record_absent`: `vbc_clinvar_id='clinvar:999999999'` returns `[]` without raising.
  - `test_case_lookup_pah`: ids `['clinvar:596','clinvar:554011']` return rows for both.
  - `test_case_lookup_full` (`full_release`): ids `['clinvar:4709965','clinvar:251436','clinvar:48342','clinvar:506273','clinvar:89352']` all return rows.
  - `test_vbc_record_no_mane` (`full_release`): `clinvar:177859` returns its SCV rows.
- [ ] **Step 2:** Run the tests. Expected: FAIL.
- [ ] **Step 3:** Implement both files.
- [ ] **Step 4:** Run the tests, plus the full-release ones with `CLINVAR_GKM_RELEASE=~/clinvar-gkm-data/1.3/2026-12-08`. Expected: PASS.
- [ ] **Step 5:** Commit: `Add vbc_record and case_variant_lookup`.

### Task 6: `inf_same_codon.sql` (MIS_INF)

**Files:** Create `inf_same_codon.sql`; Test `tests/clinvar_gkm/test_inf_same_codon.py`

**Interfaces:**
- Reads `codon` and `vbc_alt_aa` (three-letter).
- Returns one row per `gv_eligible` SCV on a missense variant at that codon on the MANE transcript, excluding the VBC (`hgvs_c` not in `vbc_hgvs`). Columns:
  - `variation_id`, `hgvs_c`, `aminoAcid` (`hgvs_p`);
  - `aa` (`'same'|'distinct'`), `granthamDistance` (`grantham(ref_aa, alt_aa)`), `vbcGranthamDistance` (`grantham(ref_aa, vbc_alt_aa)`);
  - `classification`, `reviewStatus`, `admitted_by`, `mentions_vbc`, `cites_same_residue`, `predictiveEvidenceOnly`, `codes_met`, `codes_source`, `condition_name`;
  - `suggested_leaf`.
- `suggested_leaf` is one of `MIS_INF_PLP_SAME_AA`, `MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE`, `MIS_INF_BLB_DISTINCT_AA_GRANTHAM_GE`, `MIS_INF_BLB_SAME_AA` or `MIS_INF_OTHER`. It follows the rule page: P/LP distinct needs `granthamDistance <= vbcGranthamDistance`; B/LB distinct needs `granthamDistance >= vbcGranthamDistance`; a VUS gives `MIS_INF_OTHER`.

- [ ] **Step 1: Write the failing tests.**
  - `test_pah_codon_289` (fixture): PAH params, `codon=289`, `vbc_alt_aa='Arg'`. Expected:
    - `clinvar:102882` appears with `aa='same'`, `suggested_leaf='MIS_INF_PLP_SAME_AA'` and `mentions_vbc=True`;
    - `clinvar:458082` (the VBC) is absent;
    - the synonymous `clinvar:2013096` is absent;
    - under `star_rule='fallback'`, `clinvar:3711572` appears with `granthamDistance=98`, `vbcGranthamDistance=125` and `suggested_leaf='MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE'`.
  - `test_f8_codon_474` (`full_release`): F8, `NM_000132.4`, the condition from the F8 bundle (`clinvar.trait:2126`), `codon=474`, `vbc_alt_aa='Arg'`, VBC hgvs from the bundle. Expected:
    - `3358854` is `MIS_INF_PLP_SAME_AA`;
    - `3775065` is `…GRANTHAM_LE` (98 ≤ 125);
    - `3775067` is `MIS_INF_OTHER` (184 > 125).
- [ ] **Step 2:** Run the tests. Expected: FAIL.
- [ ] **Step 3:** Implement it. The header lists SM 6 and the check left to the curator (whether the variant acts through splicing, which moves it to SPL_INF).
- [ ] **Step 4:** Run the tests. Expected: PASS.
- [ ] **Step 5:** Commit: `Add inf_same_codon for MIS_INF`.

### Task 7: `inf_in_range.sql` and `inf_splice_site.sql`

**Files:** Create both; Test `tests/clinvar_gkm/test_inf_ranges.py`

**Interfaces:**
- `inf_in_range` reads `transcript` (default `mane_transcript`), `c_start`, `c_end` (inclusive, on `c_pos`), `consequence_filter` and `include_intronic` (default false; when false, rows with `c_offset != 0` are dropped).
  - `consequence_filter` values: `'ptc'` (stop_gained, frameshift_variant), `'inframe'` (inframe_insertion, inframe_deletion, inframe_indel), `'missense'`, `'synonymous'`, `'any'`.
  - It returns the `inf_same_codon` columns without `aa`, `granthamDistance` or `suggested_leaf`, and adds `position` (`hgvs_c`) and `consequence`. It excludes the VBC.
- `inf_splice_site` reads `transcript`, `boundary_c_pos` (the last exonic base for a donor, or the first exonic base for an acceptor), `side` (`'donor'|'acceptor'`), `offsets` (default `[1,2]` for a donor and `[-1,-2]` for an acceptor) and `include_boundary_base` (default false).
  - It returns rows whose `c_pos = boundary_c_pos` and whose `c_offset` is in `offsets`, or whose `c_offset = 0` when `include_boundary_base` is set, with the same columns plus `exonAndMotif`, a text such as `c.3496+1`.

- [ ] **Step 1: Write the failing tests.**
  - `test_hnf4a_exon4_ptc` (fixture): HNF4A, `NM_175914.5`, `clinvar.trait:37052`, the exon 4 bounds, `consequence_filter='ptc'`. Expected: `3068531`, `1457657` and `450787` are present. Take the bounds from the NCBI RefSeq exon table for `NM_175914.5`, put them in `examples/v4-hnf4a.sql`, and cite the source in a comment.
  - `test_rs1_exon2_ptc` (fixture): RS1 exon 2 of `NM_000330.4`. Expected: `4279570`, `99020` and `99021` are present.
  - `test_nf1_same_base` (`full_release`): `boundary_c_pos=3496`, `side='donor'`, `include_boundary_base=true`. Expected: `651126` and `1042357` are present, and both are `admitted_by` NULL under strict and `'fallback_concordant'` under fallback.
  - `test_atm_donor_plus1` (`full_release`): the boundary from `c.5005+1G>T`. Expected: `371636` is present.
  - `test_pten_intron` (`full_release`): `inf_in_range` with `include_intronic=true` and the intron 7 bounds. Expected: `220416` is present.
  - `test_aipl1_same_exon_synonymous` (`full_release`): `consequence_filter='synonymous'` over the exon 2 bounds. Expected: `99789` is present.
  - `test_foxg1_repeat` (`full_release`): `consequence_filter='inframe'` over the GCC tract. Expected: `487321` and `167090` are present.
  - `test_pkp2_alternative_transcript` (`full_release`): PKP2 with `extra_transcripts` set to the alternative-exon transcript named in `examples/practice-variant-set/pkp2/` and `transcript` set to it. `inf_in_range` with `consequence_filter='ptc'` over that exon returns at least one row whose MANE `hgvs_c` is intronic.
  - `test_runx1_downstream` (`full_release`): `consequence_filter='ptc'` from the VBC to the native stop. Expected: `2028205` is present, with `predictiveEvidenceOnly=True` if its summary lists no clinical or functional code.
- [ ] **Step 2:** Run the tests. Expected: FAIL.
- [ ] **Step 3:** Implement both queries. Write `queries/clinvar-gkm/examples/<slug>.sql` for each practice variant used. Each file holds that variant's params, with the bounds' source in a comment.
- [ ] **Step 4:** Run the tests, both fixture and full. Expected: PASS.
- [ ] **Step 5:** Commit: `Add inf_in_range and inf_splice_site`.

### Task 8: `inf_stop_lost.sql` and `inf_cnv_overlap.sql`

**Files:** Create both; Test `tests/clinvar_gkm/test_inf_other.py`

**Interfaces:**
- `inf_stop_lost` takes no window parameters. It returns `gv_eligible` rows on `stop_lost` variants, with `extension_length` parsed from `hgvs_p`. The parse is done by a macro `ext_length(hgvs_p VARCHAR) -> INTEGER`, added to `setup.sql`: `p.Ter481GlnextTer12` → 12, and `p.*481Glnext*?` → NULL.
- `inf_cnv_overlap` reads `grch38_chrom` (e.g. `'NC_000012.12'`), `grch38_start` and `grch38_end`, plus `cnv_direction` (`'loss'|'gain'|'any'`). It returns `gv_eligible` rows for copy-number and deletion/duplication variations whose GRCh38 location overlaps the range, with `overlap_start`, `overlap_end`, `genes_overlapped` (from `gv.genes`) and `multi_gene` (`len(genes_overlapped) > 1`).

- [ ] **Step 1: Write the failing tests.**
  - `test_ext_length`: covers both examples above.
  - `test_pah_cnv_overlap` (fixture): the PAH gene span on GRCh38 returns at least one deletion row with `variation_id` present and `genes_overlapped` containing PAH's gene id. If the fixture has no PAH CNV, mark it `full_release` and say so in a comment.
  - `test_stop_lost_columns`: on fixture PAH, the query runs and returns the documented columns, even when it returns zero rows.
- [ ] **Step 2:** Run the tests. Expected: FAIL.
- [ ] **Step 3:** Implement both queries. The header of `inf_cnv_overlap` says that tandem status and NMD are the curator's to check (SM 13, 14).
- [ ] **Step 4:** Run the tests. Expected: PASS.
- [ ] **Step 5:** Commit: `Add inf_stop_lost and inf_cnv_overlap`.

### Task 9: `classified_variant_summary.sql` and `gene_plp_list.sql`

**Files:** Create both; Test `tests/clinvar_gkm/test_summaries.py`

**Interfaces:**
- `classified_variant_summary` reads `transcript` and `ranges`, a list of `{label, c_start, c_end}` structs. It returns one row per label with:
  - `all_plp`, `all_plp_conflicting`, `all_vus`, `all_blb` and `all_flagged_only`, bucketed by the `gv_vcv` aggregate at any review level and gene-wide;
  - `eligible_plp` and `eligible_blb`, counted as distinct variations in `gv_eligible` with `admitted_by` not NULL.
- `gene_plp_list` returns one row per variation with any P/LP `gv_eligible` SCV. Columns: `variation_id`, `hgvs_c`, `hgvs_p`, `classification`, `reviewStatus`, `admitted_by` and the VRS allele id. The allele id is for joining to gnomAD later.

- [ ] **Step 1: Write the failing tests.**
  - `test_summary_codon_289` (fixture PAH): `ranges=[{label:'c289', c_start:865, c_end:867}]` gives `eligible_plp == 2` and `all_plp >= 2`.
  - `test_summary_buckets_add_up`: `all_plp + all_plp_conflicting + all_vus + all_blb + all_flagged_only <= ` the count of distinct variations in the range.
  - `test_gene_plp_list_pah`: the list includes `clinvar:102882` and `clinvar:458082`, and every `classification` is P or LP.
- [ ] **Step 2:** Run the tests. Expected: FAIL.
- [ ] **Step 3:** Implement both queries. The summary's header says its settings are the `classifiedVariantSummaryRecord` settings (derived-record rule).
- [ ] **Step 4:** Run the tests. Expected: PASS.
- [ ] **Step 5:** Commit: `Add classified_variant_summary and gene_plp_list`.

### Task 10: Acceptance on the practice variants, and README

**Files:**
- Create: `tests/clinvar_gkm/test_acceptance.py`, `queries/clinvar-gkm/README.md`
- Complete: `queries/clinvar-gkm/examples/<slug>.sql` for all 13 bundles below

**Interfaces:** It consumes every query above. It produces nothing that other tasks use.

The acceptance table: each listed variant must appear in the output of the named query, run with the params in `examples/<slug>.sql`. The table includes the 5 variants the bundles mark as not counted; those must appear with the flag that explains the decision.

| slug | query | expected variation ids | expected flag |
|---|---|---|---|
| v7-pah | inf_same_codon | 102882 | `mentions_vbc=True` |
| v22-f8 | inf_same_codon | 3358854, 3775065, 3775067 | 3775067 `MIS_INF_OTHER` |
| v19-tp53 | inf_same_codon | 376615 | — |
| v16-dysf | inf_same_codon | 2885593 | `admitted_by` NULL (strict); `cites_same_residue=True`, `mentions_vbc=False` (bundle: `circularity` found); `suggested_leaf='MIS_INF_OTHER'` |
| v4-hnf4a | inf_in_range ptc | 3068531, 1457657, 450787 | — |
| v29-rs1 | inf_in_range ptc | 4279570, 99020, 99021 | — |
| v3-foxg1 | inf_in_range inframe | 487321, 167090 | — |
| v13-aipl1 | inf_in_range synonymous | 99789 | — |
| v28-pten | inf_in_range intronic | 220416 | — |
| v9-runx1 | inf_in_range ptc | 2028205, 1349747 | both `predictiveEvidenceOnly=True` (summaries list PVS1_Strong, PM5_Supporting, PM2_Supporting); 1349747's stop also lies beyond the native stop: shown, but the curator excludes it |
| v24-mecp2 | inf_in_range inframe | 1076937, 1006548 | `admitted_by` NULL under both rules (other condition) |
| v2-atm | inf_splice_site | 371636 | — |
| v6-nf1 | inf_splice_site | 651126, 1042357 | `fallback_concordant` only under fallback |

- [ ] **Step 1: Write `test_acceptance.py`.** Parametrize it over the table (`full_release`). It asserts that every expected id is present and that the expected flag holds.
- [ ] **Step 2:** Run it. Expected: FAIL until the example params are complete. Fill them in from each bundle's notes and VBC.
- [ ] **Step 3:** Run it with `CLINVAR_GKM_RELEASE` set. Expected: PASS. Note the total wall time.
- [ ] **Step 4: Write `README.md`.** It covers:
  - what the queries are for, and that they collect data while the code list holds the rules;
  - download and verify (the manifest URL `https://data.clinvar-gkm.org/v1/1.3/parquet/manifest.json` and sha256 checks);
  - how to run (the `duckdb -c ".read …"` pattern);
  - the parameter guide;
  - the catalogue table from the spec;
  - a table of the range to pass for each path (from the spec's catalogue and SM numbers);
  - the eligibility columns and the two `star_rule`s;
  - "What the trial runs showed": PAH circularity, DYSF's same-residue circularity, and NF1 stars;
  - how `mentions_vbc` and `cites_same_residue` bear on the curator's `circularity` value;
  - timings;
  - attribution and the disclaimer from the manifest.
- [ ] **Step 5:** Run `uv run pytest -q` (whole suite) and `uv run ruff check tests/clinvar_gkm`. Expected: PASS and clean.
- [ ] **Step 6:** Commit: `Add practice-variant acceptance tests and the ClinVar-GKM query README`.
