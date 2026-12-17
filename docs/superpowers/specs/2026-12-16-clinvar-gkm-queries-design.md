# ClinVar-GKM queries for SVCv4 evidence — design

Date: 2026-12-16. Status: approved by Larry; re-checked against main after PRs #125–#131 (attribute names from #126).

## Intent

Curators classifying a new variant (the VBC) under SVCv4 need ClinVar data for several codes: informative
variants, reference points for the predictive steps, exon-level summaries, and lookups of variants named
in cases. Today that data is gathered by hand, and the practice-variant bundles show it is easy to get
wrong (see "What the trial runs showed" below).

This work produces a **shared, reusable set of DuckDB queries** over the ClinVar-GKM parquet release that
a curator runs for any new VBC. They are meant to be shared with the community, so they are plain `.sql`
files a person can read, not a one-time extract of results. Each query states which codes it serves and
which data-item attributes its columns fill.

## Goals

- One readable query per kind of ClinVar lookup the codes need, run on demand for any VBC.
- Parameters a curator can fill in by hand (gene, MANE transcript, positions, condition ids, window).
- Output columns named after the data-item attributes they fill (`informativeVariant.classification`,
  `reviewStatus`, …), so the mapping to evidence lines is direct.
- Each query records its own id, version and settings with its output, so an evidence line can cite
  "ClinVar-GKM release X, query Y, settings Z" (the derived-record rule).
- Checks for SM 19's eligibility conditions that ClinVar can support: review status, condition,
  circularity, and whether an LP rests on predictive evidence alone.
