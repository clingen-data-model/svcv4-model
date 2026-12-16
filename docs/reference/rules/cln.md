# Rules as documented: CLN

!!! warning "Rules as documented"

    SVCv4 rules as documented in the October 2026 drafts and the November 2026 review version;
    the rules are owned by the specification (CSpec), not this model.

The scoring tables for the Clinical Observations (CLN) codes —
[`CLN_AFF`](../../explore/codes/CLN_AFF.md), [`CLN_DNV`](../../explore/codes/CLN_DNV.md),
[`CLN_ALT`](../../explore/codes/CLN_ALT.md), [`CLN_UAF`](../../explore/codes/CLN_UAF.md) and
[`CLN_CCS`](../../explore/codes/CLN_CCS.md) — as written in SVCv4 Supplementary Material 4. The
code pages say what each line records and which data items it holds; this page says how the
drafts score it. When the rules are published in CSpec, this page will link there instead.

In the tables, ✅ marks an SVCv4 code and ⬦ a case-type code (a cell) in this model's registry;
the SM tables give the rows and points, not these names. Each cell is a row under *Cells* on its
code page. Attribute names in the cross-reference tables are the `Case` fields of the
[case applicability matrix](../case-applicability.md).

## `CLN` — category roll-up

`CLN` is the Clinical Observations evidence concept (parent code; no cap), collecting five codes
— pathogenic **`CLN_AFF`**, **`CLN_DNV`**, **`CLN_CCS`** and benign **`CLN_ALT`**, **`CLN_UAF`**
(manuscript Table 3). The category total is the **sum of the sub-codes that survive two cross-code
override rules**.

Both rules are *removals*, applied to the summed CLN sub-codes (order-independent):

**1 — `CLN_CCS` exclusivity** (SM 4). When `CLN_CCS` scores positive points (any value above
0.0), mark **`CLN_AFF`, `CLN_ALT`, `CLN_UAF` as NA**; keep only **`CLN_CCS` + `CLN_DNV`**. A
robust case-control study supersedes individual proband counting.

**2 — `POP_FRQ` gate** (SM 4 Fig 1 / L27). The pathogenic **counting** codes **`CLN_AFF` +
`CLN_DNV`** are awarded **only when the VBC is rare** — its `POP_FRQ` score is `0.0` or `−1.0`. If
the VBC is common enough to earn `−3.0` or `−6.0` from `POP_FRQ`, **`CLN_AFF` and `CLN_DNV` are NA
(zeroed)**: a common variant's presence in affected probands is not pathogenic evidence. **Benign
codes (`CLN_UAF`, `CLN_ALT`) are *not* POP-gated.**

**Transcript gate** (SM 4 Tables 1–3). `CLN_AFF` and `CLN_DNV` points are assigned only when the
exon containing the VBC is in **all** clinically relevant transcripts; when it is in **most**, the
points are **halved**, and when it is in **few**, the rows do not apply. The code list reads the
tier as a gate (`transcriptRelevance.exonRelevanceTier`) with `transcript_gate`
`{All: 1.0, Most: 0.5, Few: 0.0}` on both codes.

## `CLN_AFF` — affected observations

Evidence Code Cap **≥ 0** (SM 4 Tables 1 & 2). A `CLN_AFF` score is built **per unrelated
proband**, then **summed** across probands (SM 4 L29/L80).

**Which table(s) apply is set by the MDE's MOI.** `CLN_AFF` is the **sum of its cells from both
tables**, where MOI determines which are populated (SM 4 L28/L77/L80):

| MOI | Monoallelic (Table 1) | Biallelic (Table 2) |
|---|---|---|
| AD, XLD | ✔ | — |
| AR | — | ✔ |
| **XLR** | ✔ affected males | ✔ affected females |
| **Semidominant** | ✔ heterozygotes | ✔ biallelic individuals |
| **Mitochondrial** | ✔ weighed by heteroplasmy | — |

For most MOIs only one table's cells are used; for **XLR** and **semidominant** cells from both
can, and they are summed. For a **mitochondrial** MDE the analyst checks that the heteroplasmy level
fits the tissue and the severity before assigning points. SM 4 Table 1's footnote has hemizygous
cover X and Y, but no Y-linked MDE is routed; whether Y-linked MDEs are in scope is open with the
authors. **The per-cell scores are identical either way** — only which cells are
non-empty changes.

1. **Cell** — each unique (phenotype × other causes × second-variant) **cell** yields a per-case
   score and its own case-type code.
2. **Aggregation** — for each cell, `n × per-case` summed across the probands of that cell type.
3. **Roll-up** — `CLN_AFF` = Σ of the cells of Tables 1 and 2 (MOI sets which are populated;
   XLR/SD can draw on both), range **≥ 0**.

