# ClinVar-GKM queries for SVCv4 evidence

These DuckDB queries pull from ClinVar the data that SVCv4 codes read when a curator classifies a
variant (the VBC). Examples are informative variants at the same codon, classified truncating
variants in an exon, and the VBC's own record. They read the
[ClinVar-GKM](https://clinvar-gkm.org/) parquet release, which holds ClinVar in GA4GH GKS form.

The queries collect data; they do not score it. The rules that turn the data into points are in the
code list (`src/svcv4_model/assessment.py`) and the rule pages under `docs/reference/rules/`. Each
query returns its rows with columns named after the data-item attributes they fill
(`classification`, `reviewStatus`, `aminoAcid`, `granthamDistance`, …), plus flags that help the
curator decide what counts.

## Get the release

Download the parquet files listed in the manifest into one folder, and check each file's sha256
against the manifest:

```
https://data.clinvar-gkm.org/v1/1.3/parquet/manifest.json
https://data.clinvar-gkm.org/v1/1.3/parquet/<file>.parquet
```

The release is about 4.6 GB and is refreshed weekly. The queries read `variation`,
`propositionPathogenicity`, `scv`, `vcv`, `rcv`, `condition`, `conditionSet`, `submitter`,
`gene`, `allele`, `copyNumberChange`, `copyNumberCount`, `location` and `sequenceReference`,
plus `manifest.json`.

## Run a query

You need the DuckDB command-line tool, version 1.5 or later. From this folder:

```sh
duckdb -cmd "SET VARIABLE release_dir='/path/to/clinvar-gkm-data/1.3/2026-12-15'" \
       -cmd ".read examples/v7-pah.sql" \
       -cmd ".read setup.sql" \
       -c   ".read inf_same_codon.sql"
```

1. Set `release_dir`.
2. Set the parameters for your VBC. Copy `params.example.sql`, or one of the files in `examples/`.
3. Read `setup.sql`. It defines the shared views and macros and builds the gene's working set.
4. Read one query file.

Each query prints two results. The first is one provenance row: the query id
(`svcv4-clinvar-gkm:<query>:<version>`), the release, and every parameter set. The second is the
rows themselves. Save either with DuckDB's `COPY … TO 'file.csv'`, or run with `-csv` or `-json`.
An evidence line can cite the query id and the release as how a record was made.

## Parameters

| Variable | Example | Used for |
|---|---|---|
| `release_dir` | `'/data/clinvar-gkm/1.3/2026-12-15'` | every query |
| `gene_symbol` | `'PAH'` | the gene working set: variants ClinVar names `(PAH):`, or that list the gene |
| `mane_transcript` | `'NM_000277.3'` | positions come from ClinVar's c. HGVS on this transcript. The version may differ from ClinVar's; each row's `transcript_version` shows the one ClinVar used |
| `extra_transcripts` | `['NM_004572.4']` | other transcripts to read positions on, e.g. one with an alternative exon |
| `vbc_clinvar_id` | `'clinvar:458082'` | the VBC's record. Leave it unset for a VBC ClinVar does not have |
| `vbc_hgvs` | `['c.865G>A', 'p.Gly289Arg']` | spotting the VBC, and summaries that name it |
| `condition_ids` | `['clinvar.trait:3795']` | the MDE's ClinVar traits. Find them with `condition_lookup.sql` |
| `star_rule` | `'strict'` or `'fallback'` | which submissions count (below) |

Each query also reads a window: `codon`, `c_start`/`c_end`, `boundary_c_pos`, the GRCh38 range,
and so on. The header of each query file lists what it reads.

Positions are c. coordinates on the transcript, with intronic offsets (`c.842+1`). Exon bounds are
not in ClinVar. Take them from the transcript's NCBI RefSeq record: convert each exon feature to c.
coordinates by subtracting the CDS start and adding 1. The files in `examples/` show the
arithmetic.

## The queries

| Query | Window | Codes served | Attributes filled | The curator still checks |
|---|---|---|---|---|
| `condition_lookup` | a MONDO id or a condition name | none directly; sets `condition_ids` | candidate trait ids, names, MONDO mappings, how often the gene's submissions use each | which traits fit the MDE |
| `vbc_record` | the VBC, by id or HGVS | the VBC's identity; CLN_CCS "reported P/LP elsewhere" (SM 4) | the VBC's submissions, aggregate and stars | — |
| `inf_same_codon` | the VBC's codon, missense only | MIS_INF, all six leaves (SM 6) | `classification`, `reviewStatus`, `aminoAcid`, `granthamDistance`, `vbcGranthamDistance`, a suggested leaf | whether it acts through splicing (then SPL_INF) |
| `inf_in_range` | a c. range, with a consequence filter | NUL_INF, CDS_INF, SPL_INF (same exon or intron), REG_INF upstream of the CDS; PRD_INIT reference points | as above, plus `position`, `consequence` | NMD, exon numbering, repeat direction, mechanism |
| `inf_splice_site` | the same exon boundary, at chosen offsets | SPL_INF (SM 6, 11, 12) | `exonAndMotif`, `classification`, … | same splice event; prediction no stronger than the VBC's |
| `inf_stop_lost` | other stop-lost variants | NUL_INF, CDS_INF (SM 16) | `classification`, extension length | equivalent extension, polyA |
| `inf_cnv_overlap` | deletions, duplications and CNVs of 50 bp or more (`min_length`) overlapping a GRCh38 range | NUL_INF, CDS_INF (SM 13, 14); a whole RNA gene (SM 17) | overlap, genes touched, `classification` | tandem status, NMD |
| `classified_variant_summary` | counts per exon or region the curator lists | PRD_MECH_EXON_REL and the exon-relevance steps (SM 18) | `classifiedVariantSummaryRecord` settings and counts | — |
| `gene_plp_list` | every P/LP in the gene for the MDE | POP_FRQ, when the DAFT comes from known pathogenic variants (SM 3) | variant list with stars and VRS allele ids | frequencies (from gnomAD) |
| `case_variant_lookup` | ClinVar ids named in a case, any gene | CLN_AFF biallelic second allele; CLN_ALT SAME_ONE and SAME_REC (SM 4) | classification, stars, condition | phase and case details |

### Which range to pass, by path

`inf_in_range` serves many paths. Only the range and the consequence filter change.

| Path | Query and filter | Window |
|---|---|---|
| NUL_INF: PTCs in the same exon, with NMD (SM 8, 9) | `inf_in_range`, `'ptc'` | the VBC's exon |
| CDS_INF: PTCs between the VBC and an alternative Met (SM 8, 15) | `inf_in_range`, `'ptc'` | `c_start` = the VBC, `c_end` = the alternative Met |
| CDS_INF: PTCs downstream of the VBC (SM 8, 9) | `inf_in_range`, `'ptc'` | `c_start` = the VBC, `c_end` = the native stop |
| CDS_INF: in-frame changes in the same region or repeat tract (SM 10) | `inf_in_range`, `'inframe'` | the deleted or duplicated region, or the tract |
| SPL_INF: same canonical site (SM 11) | `inf_splice_site` | the exon boundary; offsets ±1, ±2 |
| SPL_INF: same last or first exon base (SM 6) | `inf_splice_site`, `include_boundary_base` | the exon boundary |
| SPL_INF: B/LB in the same exon or intron (SM 12) | `inf_in_range`, `'synonymous'` or `'any'`, `include_intronic` for an intron | the exon, or the intron's flanking exon ends |
| NUL_INF / CDS_INF: exon deletion or duplication (SM 13, 14) | `inf_cnv_overlap`; and `inf_in_range`, `'ptc'` over the exons removed | the exons' GRCh38 span |
| NUL_INF / CDS_INF: stop lost (SM 16) | `inf_stop_lost` | none |
| REG_INF (SM 17), promoter or 5′ UTR | `inf_in_range`, `'any'` | the region in c. coordinates (`c.-N`) |
| NCG_INF (SM 17), a whole RNA gene deleted | `inf_cnv_overlap` | the RNA gene's GRCh38 span |

Two windows are not covered yet. The queries read c. HGVS only, so variants in a non-coding RNA
gene (written `n.`) have no position. A 3′ UTR position (`c.*N`) has no position either. For
these, look the variants up in ClinVar directly.
| Exon relevance (SM 18) | `classified_variant_summary` | one range per exon or region |

## Which submissions count

SM 19 counts a variant classified under SVCv4, or one with a 3- or 4-star ClinVar classification.
Its classification must be for the same MDE, or an allelic MDE with the same mechanism, and must
not rest on the VBC. Every informative-variant row carries these columns:

| Column | Meaning |
|---|---|
| `condition_match` | the submission's condition is in `condition_ids` (for a set, any member is). Submissions for other conditions are shown, never admitted |
| `admitted_by` | `svcv4_star_3_4`: a 3- or 4-star submission. `fallback_concordant`: only with `star_rule = 'fallback'`, a 1- or 2-star submission for a variant that has no 3- or 4-star submission for the condition, whose aggregate for the condition is criteria-provided, not conflicting, and on the same side (P/LP, VUS or B/LB). Empty: not admitted, shown for context |
| `reviewStatus` | the admitting record's stars, e.g. `3 stars` |
| `codes_met`, `codes_source` | the ACMG/AMP 2015 codes in the evidence summary, with their strength suffixes. `applied list` when the summary lists them ("…criteria applied: …", or a closing "In summary, …: PVS1 and PM2_supporting"); `narrative` when they are picked out of the text, which can also name codes that were not met |
| `mentions_vbc` | the summary names the VBC as written in `vbc_hgvs` |
| `cites_same_residue` | the summary rests on other variants at the same residue or codon: it says so, or it applies PS1 or PM5 |
| `predictiveEvidenceOnly` | for an LP: none of `codes_met` is clinical or functional (the list is in `clinical_or_functional_codes()` in `setup.sql`) |

`star_rule` is `strict` by default, which is SM 19's wording. `fallback` is a reading still open
with the authors. Either way, the output says which rule admitted each row.

The data item's `circularity` (`none found`, `found` or `could not be checked`) is the curator's
call; no query sets it. `mentions_vbc` and `cites_same_residue` are hints:

- if either is true, read the summary; if it uses the VBC, the value is `found`;
- if both are false, that does not prove `none found`, because a summary can rely on the VBC
  without naming it;
- if the summary gives no basis for its classification, the value is `could not be checked`.

## What the trial runs showed

Run against the 23 informative variants listed in 13 practice-variant bundles, every query found
its variants. The tests are in `tests/clinvar_gkm/test_acceptance.py`. In some places the flags
and the bundles disagree:

- **PAH c.865G>A.** The bundle counts c.865G>C (expert panel, P) and records `circularity` as
  `none found`. The summary names "c.865G>A; p.Gly289Arg" and applies PS1 because of it, so
  `mentions_vbc` is true.
- **DYSF c.5626G>A.** The bundle records `circularity` as `found` for p.Asp1876His, a 1-star LP.
  The summary never names the VBC; it says other variants that disrupt this residue are
  pathogenic. `mentions_vbc` is false and `cites_same_residue` is true.
- **NF1 c.3496G>C.** The bundle counts two 1-star P variants for SPL_INF. They are admitted only
  under `fallback`.
- **RS1 c.76G>T.** The narrative names PS4 only to say it was not met. The closing sentence
  applies PVS1 and PM2_supporting, so `predictiveEvidenceOnly` is true. The bundle counts the
  variant anyway, on the PVS tab's instruction.
- **MECP2 and RUNX1.** The variants the bundles leave out come back with the reason. MECP2's were
  classified for another condition (`condition_match` false). RUNX1's are LPs on predictive and
  population evidence alone (`predictiveEvidenceOnly` true).

## Timings

On a laptop, against the full 2026-12-15 release:

- `setup.sql` for PAH takes about 14 seconds, most of it finding the gene's variants;
- after that, most queries return in under a second, and `gene_plp_list` in about 4 seconds.

So a session that runs several queries for one VBC pays the setup once.

## Tests

`tests/clinvar_gkm/` runs every query against a small cut of the release kept in
`tests/fixtures/clinvar_gkm/` (PAH, HNF4A and RS1; made with `tools/make_fixture.sql`). To also run
the tests that need the full release, point `CLINVAR_GKM_RELEASE` at it:

```sh
CLINVAR_GKM_RELEASE=/path/to/clinvar-gkm-data/1.3/2026-12-15 uv run pytest tests/clinvar_gkm
```

## Attribution

These queries read data derived from NCBI's ClinVar. If you use or redistribute the data,
attribute ClinVar as the source and cite it: Landrum MJ, et al. ClinVar: updates to support
classifications of both germline and somatic variants. *Nucleic Acids Res.* 2025;53(D1):D1313–D1321.
doi:10.1093/nar/gkae1090. Cite ClinVar-GKM (doi:10.5281/zenodo.18343663) if you used its files.

ClinVar's disclaimer applies: the information is not intended for direct diagnostic use or medical
decision-making without review by a genetics professional. ClinVar-GKM is not an NCBI, NLM or NIH
product and is not endorsed by them.