- Runs locally on the downloaded 1.3 release, fast enough for interactive use (target: under ~30 s
  for a session's first query, a few seconds for each one after).

## Non-goals

- Deciding eligibility. Queries return **candidates with flags**; the curator decides. Several window
  tests need data ClinVar does not hold (NMD, splice predictions, exon numbering, tandem status,
  mechanism), and the queries leave those to the curator.
- Writing bundle records (`clinvarSubmission` Statements, `informativeVariant` DataItems) from the
  output. That is a later step.
- A pre-built, all-genes flat table refreshed per release (option A, declined).
- Any non-ClinVar source (gnomAD for the DAFT, SpliceAI, transcript models). Queries take what those
  give as parameters.
- Methods or rules. The queries collect evidence data; the code list and the rule pages stay the
  authority for scoring (scope boundary).

## Anti-goals

- SQL that only its author can follow. If a shared macro makes a query harder to read, inline it.
- Silently applying a judgement. Every filter that drops rows on a judgement call (stars, condition,
  circularity) must be a visible parameter, and its effect must show in the output.

## Constraints

- Data: ClinVar-GKM 1.3 parquet, downloaded locally (currently release 2026-12-08 at
  `~/clinvar-gkm-data/1.3/2026-12-08/`, all files checked against the manifest's sha256). The path is a
  parameter; nothing assumes this location.
- DuckDB 1.5 or later (uses `SET VARIABLE` / `getvariable()` and macros).
- Public repo: cite SMs by number only, no quotes. Attribute ClinVar and ClinVar-GKM as the manifest asks.
- The variation table is 1.6 GB. A full scan that unnests the HGVS list across all 4.7M variations takes
  over two minutes, but filtered by gene name first it takes about 28 s. So every session starts by
  building a gene working set, and all queries read from that.

## Approaches considered

| | Approach | Trade-off |
|---|---|---|
| A | One flat "classified variant" table built per release for all genes; per-consumer filters over it | Parsing written once, fastest per VBC; but it is a pipeline to keep current, and the logic is hidden in a build step rather than readable in each query |
| **B (chosen)** | **One readable query per kind of lookup, over the release parquet, with shared macros where the logic repeats** | Each query stands on its own and can be shared; some logic repeats, which macros reduce |

Larry chose B (2026-12-16) so the queries can be used in practice for new VBCs and shared with the
community, rather than producing a snapshot. Shared procedures, functions and common elements are used
for duplicate logic only where that is pragmatic, and queries must stay easy for a person to read.

## Design

### Layout

```
queries/clinvar-gkm/
  README.md                 how to run; the catalogue (query → codes → attributes); parameter guide
  params.example.sql        SET VARIABLE lines a curator copies and fills in
  setup.sql                 shared macros + the session's gene working set
  condition_lookup.sql
  vbc_record.sql
  inf_same_codon.sql
  inf_in_range.sql
  inf_splice_site.sql
  inf_stop_lost.sql
  inf_cnv_overlap.sql
  classified_variant_summary.sql
  gene_plp_list.sql
  case_variant_lookup.sql
  examples/                 filled-in params for a few practice variants
```

Running a query:

```
duckdb session.duckdb -c ".read my-params.sql" -c ".read setup.sql" -c ".read inf_same_codon.sql"
```

Every query file opens with a comment header: what it finds, the SVCv4 codes it serves (with SM
numbers), the parameters it reads, and what the curator still has to check by hand.

### Parameters (`params.example.sql`)

Set by the curator with `SET VARIABLE`. Not every query reads every parameter.

| Variable | Example | Used for |
|---|---|---|
| `release_dir` | `~/clinvar-gkm-data/1.3/2026-12-08` | all |
| `gene_symbol` | `PAH` | gene working set (matches `(PAH):` in variation names, and the gene list) |
| `mane_transcript` | `NM_000277.3` | positions are read from MANE Select HGVS on this transcript |
| `extra_transcripts` | `[]`, or e.g. PKP2's alternative-exon transcript | optional; positions and consequences are also read on these (see below) |
| `vbc_clinvar_id` | `clinvar:458082` (optional; a new VBC may have none) | VBC record; circularity |
| `vbc_hgvs` | `['NM_000277.3:c.865G>A', 'p.Gly289Arg', 'c.865G>A']` | circularity text match |
| `condition_ids` | `['clinvar.trait:3795']` (ClinVar trait ids, picked with `condition_lookup`) | same MDE; add allelic MDEs that share the mechanism |
| `star_rule` | `'strict'` or `'fallback'` | eligibility (below) |
| window parameters | `codon`, `c_start`, `c_end`, `splice_boundary`, `offsets`, `grch38_chrom/start/end` | per query |

*Call (reviewer question):* `gv` holds one row per variant per transcript in `[mane_transcript] + extra_transcripts`, with a `transcript` column, and the range queries take a `transcript` parameter (default MANE). ClinVar's HGVS list carries c. and SO consequences for non-MANE transcripts. Without this, PKP2's alternative exon reads as intronic on MANE and a PTC filter misses its nonsense variants.

Positions for small variants are MANE Select c. coordinates (with intronic offsets, e.g. `c.123+1`),
because curators read and check those easily. Copy-number and regulatory windows use GRCh38 genomic
coordinates from the VRS location tables.

### Shared elements (`setup.sql`)

Kept to what at least three queries repeat:

- `cv_class(name)` → `P | LP | VUS | LB | B | other`, normalising ClinVar's mixed case.
- `cv_stars(quality_name)` → 0–4 (`expert panel` = 3, `practice guidelines` = 4, and so on).
- `acmg_codes(text)` → the ACMG/AMP 2015 codes, with strength suffixes (`PS4_Supporting`, `PP4_Moderate`),
  named in an evidence summary. It prefers the VCEP template line ("…criteria applied: …") when present,
  and otherwise takes every code in the text. A `codes_source` column says which (`applied list` or
  `narrative`), because narrative text can name codes that were *not* met.
- `mentions_any(text, terms)` → whether a summary names any of the VBC's HGVS strings or ids.
- `grantham(aa1, aa2)` → the Grantham distance, from a 20×20 table held as a small `VALUES` list.
- Working-set tables, built once per session for `gene_symbol`:
  - `gv`: one row per variation in the gene, with its MANE Select c. and p. HGVS, parsed c. position
    and offset, codon, reference and alternative amino acids, SO consequence terms, ClinVar variation type,
    and genes the variant overlaps.
  - `gv_scv`: one row per SCV for those variations: SCV id, classification (normalised), stars,
    condition id and name, mode of inheritance, submitter, date, evidence summary (`description`),
    `codes_met`, `codes_source`.
  - `gv_vcv`: the variation's top-level germline aggregate (the `-G-PATH` record): classification,
    stars, and whether it is conflicting.
  - `gv_rcv`: the per-condition germline aggregates (`RCV…-G-PATH`): the same columns plus the condition.
  - `gv_eligible`: `gv_scv` filtered to `condition_ids`, plus the eligibility columns below.

`case_variant_lookup` is the exception: case variants can be in any gene, so it builds its own small
working set from the listed ids.

### Condition matching

Decided by Larry (2026-12-16): the curator passes ClinVar trait ids. `condition_lookup` takes a MONDO id or name text and lists candidate trait ids (through `condition.parquet` mappings and name match), each with its mapping type and how many SCVs in the gene use it; the curator picks and sets `condition_ids`. Queries do not follow MONDO mappings themselves, since in ClinVar-GKM they are only `relatedMatch`. An SCV whose condition is a `conditionSet` matches when any member is in `condition_ids` (call).

### Eligibility columns (SM 19)

Every informative-variant query returns, per candidate:

| Column | Meaning |
|---|---|
| `admitted_by` | `svcv4_star_3_4` (an SCV at 3–4 stars), `fallback_concordant` (only with `star_rule='fallback'`: no 3–4 star SCV, but a criteria-provided, non-conflicting **RCV aggregate for a condition in `condition_ids`**), or empty (not admitted, shown for context) |
| `classification` | from the admitting SCV, or from the matching RCV aggregate under fallback |
| `reviewStatus` | e.g. `3 stars` |
| `condition` | the SCV's condition name and id, so mismatches are visible |
| `codes_met`, `codes_source` | from the evidence summary |
| `mentions_vbc` | the summary names the VBC (possible circularity; the curator decides) |
| `cites_same_residue` | the summary rests on other variants at the same residue (e.g. "other variant(s) that disrupt this residue have been determined to be pathogenic"). When the VBC is at that residue this is possible circularity even though the VBC is not named; the curator decides |
| `predictiveEvidenceOnly` | LP whose `codes_met` has no clinical or functional code (compared without strength suffixes); the list of such codes lives in one macro so it can be argued over in one place |

The curator records the data item's `circularity` (`none found`, `found` or `could not be checked`; only `none found` passes the gate). The two hint columns help but do not decide it: a hint on a VBC-linked summary points to `found`; no hint does not prove `none found`, and a summary that gives no evidence basis is `could not be checked`.

*Call (reviewer question):* fallback reads the per-condition RCV aggregate, not the all-conditions VCV one, because SM 19 requires the same MDE. MECP2 shows the difference: two single-submitter P variants that the bundle rejects for another condition would pass a VCV-level fallback.

*Call (reviewer question):* no `same_codes_as_vbc` column for now. The VBC's codes would be SVCv4 codes, `codes_met` holds ACMG 2015 codes, and a crosswalk between them is a methods artifact outside this repo. The curator compares `codes_met` by eye.

`star_rule` defaults to `strict`, the SM 19 wording. `fallback` is Larry's reading (1–2 star variants
with an existing, concordant VCV classification), which is open with the authors. Either way the output
says which rule admitted each variant.

### Query catalogue

| Query | Window / lookup | Codes served (SM) | Attributes filled | Curator still checks |
|---|---|---|---|---|
| `condition_lookup` | a MONDO id or condition name | none directly; sets `condition_ids` for the others | candidate trait ids, names, their MONDO mappings and match type, SCV count in the gene | which traits fit the MDE |
| `vbc_record` | the VBC by id or HGVS | identity; CLN_CCS "reported P/LP elsewhere"; source for circularity | VBC's VCV, SCVs, aggregate, stars | — |
| `inf_same_codon` | same MANE codon, different nucleotide | MIS_INF, all six leaves (SM 6) | `classification`, `reviewStatus`, `aminoAcid`, `aa` (same/distinct), `granthamDistance`, `vbcGranthamDistance`, hints for `circularity` | acts through splicing? (moves to SPL_INF) |
| `inf_in_range` | c. range, with a consequence filter (`ptc` = nonsense/frameshift, `inframe`, `any`) | NUL_INF same exon with NMD (SM 8, 9, 13); CDS_INF PTC between VBC and alternate Met, PTC downstream of VBC (SM 8, 9); SM 15 B/LB PTCs before the alternate Met; SM 10 repeat tract and in-frame region; REG_INF/NCG_INF regions; PRD_INIT reference points (P/LP PTCs before an alternate Met, P/LP in a critical region) | as above, plus `position`, `consequence`, `ptc` position | NMD prediction, exon numbering, repeat length direction, mechanism |
| `inf_splice_site` | the same exon boundary, chosen intronic/exonic offsets (default ±1,2) | SPL_INF (SM 6 splice paths, SM 11, 12); same-exon or same-intron B/LB go through `inf_in_range` | `exonAndMotif`, `classification`, … | same splice event, prediction strength vs VBC |
| `inf_stop_lost` | other stop-lost variants; parses `p.*ext` length | NUL_INF / CDS_INF (SM 16) | `classification`, extension length | equivalent extension, polyA |
| `inf_cnv_overlap` | deletions/duplications overlapping a GRCh38 range; flags multi-gene | NUL_INF / CDS_INF (SM 13, 14, 17 ncRNA) | overlap, `genes_overlapped`, `classification` | tandem status, NMD |
| `classified_variant_summary` | counts by c. range on a chosen transcript (one row per exon or region the curator lists), in two sets of columns: every classified variant bucketed by its aggregate, at any review level and gene-wide, as the PKP2 and TRDN records do (P/LP, P/LP conflicting, VUS, B/LB, flagged only); and the SM 19-eligible P/LP and B/LB for `condition_ids` | PRD_MECH_EXON_REL; SM 18 exon override | `classifiedVariantSummaryRecord` settings and counts | — |
| `gene_plp_list` | all P/LP in the gene for `condition_ids` | POP_FRQ DAFT "known pathogenic variants" | variant list with stars | frequencies (from gnomAD) |
| `case_variant_lookup` | listed ClinVar ids or HGVS, any gene | CLN_AFF biallelic second allele; CLN_ALT SAME_ONE/SAME_REC | classification, stars, condition, `mentions_vbc`, `cites_same_residue` (hints for the second allele's `circularity`) | phase, case details |

`inf_in_range` serves many paths because the SQL is the same and only the range and consequence
filter change. The README gives, per path, which range to pass (e.g. "SM 8 orange: `c_start` = the
VBC's position, `c_end` = the alternate Met"). This keeps the query count down without hiding anything.

### Output and provenance

Each query ends by printing a one-row header (`query`, `query_version`, `release` from `manifest.json`,
and every parameter it read), then the result rows. Curators can write either one with DuckDB's
`COPY … TO` (CSV or JSON). Query ids take the form `svcv4-clinvar-gkm:<query>:<version>`, so evidence
lines can cite them.

### Acceptance

1. Run against the 13 practice variants with informative-variant data, each query must return every
   variant the bundle lists: 23 in all, 18 counted and 5 marked not counted (F8 ×1, MECP2 ×2, RUNX1 ×2).
   Where the flags disagree with the bundle (PAH circularity, NF1 stars), the README says so.
2. Also run it on the case-lookup variants in the CLN_AFF and CLN_ALT bundles.
3. A pytest test runs the queries on a small fixture extracted from the release (2–3 genes, including
   PAH and HNF4A) and checks the expected rows. A second test runs on the full release, but only when
   `release_dir` exists.

## What the trial runs showed (2026-12-16)

- **PAH c.865G>A.** The bundle's MIS_INF informative variant, c.865G>C (clinvar:102882, expert panel, P),
  has a summary that applies PS1 *because of the VBC itself*. Its summary names "c.865G>A; p.Gly289Arg".
  The bundle records `circularity` as `none found` and counts it. `mentions_vbc` would flag it. The same codon also
  has p.Gly289Glu (clinvar:3711572), a 1-star P, which fallback would admit as a distinct-amino-acid candidate.
- **NF1.** The bundle counts two 1-star P variants for SPL_INF +3.0. That is allowed only under fallback.
  The bundle records their `circularity` as `could not be checked`.
- **DYSF.** The bundle records `circularity` as `found` for p.Asp1876His (1-star LP). Its summary never names
  the VBC; it says other variants that disrupt this residue are pathogenic, and the VBC is one of them.
  A text match on the VBC's HGVS misses this, hence `cites_same_residue`.
- **Evidence codes.** VCEP summaries usually end with an "…criteria applied: …" line. Sometimes the
  narrative explains a code that was not applied, such as PP1 in an MYH7 example. Hence `codes_source`.

## Left to the builder

- Exact HGVS parsing (c. position, offsets, `p.*ext`, dup/del ranges) and the regexes. Keep them in
  macros with a comment showing examples they match.
- How the gene working set finds variants. Use the `(GENE):` name prefix, then confirm with
  `clinvarGeneList`, and check what is missed for variants with no MANE HGVS.
- The fixture extraction script and the test layout.
- README wording; keep it plain.

## Open with Larry

These two don't change the structure; each is one value or one macro, and can be filled in late.

- Star rule default: `strict`, the SM 19 wording, or `fallback`.
- Which ACMG codes count as "clinical or functional" for `predictiveEvidenceOnly`.