**Cell ids.** `CLN_AFF_<TABLE>_…` — **only `CLN_AFF` is an official SVCv4 code**; the suffix
names the cell so every cell line has a stable name. `TABLE` = `MONO`/`BIAL`.

- **Monoallelic** cells are `<PHENO>_<CAUSES>`: `PHENO` = `SPEC` (specific) / `CONS`
  (consistent); `CAUSES` = `EXCL` (other causes excluded) / `OPEN` (another cause still
  possible). The cancer-hotspot cells are `HOT_MANY` / `HOT_FEW`.
- **Biallelic** cells are `<ROW>_<COL>`: `ROW` = `RARE` (other causes excluded, co-occ 0.0001 or
  less) / `UNCM` (other causes excluded, co-occ above 0.0001 to 0.01) / `OPEN` (another cause
  still possible); `COL` = `CTP` confirmed-trans P/LP · `ATP` assumed-trans P/LP · `CTV`
  confirmed-trans VUS · `HOM` homozygous · `NON` none. Co-occurrence does not apply to `HOM` and
  `NON`, so their row is `EXCL` or `OPEN`.

### Monoallelic — Table 1 *(when the MDE is monoallelic-inherited)*

| Case-type code | Cell | Per-case | Aggregation | Official? | SM 4 (Table 1) |
|---|---|---|---|---|---|
| `CLN_AFF_MONO_SPEC_EXCL` | Specific · other causes excluded | **+1.0** | `n × +1.0` | ⬦ | specific; non-genetic unlikely **and** all relevant genes tested **and** no add'l variant |
| `CLN_AFF_MONO_SPEC_OPEN` | Specific · another cause possible | **+0.5** | `n × +0.5` | ⬦ | specific; non-genetic not excluded **or** limited testing **or** add'l VUS |
| `CLN_AFF_MONO_CONS_EXCL` | Consistent · other causes excluded | **+0.5** | `n × +0.5` | ⬦ | consistent; other causes excluded |
| `CLN_AFF_MONO_CONS_OPEN` | Consistent · another cause possible | **+0.25** | `n × +0.25` | ⬦ | consistent; another cause possible |
| `CLN_AFF_MONO_HOT_MANY` | Cancer hotspot, reported 10 or more times | **+2.0** | see § | ⬦ | hotspot row |
| `CLN_AFF_MONO_HOT_FEW` | Cancer hotspot, reported 2 to 9 times | **+1.0** | see § | ⬦ | hotspot row |

Two rows of Table 1 have no cell: a proband whose phenotype an additional P/LP variant explains
is scored under [`CLN_ALT`](#cln_alt-alternate-cause), and one whose phenotype is not consistent
with the MDE under [`CLN_UAF`](#cln_uaf-unaffected-observations).

§ The hotspot rows count reports in a cancer hotspot database. Whether they are scored once per
variant or once per proband is not yet settled.

### Biallelic — Table 2 *(when the MDE is biallelic-inherited)*

| Case-type code | Cell | Per-case | Aggregation | Official? | SM 4 (Table 2) |
|---|---|---|---|---|---|
| `CLN_AFF_BIAL_RARE_CTP` | Rare co-occ · confirmed-trans P/LP | **+3.0** | `n × +3.0` | ⬦ | co-occ ≤ 0.0001 |
| `CLN_AFF_BIAL_RARE_ATP` | Rare co-occ · assumed-trans P/LP | **+1.5** | `n × +1.5` | ⬦ | co-occ ≤ 0.0001 |
| `CLN_AFF_BIAL_RARE_CTV` | Rare co-occ · confirmed-trans VUS | **+1.5** | `n × +1.5` | ⬦ | co-occ ≤ 0.0001 |
| `CLN_AFF_BIAL_UNCM_CTP` | Uncommon co-occ · confirmed-trans P/LP | **+2.0** | `n × +2.0` | ⬦ | co-occ 0.0001–0.01 |
| `CLN_AFF_BIAL_UNCM_ATP` | Uncommon co-occ · assumed-trans P/LP | **+1.0** | `n × +1.0` | ⬦ | co-occ 0.0001–0.01 |
| `CLN_AFF_BIAL_UNCM_CTV` | Uncommon co-occ · confirmed-trans VUS | **+1.0** | `n × +1.0` | ⬦ | co-occ 0.0001–0.01 |
| `CLN_AFF_BIAL_OPEN_CTP` | Another cause possible‡ · confirmed-trans P/LP | **+1.0** | `n × +1.0` | ⬦ | other-causes-possible row |
| `CLN_AFF_BIAL_OPEN_ATP` | Another cause possible‡ · assumed-trans P/LP | **+0.75** | `n × +0.75` | ⬦ | other-causes-possible row |
| `CLN_AFF_BIAL_OPEN_CTV` | Another cause possible‡ · confirmed-trans VUS | **+0.5** | `n × +0.5` | ⬦ | other-causes-possible row |
| `CLN_AFF_BIAL_EXCL_HOM` | Homozygous VBC · other causes excluded | **+1.0** | `n × +1.0` | ⬦ | homozygous; excluded (co-occ N/A) |
| `CLN_AFF_BIAL_OPEN_HOM` | Homozygous VBC · another cause possible‡ | **+0.5** | `n × +0.5` | ⬦ | homozygous; possible (co-occ N/A) |
| `CLN_AFF_BIAL_EXCL_NON` | Other causes excluded · none† | **+0.0** | `n × +0.0` | ⬦ | col 5 |
| `CLN_AFF_BIAL_OPEN_NON` | Another cause possible‡ · none† | **+0.0** | `n × +0.0` | ⬦ | col 5 |

As in Table 1, a proband whose phenotype an additional P/LP variant (different gene) explains is
scored under `CLN_ALT`, and one whose phenotype is not consistent under `CLN_UAF`; neither has a
`CLN_AFF` cell.

### Roll-up

| Code | Node | Value | Official? | SM 4 |
|---|---|---|---|---|
| `CLN_AFF` | **Roll-up** = Σ of the cells of Tables 1 and 2 (MOI sets which contribute; XLR/SD can sum both) | **≥ 0** | ✅ | L28/L77/L80 |

† **none** = heterozygous VBC with no 2nd variant, or 2nd variant in *cis*, or unknown phase, or
a VUS assumed (not confirmed) in trans.
‡ **another cause possible (`OPEN`)** = not all relevant genes tested **or** high number of
unexplained cases **or** non-genetic etiology cannot be excluded **or** an additional plausible
VUS is present.

Per-case scores: `+3.0, +2.0, +1.5, +1.0, +0.75, +0.5, +0.25, +0.0`. The rolled-up `CLN_AFF` is
the sum over probands (≥ 0, no cap at this layer — the Summary Table shows `≥ 0`).

### Other causes — `EXCL`, and its counterpart `OPEN`

**`EXCL` (other causes excluded) is the same composite condition wherever it appears in
`CLN_AFF`:**

> `covers_all_genes_relevant_to_mde` = TRUE **and** `non_genetic_etiology_excluded` = TRUE
> **and** no VUS in `additional_variants[].classification`.

(A P/LP additional variant is *not* part of EXCL — the proband is scored under `CLN_ALT`. So EXCL
means "all relevant genes tested **and** non-genetic cause unlikely **and** no competing VUS.")
**`OPEN`** is the plain negation: `covers_all`≠TRUE **or** `non_genetic`≠TRUE **or** a VUS
additional variant. Testing alone does not decide it: an exome that also found a plausible VUS
is `OPEN`. The `testingExtent` value on an observation (`THOROUGH` / `LIMITED`) describes the
testing only.

| | Other causes excluded | Another cause possible |
|---|---|---|
| **Monoallelic** | `SPEC_EXCL`, `CONS_EXCL` | `SPEC_OPEN`, `CONS_OPEN` |
| **Biallelic** | `RARE_*`, `UNCM_*` (by co-occurrence), `EXCL_HOM`, `EXCL_NON` | `OPEN_*` |

Biallelic adds a **co-occurrence** dimension monoallelic lacks: an `EXCL` heterozygote is placed
in `RARE` or `UNCM` by `compound_het_variant.co_occurrence_likelihood`. When that likelihood is
not established (neither `LT_0_0001` nor `BETWEEN_0_0001_0_01`), Table 2 has no excluded-row
cell for the proband; this model places it in the `OPEN` row, as the
[reference scorer](../scoring.md) does.

### Which attributes reach each monoallelic cell

| Code | Required attributes → values |
|---|---|
| `CLN_AFF_MONO_SPEC_EXCL` | `pheno_specificity_for_mde`=SPECIFIC · `covers_all_genes_relevant_to_mde`=TRUE · `non_genetic_etiology_excluded`=TRUE · no P/LP or VUS in `additional_variants[].classification` |
| `CLN_AFF_MONO_SPEC_OPEN` | `pheno_specificity_for_mde`=SPECIFIC · *open*‖ |
| `CLN_AFF_MONO_CONS_EXCL` | `pheno_specificity_for_mde`=CONSISTENT · `covers_all_genes_relevant_to_mde`=TRUE · `non_genetic_etiology_excluded`=TRUE · no P/LP or VUS add'l |
| `CLN_AFF_MONO_CONS_OPEN` | `pheno_specificity_for_mde`=CONSISTENT · *open*‖ |
| `CLN_AFF_MONO_HOT_MANY` | a cancer hotspot database count of 10 or more *(no `Case` attribute yet)* |
| `CLN_AFF_MONO_HOT_FEW` | a cancer hotspot database count of 2 to 9 *(no `Case` attribute yet)* |

‖ *open* = `covers_all_genes_relevant_to_mde`≠TRUE **or** `non_genetic_etiology_excluded`≠TRUE
**or** a VUS in `additional_variants[].classification`.

A proband with ≥1 `additional_variants[].classification` ∈ {P, LP} goes to `CLN_ALT`; one with
`pheno_specificity_for_mde`=INCONSISTENT goes to `CLN_UAF`.

### Every cell of Table 2

SM 4 Table 2 is a **5 × 5 grid (25 positions)**. Its last two rows (an alternate cause; a phenotype
that is not consistent) send the proband to another code, and the co-occurrence rows do not apply
to a homozygote. The grid shows the cell id (abbreviated `…` = `CLN_AFF_BIAL_`) and score for
every position:

| Row ＼ Col | `CTP` | `ATP` | `CTV` | `HOM` | `NON` |
|---|---|---|---|---|---|
| **RARE** (excluded, co-occ ≤ 0.0001) | `…RARE_CTP` +3.0 | `…RARE_ATP` +1.5 | `…RARE_CTV` +1.5 | `…EXCL_HOM` +1.0 ¹ | `…EXCL_NON` 0 ² |
| **UNCM** (excluded, co-occ 0.0001–0.01) | `…UNCM_CTP` +2.0 | `…UNCM_ATP` +1.0 | `…UNCM_CTV` +1.0 | `…EXCL_HOM` +1.0 ¹ | `…EXCL_NON` 0 ² |
| **OPEN** (another cause possible) | `…OPEN_CTP` +1.0 | `…OPEN_ATP` +0.75 | `…OPEN_CTV` +0.5 | `…OPEN_HOM` +0.5 | `…OPEN_NON` 0 ² |
| **ALT-CAUSE** (P/LP alt, diff gene) | → `CLN_ALT` ³ | → `CLN_ALT` ³ | → `CLN_ALT` ³ | → `CLN_ALT` ³ | → `CLN_ALT` ³ |
| **NOT-CONSISTENT** (INCONSISTENT) | → `CLN_UAF` ⁴ | → `CLN_UAF` ⁴ | → `CLN_UAF` ⁴ | → `CLN_UAF` ⁴ | → `CLN_UAF` ⁴ |

Where positions share a code, or have none:

- ¹ **`HOM` · RARE = UNCM.** Co-occurrence is the likelihood of *two heterozygous* variants — it is
  undefined for a homozygote, so `RARE×HOM` and `UNCM×HOM` have the *same* signature (homozygous ·
  other causes excluded) → one code `…EXCL_HOM`. Only other causes distinguish HOM (`EXCL_HOM`
  +1.0 vs `OPEN_HOM` +0.5). A curator can never assign a homozygote to a co-occurrence row.
- ² **`NON` · two codes, both 0.** A het with no valid in-trans 2nd variant earns 0 biallelic
  points in every row. The excluded rows share `…EXCL_NON`; the open row is `…OPEN_NON`. They are
  kept apart, as `EXCL_HOM` and `OPEN_HOM` are, so the line records whether other causes were
  excluded.
- ³ **ALT-CAUSE · no `CLN_AFF` cell.** A P/LP alternate cause (different gene) is scored under
  `CLN_ALT`.
- ⁴ **NOT-CONSISTENT · no `CLN_AFF` cell.** An inconsistent phenotype is scored under `CLN_UAF`.

**⇒ 13 biallelic cells:** `RARE_{CTP,ATP,CTV}`, `UNCM_{CTP,ATP,CTV}`, `OPEN_{CTP,ATP,CTV}`,
`EXCL_HOM`, `OPEN_HOM`, `EXCL_NON`, `OPEN_NON` (each prefixed `CLN_AFF_BIAL_`); with Table 1's six,
`CLN_AFF` has 19 cells. Distinct cells keep distinct codes even when their point values coincide —
e.g. `…RARE_ATP` and `…RARE_CTV` are both `+1.5` but are different cells (different second-variant
status).

**Co-occurrence likelihood.** For a biallelic evaluation where the VBC is heterozygous, the
compound-het variant carries `co_occurrence_likelihood` — the gnomAD co-occurrence bucket
(`≤0.0001` / `>0.0001–0.01`, or `NOT_ASSESSED`) that SM 4's Table 2 uses to select a row, computed
as (in-trans + unphased counts) / gnomAD v2 exome total.

### Which attributes reach each biallelic cell

`excl♦` = `covers_all_genes_relevant_to_mde`=TRUE **and** `non_genetic_etiology_excluded`=TRUE
**and** no VUS additional variant. All rows require `pheno_specificity_for_mde`≠INCONSISTENT and no
P/LP additional variant.

| Code | `vbc_zygosity` | `compound_het_variant.classification` | `.phase_confidence` | `.co_occurrence_likelihood` | excl♦ | per-case |
|---|---|---|---|---|---|---|
| `CLN_AFF_BIAL_RARE_CTP` | HET | P/LP | HIGH | `LT_0_0001` | ✓ | +3.0 |
| `CLN_AFF_BIAL_RARE_ATP` | HET | P/LP | ≠HIGH | `LT_0_0001` | ✓ | +1.5 |
| `CLN_AFF_BIAL_RARE_CTV` | HET | VUS | HIGH | `LT_0_0001` | ✓ | +1.5 |
| `CLN_AFF_BIAL_UNCM_CTP` | HET | P/LP | HIGH | `BETWEEN_0_0001_0_01` | ✓ | +2.0 |
| `CLN_AFF_BIAL_UNCM_ATP` | HET | P/LP | ≠HIGH | `BETWEEN_0_0001_0_01` | ✓ | +1.0 |
| `CLN_AFF_BIAL_UNCM_CTV` | HET | VUS | HIGH | `BETWEEN_0_0001_0_01` | ✓ | +1.0 |
| `CLN_AFF_BIAL_OPEN_CTP` | HET | P/LP | HIGH | *(any)* | ✗ *(or ✓ with `NOT_ASSESSED`)* | +1.0 |
| `CLN_AFF_BIAL_OPEN_ATP` | HET | P/LP | ≠HIGH | *(any)* | ✗ *(or ✓ with `NOT_ASSESSED`)* | +0.75 |
| `CLN_AFF_BIAL_OPEN_CTV` | HET | VUS | HIGH | *(any)* | ✗ *(or ✓ with `NOT_ASSESSED`)* | +0.5 |
| `CLN_AFF_BIAL_EXCL_HOM` | HOM | — | — | N/A | ✓ | +1.0 |
| `CLN_AFF_BIAL_OPEN_HOM` | HOM | — | — | N/A | ✗ | +0.5 |
| `CLN_AFF_BIAL_EXCL_NON` | HET | none / *cis* / absent / (VUS·≠HIGH) / B / LB | — | — | ✓ | +0.0 |
| `CLN_AFF_BIAL_OPEN_NON` | HET | none / *cis* / absent / (VUS·≠HIGH) / B / LB | — | — | ✗ | +0.0 |

A proband with ≥1 P/LP additional variant (different gene) goes to `CLN_ALT`; one with
`pheno_specificity_for_mde`=INCONSISTENT goes to `CLN_UAF`.

The **homozygous** cells never read `compound_het_variant.co_occurrence_likelihood`
(co-occurrence of two heterozygous variants is meaningless for a homozygote), so the table carries
a single **`CLN_AFF_BIAL_EXCL_HOM`** (homozygous · other causes excluded → `+1.0`) plus
**`CLN_AFF_BIAL_OPEN_HOM`** (homozygous · another cause possible → `+0.5`).

## `CLN_DNV` — de novo observations

Evidence Code Cap **≥ 0, no cap** (manuscript Table 3). Scored **per de-novo proband** and
**additive on `CLN_AFF`** — a de-novo affected proband is counted under *both* codes (SM 4: an NF1
de-novo proband with confirmed parentage and the full range of features earns `CLN_AFF (+1.0)`
**and** `CLN_DNV (+7.0)`). The same proband appears as a case under a `CLN_AFF` cell and under a
`CLN_DNV` cell. Cross-proband sum, ≥ 0, no cap.

**De-novo eligibility (the gate).** A proband is eligible only when **both parents are unaffected
for the MDE and both parental samples tested negative for the VBC** (SM 4: *"No evidence should be
awarded based on phenotypically unaffected parents who have not been genotyped"*). This is read from
the case's relatives, not from a de-novo flag.

**Eligibility (parents genotyped VBC-negative) is separate from parentage confirmation.** The
"confirmed / unconfirmed" column is *not* the eligibility gate — it asks whether identity/genomic
testing proved the samples came from the biological parents. Both columns require genotyped
VBC-negative parents; they differ only in whether parentage was confirmed. (The
[reference scorer](../scoring.md)'s `_is_de_novo` additionally requires
`confirmed_parental_relationship == TRUE`, which would make the *unconfirmed* cells unreachable — a
discrepancy to reconcile; the table below follows the SM 4 structure, where both columns are
reachable.)

1. **Cell** — each unique (phenotype × parentage-confirmation) **cell** yields a per-case score and
   its own case-type code (the `SPECIFIC` row is monoallelic-only). For unconfirmed parentage the
   cell also depends on the **de novo rate band** of the MDE; for a VBC outside coding and
   adjacent intronic regions the `NONCOD` cells replace the phenotype rows.
2. **Aggregation** — for each cell, `n × per-case` summed across that cell's eligible de-novo
   probands.
3. **Roll-up** — `CLN_DNV` = Σ of the cells across probands, **≥ 0, no cap** (manuscript
   Table 3).

Table 3: rows = phenotype consistency, columns = parentage confirmation, with the unconfirmed
column split by de novo rate. The **SPECIFIC row is mono-allelic only** — biallelic disorders fold
`SPECIFIC → CONSISTENT` (Table 2 has no SPECIFIC tier), so the `SPEC_*` cells are reachable only for
monoallelic MOIs.

**Which MOIs apply** (SM 4 De novo §; `moi_applicability` on `CLN_DNV`):

| Parentage | MOIs |
|---|---|
| confirmed | AD, SD, AR (the `CONSISTENT` row only), XLD, XLR |
| not confirmed | AD, SD, XLD, XLR males only |
| *(never)* | mitochondrial |

| Case-type code | phenotype | parentage | de novo rate | per-case |
|---|---|---|---|---|
| `CLN_DNV_SPEC_CONF`        | SPECIFIC *(mono only)* | confirmed   | —                   | **+7.0** |
| `CLN_DNV_SPEC_UNCONF_HIGH` | SPECIFIC *(mono only)* | unconfirmed | 50% or more         | **+6.0** |
| `CLN_DNV_SPEC_UNCONF_MID`  | SPECIFIC *(mono only)* | unconfirmed | 10–49%              | **+4.0** |
| `CLN_DNV_SPEC_UNCONF_LOW`  | SPECIFIC *(mono only)* | unconfirmed | 5–9%                | **+3.0** |
| `CLN_DNV_SPEC_UNCONF_NONE` | SPECIFIC *(mono only)* | unconfirmed | under 5%, or unknown | **0.0** |
| `CLN_DNV_CONS_CONF`        | CONSISTENT             | confirmed   | —                   | **+4.0** |
| `CLN_DNV_CONS_UNCONF_HIGH` | CONSISTENT             | unconfirmed | 50% or more         | **+3.0** |
| `CLN_DNV_CONS_UNCONF_MID`  | CONSISTENT             | unconfirmed | 10–49%              | **+2.0** |
| `CLN_DNV_CONS_UNCONF_NONE` | CONSISTENT             | unconfirmed | 9% or less, or unknown | **0.0** |
| `CLN_DNV_NONCOD_CONF`      | either *(VBC outside coding / adjacent intronic)* | confirmed   | — | **+1.0** |
| `CLN_DNV_NONCOD_UNCONF`    | either *(VBC outside coding / adjacent intronic)* | unconfirmed | — | **0.0** |

Eleven cells. Biallelic-SPECIFIC probands land in the `CONS_*` cells. The consistent row has no
5–9% band. A proband whose phenotype is not consistent with the MDE has no `CLN_DNV` cell; it is
scored under `CLN_UAF`. The de novo rate is the share of cases of the MDE in which the causative
variant arose de novo; it is needed only when parentage is not confirmed. Post-zygotic mosaic
events use the **same weights** (SM 4 caveats: exclude CHIP variants, monogenic mosaic entities
only, watch revertants) — a mosaic proband resolves to the same cells, not new codes. (The
reference scorer still uses a single unconfirmed value per row, `+2.0` / `+1.0`, from drafts
before October 2026.)

| Code | pheno row | `confirmed_parental_relationship` | `relatives[]` (both parents) | MOI |
|---|---|---|---|---|
| `CLN_DNV_SPEC_CONF`       | `SPECIFIC`     | `TRUE`   | genotyped, VBC-absent, unaffected | mono, not MT |
| `CLN_DNV_SPEC_UNCONF_*`   | `SPECIFIC`     | ≠ `TRUE` | genotyped, VBC-absent, unaffected | AD, SD, XLD, XLR male |
| `CLN_DNV_CONS_CONF`       | `CONSISTENT` † | `TRUE`   | genotyped, VBC-absent, unaffected | any but MT |
| `CLN_DNV_CONS_UNCONF_*`   | `CONSISTENT` † | ≠ `TRUE` | genotyped, VBC-absent, unaffected | AD, SD, XLD, XLR male |
| `CLN_DNV_NONCOD_CONF`     | *(either)*     | `TRUE`   | genotyped, VBC-absent, unaffected | any but MT |
| `CLN_DNV_NONCOD_UNCONF`   | *(either)*     | ≠ `TRUE` | genotyped, VBC-absent, unaffected | AD, SD, XLD, XLR male |

† includes biallelic probands whose `pheno_specificity_for_mde` is `SPECIFIC` (folded). The rate
band (`_HIGH` / `_MID` / `_LOW` / `_NONE`) follows `mde.de_novo_rate_percent` and the `NONCOD` row
`vbc.region` in the workflow parameters; the practice examples record the band on the de novo
observation (`deNovoRateBand`), and the code list reads the region there too (`vbcRegion`).

## `CLN_ALT` — alternate cause

**Benignity-only (≤ 0)** (SM 4 Table 4). The VBC is seen in an **affected** individual whose
phenotype is already explained by a **P/LP alternate cause**. Scored **per individual**, summed.
The cells are split by *where* the alternate variant sits:

- **`CLN_ALT_SAME_*`** — the alternate P/LP is in the **same gene** as the VBC.
- **`CLN_ALT_OTHER_*`** — the alternate P/LP is in a **different gene** associated with the
  phenotype.

Not applicable to AR MDEs or MDEs with multiple genetic contributions — except the semidominant
`_REC` case below (SM 4's BRCA2 / Fanconi example: a P variant confirmed in trans that would give a
severe biallelic phenotype, which is *not* observed).

1. **Cell** — the alternate variant's location and the phenotype-severity row select a
   per-individual score.
2. **Aggregation** — `n × per-case` summed across the individuals of that cell.
3. **Roll-up** — `CLN_ALT` = Σ its cells, **benignity-only (≤ 0)**.

| Case-type code | phenotype severity vs expectation | per-case |
|---|---|---|
| `CLN_ALT_SAME_BOTH` / `CLN_ALT_OTHER_BOTH` | more severe than expected, **or** ≥ expected for >1 allele (both alleles contribute) | **0.0** |
| `CLN_ALT_SAME_ONE` / `CLN_ALT_OTHER_ONE`   | **not** more severe (only the alternate allele contributes) | **−0.5** |
| `CLN_ALT_SAME_REC`                         | recessive/biallelic phenotype **not** observed despite VBC + alt in trans, penetrance >80% (**same gene only**) | **−1.0** |

There is **no `CLN_ALT_OTHER_REC` cell** — the `−1.0` row is same-gene only (Table 4).

| Code | alt-variant location | `pheno_severity` | penetrance |
|---|---|---|---|
| `CLN_ALT_SAME_BOTH` / `CLN_ALT_OTHER_BOTH` | same / different gene | `MONO_GT_OR_BIALLELIC_EQ_EXPECTED` | — |
| `CLN_ALT_SAME_ONE` / `CLN_ALT_OTHER_ONE`   | same / different gene | `MONO_EQ_EXPECTED`                  | — |
| `CLN_ALT_SAME_REC`                         | same gene             | `BIALLELIC_LT_EXPECTED`             | >80% |

## `CLN_UAF` — unaffected observations

**Benignity-only (≤ 0)** (SM 4 Table 5). Scored **per well-phenotyped unaffected individual**
(unrelated, one per family), then **summed** across individuals. An unaffected individual only counts if they are **within the age
range of the penetrance estimate** (age-matched); if penetrance is unknown, or the individual is
younger than the penetrance window, no points are awarded.

**Age-matched penetrance gate.** SM 4: *"the unaffected individual needs to be in the age range of
the penetrance estimate to be considered … If the penetrance estimates are unknown for the MDE, then
no points should be applied."* So an unaffected carrier who is too young (or an MDE with unknown
penetrance) scores zero, not a negative value.

1. **Cell** — each (signature column × penetrance band) is a distinct scoring opportunity → its
   own case-type code.
2. **Aggregation** — for each cell, `n × per-case` summed across that cell's well-phenotyped
   unaffected individuals.
3. **Roll-up** — `CLN_UAF` = Σ of the cells, **benignity-only (≤ 0)**; feeds the **CLN** category
   (cross-proband sum; `CLN_CCS` exclusivity is handled at aggregation).

Table 5 lists **four columns** — *dominant/SD* (`DOM`), *rec/XL homozygous-or-hemizygous*
(`HOM`), *rec/XL confirmed-trans P* (`TRANSP`), *rec/XL confirmed-trans LP* (`TRANSLP`) — and three
penetrance rows, near 100% (`NEAR`), 80–100% (`HIGH`) and under 80% (`LOW`). Cells are named
`CLN_UAF_<column>_<row>`. A rec/XL het with **no** confirmed-trans P/LP (or unknown phase) is `0`
→ `CLN_UAF_NON`.

| Penetrance (age-matched) | `DOM` | `HOM` | `TRANSP` | `TRANSLP` |
|---|---|---|---|---|
| near 100% (`NEAR`) | **−4.0** | **−4.0** | **−4.0** | **−2.0** |
| 80–100% (`HIGH`)   | **−2.0** | **−2.0** | **−2.0** | **−1.0** |
| <80% / unknown (`LOW`) | **0.0** | **0.0** | **0.0** | **0.0** |

| Case-type code | column | penetrance | per-case |
|---|---|---|---|
| `CLN_UAF_DOM_NEAR` / `_HOM_NEAR` / `_TRANSP_NEAR` | dom/SD · rec/XL homo/hemi · rec/XL confirmed-trans P | near 100% | **−4.0** |
| `CLN_UAF_DOM_HIGH` / `_HOM_HIGH` / `_TRANSP_HIGH` | *(same)* | 80–100% | **−2.0** |
| `CLN_UAF_TRANSLP_NEAR` | rec/XL confirmed-trans **LP** | near 100% | **−2.0** |
| `CLN_UAF_TRANSLP_HIGH` | rec/XL confirmed-trans **LP** | 80–100% | **−1.0** |
| `CLN_UAF_DOM_LOW` / `_HOM_LOW` / `_TRANSP_LOW` / `_TRANSLP_LOW` | *(each column)* | <80% / unknown | **0.0** |
| `CLN_UAF_NON` | rec/XL het · no confirmed-trans P/LP (or unknown phase) | *(any)* | **0.0** |
| `CLN_UAF` | roll-up | Σ cells | **≤ 0** |

Thirteen cells. The `DOM`, `HOM` and `TRANSP` columns carry the same points in every row, but they
stay separate cells: the carriers differ in kind, and a specification can weight dominant and
recessive carriers differently. (`CLN_AFF` follows the same rule: `RARE_ATP` and `RARE_CTV` share
`+1.5` but stay separate.)

| Code | `age_matched_penetrance` | signature attributes |
|---|---|---|
| `CLN_UAF_DOM_*`     | `NEAR_100` / `PCT_80_100` / `LT_80` or `None` | dom/SD MOI; `vbc_zygosity` HET |
| `CLN_UAF_HOM_*`     | *(same)* | rec/XL MOI; `vbc_zygosity` HOM/HEMI |
| `CLN_UAF_TRANSP_*`  | *(same)* | rec/XL; HET + `compound_het_variant.classification` `P`, confirmed in trans |
| `CLN_UAF_TRANSLP_*` | *(same)* | rec/XL; HET + `compound_het_variant.classification` `LP`, confirmed in trans |
| `CLN_UAF_NON`       | *(any)*  | rec/XL, HET, no confirmed-trans P/LP (or unknown phase) |

The row suffix follows `age_matched_penetrance`: `NEAR_100` → `_NEAR`, `PCT_80_100` → `_HIGH`,
`LT_80` or `None` → `_LOW`.

## `CLN_CCS` — case-control

**Pathogenic**, `0` or `+4.0` (SM 4). A robust **variant-specific case-control** study — the VBC's
frequency in a cohort of affected cases vs unaffected controls. Operates on a standalone
**case-control study**, not a per-proband case (like `POP_FRQ`, one assessment per study).
`CLN_CCS` is a leaf code: its odds-ratio outcomes are part of its rule, not cells.

**Exclusivity.** When `CLN_CCS` scores positive points, whatever the value, **all other CLN
codes are marked NA except `CLN_DNV`** (SM 4). That override is an aggregation-layer rule, applied
when the CLN category is combined.

The analysis is restricted to **moderate-frequency** variants with a sufficient case cohort, and is
measured by an **odds ratio (OR)** with its **confidence interval**.

**Robustness gate.** The study must have **≥ 5 case-variant observations**, **≥ 100 unrelated
cases**, and **matched controls**. If not, or if no odds ratio is given → `CLN_CCS_ND` (no code).

1. **Outcome** — the odds ratio + confidence interval (past the robustness gate) select one
   outcome.
2. **No aggregation** — a single per-study assessment; no multiplier.
3. **Roll-up** — `CLN_CCS` = the outcome's points; when applied, it silences the other CLN codes
   (except `CLN_DNV`).

| Outcome | condition | points |
|---|---|---|
| significant | robust · **OR > 5.0** · CI **excludes** 1.0 | **+4.0** |
| not significant | robust · OR ≤ 5.0, **or** CI includes 1.0, **or** OR ≤ 1.0 | **0.0** |
| `CLN_CCS` | roll-up | **0 or +4.0**; cap to be set (manuscript Table 3) |
| *(no code → `_ND`)* | not robust, or no odds ratio | — |

`OR > 5.0` is **strict**. A CI that includes 1.0 vetoes the award even when OR > 5 (SM 4's example:
`OR = 5.5, CI = 0.9–7.4` → `0.0`). `OR ≤ 1.0` indicates *benignity*, but **SM 4 assigns no benign
`CLN_CCS` value** — a documented gap, so it scores `0.0` with a provenance flag. Finer
case-control guidance is anticipated in future SVCv4 iterations.

| Attribute (real name) | Feeds | Threshold |
|---|---|---|
| `evidence.odds_ratio`                    | outcome    | `> 5.0` for `+4.0` |
| `evidence.ci_lower`, `evidence.ci_upper` | CI veto    | must **exclude** 1.0 for `+4.0` |
| `evidence.case_variant_count`            | robustness | `≥ 5` |
| `evidence.case_cohort_size`              | robustness | `≥ 100` |
| `evidence.controls_matched`              | robustness | `TRUE` |
| `evidence.ascertainment_bias_considered` | caution    | provenance note if not `TRUE` (not gated) |
