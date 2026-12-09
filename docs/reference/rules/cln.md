# Rules as documented: CLN

!!! warning "Rules as documented"

    SVCv4 rules as documented in the October 2026 drafts; the rules are owned by the
    specification (CSpec), not this model.

The scoring tables for the Clinical Observations (CLN) codes —
[`CLN_AFF`](../../explore/codes/CLN_AFF.md), [`CLN_DNV`](../../explore/codes/CLN_DNV.md),
[`CLN_ALT`](../../explore/codes/CLN_ALT.md) (same gene / other gene),
[`CLN_UAF`](../../explore/codes/CLN_UAF.md) and [`CLN_CCS`](../../explore/codes/CLN_CCS.md) — as
written in SVCv4 Supplementary Material 4. The code pages say what each line records and which
data items it holds; this page says how the drafts score it. When the rules are published in
CSpec, this page will link there instead.

In the tables, ✅ marks an SVCv4 code and ⬦ a cell id proposed by this model. Each cell is a row
under *Cells* on its code page. Attribute names in the cross-reference tables are the `Case`
fields of the [case applicability matrix](../case-applicability.md).

## `CLN` — category roll-up

`CLN` is a **grouping label** (⬦ not an official SVCv4 code) collecting the codes — pathogenic
**`CLN_AFF`**, **`CLN_DNV`**, **`CLN_CCS`** and benign **`CLN_ALT`** (same gene and other gene),
**`CLN_UAF`**. The category total is the **sum of the sub-codes that survive two cross-code
override rules**.

Both rules are *removals*, applied to the summed CLN sub-codes (order-independent):

**1 — `CLN_CCS` exclusivity** (SM 4). When a `CLN_CCS` code is present — *regardless of its value,
even 0.0* — mark **`CLN_AFF`, `CLN_ALT`, `CLN_UAF` as NA**; keep only **`CLN_CCS` +
`CLN_DNV`**. A robust case-control study supersedes individual proband counting.

**2 — `POP_FRQ` gate** (SM 4 Fig 1 / L27). The pathogenic **counting** codes **`CLN_AFF` +
`CLN_DNV`** are awarded **only when the VBC is rare** — its `POP_FRQ` score is `0.0` or `−1.0`. If
the VBC is common enough to earn `−3.0` or `−6.0` from `POP_FRQ`, **`CLN_AFF` and `CLN_DNV` are NA
(zeroed)**: a common variant's presence in affected probands is not pathogenic evidence. **Benign
codes (`CLN_UAF`, `CLN_ALT`) are *not* POP-gated.**

## `CLN_AFF` — affected observations

Evidence Code Cap **≥ 0** (SM 4 Tables 1 & 2). A `CLN_AFF` score is built **per unrelated
proband**, then **summed** across probands (SM 4 L29/L80).

**Which table(s) apply is set by the MDE's MOI.** `CLN_AFF` = monoallelic subtotal + biallelic
subtotal — the **sum of both table subtotals** — where MOI determines which are populated (SM 4
L28/L77/L80). The subtotals are steps in the sum, not codes: the cells sit directly under
`CLN_AFF`.

| MOI | Monoallelic (Table 1) | Biallelic (Table 2) |
|---|---|---|
| AD, XLD | ✔ | — |
| AR | — | ✔ |
| **XLR** | ✔ affected males | ✔ affected females |
| **Semidominant** | ✔ heterozygotes | ✔ biallelic individuals |

For most MOIs exactly one subtotal contributes; for **XLR** and **semidominant** both can, and
their subtotals are summed. **The per-cell scores are identical either way** — only which subtotals
are non-empty changes.

1. **Combo** — each unique (phenotype × testing × second-variant) **cell** yields a per-case score
   and its own proposed code.
2. **Aggregation** — for each cell, `n × per-case` summed across the probands of that cell type,
   rolling into the table **subtotal** (monoallelic / biallelic).
3. **Roll-up** — `CLN_AFF` = monoallelic subtotal + biallelic subtotal (MOI sets which are
   populated; XLR/SD sum both), range **≥ 0**.

**Cell ids.** `CLN_AFF_<TABLE>_<ROW>_<COL>` — **only `CLN_AFF` is an official SVCv4 code**; the
suffix is a proposed identifier so every cell/aggregation line has a stable name.
`TABLE` = `MONO`/`BIAL`; biallelic `ROW` = `RARE` (co-occ < 0.0001) / `UNCM` (0.0001–0.01) /
`INCP` (incomplete); `COL` = `CTP` confirmed-trans P/LP · `ATP` assumed-trans P/LP · `CTV`
confirmed-trans VUS · `HOM` homozygous · `NON` none.

### Monoallelic — Table 1 *(when the MDE is monoallelic-inherited)*

| Proposed code | Cell | Per-case | Aggregation | Official? | SM 4 (Table 1) |
|---|---|---|---|---|---|
| `CLN_AFF_MONO_SPEC_THOR` | Specific · thorough | **+1.0** | `n × +1.0` | ⬦ | specific; non-genetic unlikely **and** all relevant genes tested **and** no add'l variant |
| `CLN_AFF_MONO_SPEC_LIM` | Specific · limited | **+0.5** | `n × +0.5` | ⬦ | specific; non-genetic not excluded **or** limited testing **or** add'l VUS |
| `CLN_AFF_MONO_CONS_THOR` | Consistent · thorough | **+0.5** | `n × +0.5` | ⬦ | consistent; thorough |
| `CLN_AFF_MONO_CONS_LIM` | Consistent · limited | **+0.25** | `n × +0.25` | ⬦ | consistent; limited |
| `CLN_AFF_MONO_ALT` | P/LP alt explains phenotype → `CLN_ALT` | **+0.0** | `n × +0.0` | ⬦ | L29: add'l P/LP fully accounts for phenotype |
| `CLN_AFF_MONO_UAF` | Not consistent / unaffected → `CLN_UAF` | **+0.0** | `n × +0.0` | ⬦ | phenotype not consistent |
| *Monoallelic* (no code) | **Monoallelic subtotal** | — | `Σ (n × per-case)` | — | L29/L80 |

### Biallelic — Table 2 *(when the MDE is biallelic-inherited)*

| Proposed code | Cell | Per-case | Aggregation | Official? | SM 4 (Table 2) |
|---|---|---|---|---|---|
| `CLN_AFF_BIAL_RARE_CTP` | Rare co-occ · confirmed-trans P/LP | **+3.0** | `n × +3.0` | ⬦ | co-occ < 0.0001 |
| `CLN_AFF_BIAL_RARE_ATP` | Rare co-occ · assumed-trans P/LP | **+1.5** | `n × +1.5` | ⬦ | co-occ < 0.0001 |
| `CLN_AFF_BIAL_RARE_CTV` | Rare co-occ · confirmed-trans VUS | **+1.5** | `n × +1.5` | ⬦ | co-occ < 0.0001 |
| `CLN_AFF_BIAL_UNCM_CTP` | Uncommon co-occ · confirmed-trans P/LP | **+2.0** | `n × +2.0` | ⬦ | co-occ 0.0001–0.01 |
| `CLN_AFF_BIAL_UNCM_ATP` | Uncommon co-occ · assumed-trans P/LP | **+1.0** | `n × +1.0` | ⬦ | co-occ 0.0001–0.01 |
| `CLN_AFF_BIAL_UNCM_CTV` | Uncommon co-occ · confirmed-trans VUS | **+1.0** | `n × +1.0` | ⬦ | co-occ 0.0001–0.01 |
| `CLN_AFF_BIAL_INCP_CTP` | Incomplete‡ · confirmed-trans P/LP | **+1.0** | `n × +1.0` | ⬦ | incomplete row |
| `CLN_AFF_BIAL_INCP_ATP` | Incomplete‡ · assumed-trans P/LP | **+0.75** | `n × +0.75` | ⬦ | incomplete row |
| `CLN_AFF_BIAL_INCP_CTV` | Incomplete‡ · confirmed-trans VUS | **+0.5** | `n × +0.5` | ⬦ | incomplete row |
| `CLN_AFF_BIAL_THOR_HOM` | Homozygous VBC · thorough | **+1.0** | `n × +1.0` | ⬦ | homozygous; thorough (co-occ N/A) |
| `CLN_AFF_BIAL_INCP_HOM` | Homozygous VBC · incomplete‡ | **+0.5** | `n × +0.5` | ⬦ | homozygous; incomplete (co-occ N/A) |
| `CLN_AFF_BIAL_NON` | Any row · none† (het, no valid in-trans 2nd variant) | **+0.0** | `n × +0.0` | ⬦ | col 5 |
| `CLN_AFF_BIAL_ALT` | P/LP alt (different gene) → `CLN_ALT` | **+0.0** | `n × +0.0` | ⬦ | row C |
| `CLN_AFF_BIAL_UAF` | Not consistent / unaffected → `CLN_UAF` | **+0.0** | `n × +0.0` | ⬦ | last row |
| *Biallelic* (no code) | **Biallelic subtotal** | — | `Σ (n × per-case)` | — | L80 |

### Roll-up

| Proposed code | Node | Value | Official? | SM 4 |
|---|---|---|---|---|
| `CLN_AFF` | **Roll-up** = monoallelic subtotal + biallelic subtotal (MOI sets which contribute; XLR/SD can sum both) | **≥ 0** | ✅ | L28/L77/L80 |

† **none** = heterozygous VBC with no 2nd variant, or 2nd variant in *cis*, or unknown phase.
‡ **incomplete (`INCP`)** = not all relevant genes tested **or** high number of unexplained cases
**or** non-genetic etiology cannot be excluded **or** an additional plausible VUS is present.

Per-case scores: `+3.0, +2.0, +1.5, +1.0, +0.75, +0.5, +0.25, +0.0`. The rolled-up `CLN_AFF` is
the sum over probands (≥ 0, no cap at this layer — the Summary Table shows `≥ 0`).

### Thoroughness — `THOR`, and its counterparts `LIM` / `INCP`

**`THOR` (thorough) is the same composite condition wherever it appears in `CLN_AFF`:**

> `covers_all_genes_relevant_to_mde` = TRUE **and** `non_genetic_etiology_excluded` = TRUE
> **and** no VUS in `additional_variants[].classification`.

(A P/LP additional variant is *not* part of THOR — it routes to the `_ALT` exit. So THOR means
"all relevant genes tested **and** non-genetic cause excluded **and** no competing VUS.")

| | Positive (top tier) | Counterpart | Counterpart condition |
|---|---|---|---|
| **Monoallelic** | `THOR` (best tier) | **`LIM`** (limited) | the **plain negation** of THOR: `covers_all`≠TRUE **or** `non_genetic`≠TRUE **or** a VUS additional variant |
| **Biallelic** | `THOR` → `RARE`/`UNCM`/`THOR_HOM` | **`INCP`** (incomplete) | the **same** negation of THOR, **plus** one biallelic-only trigger: THOR holds but `compound_het_variant.co_occurrence_likelihood` is unestablished (neither `LT_0_0001` nor `BETWEEN_0_0001_0_01`) |

So on the THOR *attributes*, **`LIM` = `INCP`** (both are "not THOR"). They differ only because
biallelic has a **co-occurrence** dimension monoallelic lacks: `INCP` ⊋ `LIM`, additionally
catching "thorough testing but co-occurrence likelihood not established." Hence the different names
— mono's counterpart is about *limited testing*; biallelic's is about *incomplete evidence*
(testing **or** co-occurrence).

### Which attributes reach each monoallelic cell

| Code | Required attributes → values |
|---|---|
| `CLN_AFF_MONO_SPEC_THOR` | `pheno_specificity_for_mde`=SPECIFIC · `covers_all_genes_relevant_to_mde`=TRUE · `non_genetic_etiology_excluded`=TRUE · no P/LP or VUS in `additional_variants[].classification` |
| `CLN_AFF_MONO_SPEC_LIM` | `pheno_specificity_for_mde`=SPECIFIC · *limited*‖ |
| `CLN_AFF_MONO_CONS_THOR` | `pheno_specificity_for_mde`=CONSISTENT · `covers_all_genes_relevant_to_mde`=TRUE · `non_genetic_etiology_excluded`=TRUE · no P/LP or VUS add'l |
| `CLN_AFF_MONO_CONS_LIM` | `pheno_specificity_for_mde`=CONSISTENT · *limited*‖ |
| `CLN_AFF_MONO_ALT` | ≥1 `additional_variants[].classification` ∈ {P, LP} *(pheno irrelevant)* |
| `CLN_AFF_MONO_UAF` | `pheno_specificity_for_mde`=INCONSISTENT |

‖ *limited* = `covers_all_genes_relevant_to_mde`≠TRUE **or** `non_genetic_etiology_excluded`≠TRUE
**or** a VUS in `additional_variants[].classification`.

### Every cell of Table 2

SM 4 Table 2 is a **5 × 5 grid (25 positions)**, but only the positions with a *distinct case
signature* are separately reachable — several grid positions collapse because the case attributes
that would reach them are identical. The grid shows the cell id (abbreviated `…` =
`CLN_AFF_BIAL_`) and score for every position:

| Row ＼ Col | `CTP` | `ATP` | `CTV` | `HOM` | `NON` |
|---|---|---|---|---|---|
| **RARE** (co-occ <0.0001, thorough) | `…RARE_CTP` +3.0 | `…RARE_ATP` +1.5 | `…RARE_CTV` +1.5 | `…THOR_HOM` +1.0 ¹ | `…NON` 0 ² |
| **UNCM** (co-occ 0.0001–0.01, thorough) | `…UNCM_CTP` +2.0 | `…UNCM_ATP` +1.0 | `…UNCM_CTV` +1.0 | `…THOR_HOM` +1.0 ¹ | `…NON` 0 ² |
| **INCP** (incomplete) | `…INCP_CTP` +1.0 | `…INCP_ATP` +0.75 | `…INCP_CTV` +0.5 | `…INCP_HOM` +0.5 | `…NON` 0 ² |
| **ALT-CAUSE** (P/LP alt, diff gene) | `…ALT` 0 ³ | `…ALT` 0 ³ | `…ALT` 0 ³ | `…ALT` 0 ³ | `…ALT` 0 ³ |
| **NOT-CONSISTENT** (INCONSISTENT) | `…UAF` 0 ⁴ | `…UAF` 0 ⁴ | `…UAF` 0 ⁴ | `…UAF` 0 ⁴ | `…UAF` 0 ⁴ |

Where positions share a code (the collapses):

- ¹ **`HOM` · RARE = UNCM.** Co-occurrence is the likelihood of *two heterozygous* variants — it is
  undefined for a homozygote, so `RARE×HOM` and `UNCM×HOM` have the *same* signature (homozygous ·
  thorough) → one reachable code `…THOR_HOM`. Only thoroughness distinguishes HOM (`THOR_HOM` +1.0
  vs `INCP_HOM` +0.5). A curator can never assign a homozygote to a co-occurrence row.
- ² **`NON` · row-invariant.** A het with no valid in-trans 2nd variant earns 0 biallelic points
  regardless of the co-occurrence row → one code.
- ³ **ALT-CAUSE · column-invariant.** A P/LP alternate cause (different gene) overrides every column
  to 0 → one code (redirect `CLN_ALT`).
- ⁴ **NOT-CONSISTENT · column-invariant.** An inconsistent phenotype overrides every column to 0 →
  one code (redirect `CLN_UAF`).

**⇒ 14 uniquely-reachable codes:** `RARE_{CTP,ATP,CTV}`, `UNCM_{CTP,ATP,CTV}`,
`INCP_{CTP,ATP,CTV}`, `THOR_HOM`, `INCP_HOM`, `NON`, `ALT`, `UAF` (each prefixed `CLN_AFF_BIAL_`).
Distinct cells keep distinct codes even when their point values coincide — e.g. `…RARE_ATP` and
`…RARE_CTV` are both `+1.5` but are different cells (different second-variant status).

**Co-occurrence likelihood.** For a biallelic evaluation where the VBC is heterozygous, the
compound-het variant carries `co_occurrence_likelihood` — the gnomAD co-occurrence bucket
(`<0.0001` / `>0.0001–0.01`, or `NOT_ASSESSED`) that SM 4's Table 2 uses to select a row, computed
as (in-trans + unphased counts) / gnomAD v2 exome total.

### Which attributes reach each biallelic cell

`thorough♦` = `covers_all_genes_relevant_to_mde`=TRUE **and** `non_genetic_etiology_excluded`=TRUE
**and** no VUS additional variant. All rows require `pheno_specificity_for_mde`≠INCONSISTENT unless
noted.

| Code | `vbc_zygosity` | `compound_het_variant.classification` | `.phase_confidence` | `.co_occurrence_likelihood` | thorough♦ | per-case |
|---|---|---|---|---|---|---|
| `CLN_AFF_BIAL_RARE_CTP` | HET | P/LP | HIGH | `LT_0_0001` | ✓ | +3.0 |
| `CLN_AFF_BIAL_RARE_ATP` | HET | P/LP | ≠HIGH | `LT_0_0001` | ✓ | +1.5 |
| `CLN_AFF_BIAL_RARE_CTV` | HET | VUS | HIGH | `LT_0_0001` | ✓ | +1.5 |
| `CLN_AFF_BIAL_UNCM_CTP` | HET | P/LP | HIGH | `BETWEEN_0_0001_0_01` | ✓ | +2.0 |
| `CLN_AFF_BIAL_UNCM_ATP` | HET | P/LP | ≠HIGH | `BETWEEN_0_0001_0_01` | ✓ | +1.0 |
| `CLN_AFF_BIAL_UNCM_CTV` | HET | VUS | HIGH | `BETWEEN_0_0001_0_01` | ✓ | +1.0 |
| `CLN_AFF_BIAL_INCP_CTP` | HET | P/LP | HIGH | `NOT_ASSESSED` *(or not thorough)* | ✗ | +1.0 |
| `CLN_AFF_BIAL_INCP_ATP` | HET | P/LP | ≠HIGH | `NOT_ASSESSED` *(or not thorough)* | ✗ | +0.75 |
| `CLN_AFF_BIAL_INCP_CTV` | HET | VUS | HIGH | `NOT_ASSESSED` *(or not thorough)* | ✗ | +0.5 |
| `CLN_AFF_BIAL_THOR_HOM` | HOM | — | — | N/A | ✓ | +1.0 |
| `CLN_AFF_BIAL_INCP_HOM` | HOM | — | — | N/A | ✗ | +0.5 |
| `CLN_AFF_BIAL_NON` | HET | none / *cis* / absent / (VUS·≠HIGH) / B / LB | — | — | — | +0.0 |
| `CLN_AFF_BIAL_ALT` | — | — | — | — | — | +0.0 → `CLN_ALT` *(≥1 P/LP additional variant, different gene)* |
| `CLN_AFF_BIAL_UAF` | — | — | — | — | — | +0.0 → `CLN_UAF` *(`pheno_specificity_for_mde`=INCONSISTENT)* |

The **homozygous** cells never read `compound_het_variant.co_occurrence_likelihood`
(co-occurrence of two heterozygous variants is meaningless for a homozygote), so the table carries
a single **`CLN_AFF_BIAL_THOR_HOM`** (homozygous · thorough → `+1.0`) plus
**`CLN_AFF_BIAL_INCP_HOM`** (homozygous · incomplete → `+0.5`).

## `CLN_DNV` — de novo observations

Evidence Code Cap **0 to +12** (SM 4 Table 3). Scored **per de-novo proband** and **additive on
`CLN_AFF`** — a de-novo affected proband is counted under *both* codes (SM 4: a PTPN11 de-novo
Noonan proband earns `CLN_AFF (+1.0)` **and** `CLN_DNV (+7.0)`). The same proband appears as a case
under a `CLN_AFF` cell and under a `CLN_DNV` cell. Cross-proband sum, floored at 0 and capped at
+12.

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
   its own proposed code (the `SPECIFIC` row is monoallelic-only).
2. **Aggregation** — for each cell, `n × per-case` summed across that cell's eligible de-novo
   probands.
3. **Roll-up** — `CLN_DNV` = Σ of the cells across probands, floored at 0 and **capped at +12**
   (Evidence Code Cap); the raw sum is retained alongside the capped score.

Table 3 is a single grid: rows = phenotype consistency, columns = parentage confirmation. The
**SPECIFIC row is mono-allelic only** — biallelic disorders fold `SPECIFIC → CONSISTENT` (Table 2
has no SPECIFIC tier), so the `SPEC_*` cells are reachable only for monoallelic MOIs.

| Proposed code | phenotype | parentage | per-case | note |
|---|---|---|---|---|
| `CLN_DNV_SPEC_CONF`   | SPECIFIC *(mono only)*   | confirmed   | **+7.0** ** | ** reduce if the VBC is outside coding / adjacent-intronic regions (no VBC-region annotation → awarded in full + flagged) |
| `CLN_DNV_SPEC_UNCONF` | SPECIFIC *(mono only)*   | unconfirmed | **+2.0** | |
| `CLN_DNV_CONS_CONF`   | CONSISTENT               | confirmed   | **+4.0** | biallelic-SPECIFIC probands land here |
| `CLN_DNV_CONS_UNCONF` | CONSISTENT               | unconfirmed | **+1.0** | |
| `CLN_DNV_INCON`       | not consistent           | *(either)*  | **+0.0** | column-invariant → route to `CLN_UAF` |

Five cells — 6 grid positions (3 rows × 2 columns) collapse to 5 because the **not-consistent row
is column-invariant** (+0 whether or not parentage is confirmed), so it is one merged code (same
rule as `CLN_AFF`'s `NON`/`ALT`/`UAF`). Post-zygotic mosaic events use the **same weights** (SM 4
caveats: exclude CHIP variants, monogenic mosaic entities only, watch revertants) — a mosaic proband
resolves to the same cells, not new codes.

| Code | pheno row | `confirmed_parental_relationship` | `relatives[]` (both parents) | MOI |
|---|---|---|---|---|
| `CLN_DNV_SPEC_CONF`   | `SPECIFIC`     | `TRUE`   | genotyped, VBC-absent, unaffected | mono |
| `CLN_DNV_SPEC_UNCONF` | `SPECIFIC`     | ≠ `TRUE` | genotyped, VBC-absent, unaffected | mono |
| `CLN_DNV_CONS_CONF`   | `CONSISTENT` † | `TRUE`   | genotyped, VBC-absent, unaffected | any |
| `CLN_DNV_CONS_UNCONF` | `CONSISTENT` † | ≠ `TRUE` | genotyped, VBC-absent, unaffected | any |
| `CLN_DNV_INCON`       | `INCONSISTENT` | *(n/a)*  | genotyped, VBC-absent, unaffected | any |

† includes biallelic probands whose `pheno_specificity_for_mde` is `SPECIFIC` (folded).

## `CLN_ALT` — alternative cause

**Benignity-only (≤ 0)** (SM 4 Table 4). The VBC is seen in an **affected** individual whose
phenotype is already explained by a **P/LP alternate cause**. Scored **per individual**, summed.
The cells split by *where* the alternate variant sits; the split is part of the rule, not a code:

- ***Same gene*** (`CLN_ALTV_*` cells) — the alternate P/LP is in the **same gene** as the VBC.
- ***Other gene*** (`CLN_ALTG_*` cells) — the alternate P/LP is in a **different gene** associated
  with the phenotype.

Not applicable to AR MDEs or MDEs with multiple genetic contributions — except the semidominant
`_REC` case below (SM 4's BRCA2 / Fanconi example: a P variant confirmed in trans that would give a
severe biallelic phenotype, which is *not* observed).

1. **Cell** — the phenotype-severity row selects a per-individual score.
2. **Aggregation** — `n × per-case` summed across the individuals of that cell.
3. **Roll-up** — `CLN_ALT` = Σ its same-gene and other-gene cells, **benignity-only (≤ 0)**.

| Proposed code | phenotype severity vs expectation | per-case |
|---|---|---|
| `CLN_ALTV_BOTH` / `CLN_ALTG_BOTH` | more severe than expected, **or** ≥ expected for >1 allele (both alleles contribute) | **0.0** |
| `CLN_ALTV_ONE` / `CLN_ALTG_ONE`   | **not** more severe (only the alternate allele contributes) | **−0.5** |
| `CLN_ALTV_REC`                    | recessive/biallelic phenotype **not** observed despite VBC + alt in trans, penetrance >80% (**same gene only**) | **−1.0** |

The other-gene cells have **no `_REC` cell** — the `−1.0` row is same-gene only (Table 4).

| Code | alt-variant location | `pheno_severity` | penetrance |
|---|---|---|---|
| `CLN_ALTV_BOTH` / `CLN_ALTG_BOTH` | same / different gene | `MONO_GT_OR_BIALLELIC_EQ_EXPECTED` | — |
| `CLN_ALTV_ONE` / `CLN_ALTG_ONE`   | same / different gene | `MONO_EQ_EXPECTED`                  | — |
| `CLN_ALTV_REC`                    | same gene             | `BIALLELIC_LT_EXPECTED`             | >80% |

## `CLN_UAF` — unaffected observations

**Benignity-only (≤ 0)** (SM 4 Table 5). Scored **per well-phenotyped unaffected individual**, then
**summed** across individuals. An unaffected individual only counts if they are **within the age
range of the penetrance estimate** (age-matched); if penetrance is unknown, or the individual is
younger than the penetrance window, no points are awarded.

**Age-matched penetrance gate.** SM 4: *"the unaffected individual needs to be in the age range of
the penetrance estimate to be considered … If the penetrance estimates are unknown for the MDE, then
no points should be applied."* So an unaffected carrier who is too young (or an MDE with unknown
penetrance) lands in the zero cell, not a negative one.

1. **Cell** — each (penetrance-band × signature-strength) is a distinct scoring opportunity → its
   own proposed code.
2. **Aggregation** — for each cell, `n × per-case` summed across that cell's well-phenotyped
   unaffected individuals.
3. **Roll-up** — `CLN_UAF` = Σ of the cells, **benignity-only (≤ 0)**; feeds the **CLN** category
   (cross-proband sum; `CLN_CCS` exclusivity is handled at aggregation).

Table 5 lists **four columns** — *dominant/SD*, *rec/XL homozygous-or-hemizygous*, *rec/XL
confirmed-trans P*, *rec/XL confirmed-trans LP* — but the **first three are point-identical across
every penetrance row** (`−4 / −2 / 0`), so they collapse to one **`FULL`** signature; only
**confirmed-trans LP** is reduced (`−2 / −1 / 0`) → **`RED`**. Penetrance `<80%` (or unknown) is
`0` for every column → one `LOW` cell; a rec/XL het with **no** confirmed-trans P/LP (or unknown
phase) is `0` → `NON`.

| Proposed code | penetrance (age-matched) | signature | per-case |
|---|---|---|---|
| `CLN_UAF_FULL_NEAR` | near 100%      | dom/SD · **or** rec/XL homo/hemi · **or** rec/XL confirmed-trans P | **−4.0** |
| `CLN_UAF_FULL_HIGH` | 80–100%        | *(same as above)*                                                 | **−2.0** |
| `CLN_UAF_RED_NEAR`  | near 100%      | rec/XL confirmed-trans **LP**                                     | **−2.0** |
| `CLN_UAF_RED_HIGH`  | 80–100%        | rec/XL confirmed-trans **LP**                                     | **−1.0** |
| `CLN_UAF_LOW`       | <80% / unknown | *(any signature)* — column-invariant                             | **0.0** |
| `CLN_UAF_NON`       | *(any)*        | rec/XL het · no confirmed-trans P/LP (or unknown phase)           | **0.0** |
| `CLN_UAF`           | roll-up        | Σ cells                                                           | **≤ 0** |

The `FULL` collapse follows the code-minting rule: dominant carrier, recessive homozygote, and
recessive confirmed-trans-P **never diverge** in score across the penetrance rows, so they are the
*same* scoring opportunity → one code. `RED` (trans-LP) diverges → its own code. (Contrast
`CLN_AFF`, where `RARE_ATP` and `RARE_CTV` share `+1.5` at one row but diverge at another, so they
stay separate.)

| Code | `age_matched_penetrance` | signature attributes |
|---|---|---|
| `CLN_UAF_FULL_NEAR` | `NEAR_100`    | dom/SD; **or** `vbc_zygosity` HOM/HEMI; **or** HET + trans `P` |
| `CLN_UAF_FULL_HIGH` | `PCT_80_100`  | *(same as above)* |
| `CLN_UAF_RED_NEAR`  | `NEAR_100`    | `vbc_zygosity` HET + `compound_het_variant.classification` `LP` |
| `CLN_UAF_RED_HIGH`  | `PCT_80_100`  | HET + trans `LP` |
| `CLN_UAF_LOW`       | `LT_80` / `None` | *(any)* |
| `CLN_UAF_NON`       | *(any)*       | rec/XL, HET, no confirmed-trans P/LP (or unknown phase) |

## `CLN_CCS` — case-control

**Pathogenic**, `0` or `+4.0` (SM 4). A robust **variant-specific case-control** study — the VBC's
frequency in a cohort of affected cases vs unaffected controls. Operates on a standalone
**case-control study**, not a per-proband case (like `POP_FRQ`, one assessment per study).

**Exclusivity.** When `CLN_CCS` is applied — *regardless of the point value* — **all other CLN
codes are marked NA except `CLN_DNV`** (SM 4). That override is an aggregation-layer rule, applied
when the CLN category is combined.

The analysis is restricted to **moderate-frequency** variants with a sufficient case cohort, and is
measured by an **odds ratio (OR)** with its **confidence interval**.

**Robustness gate.** The study must have **≥ 5 case-variant observations**, **≥ 100 unrelated
cases**, and **matched controls**. If not, or if no odds ratio is given → `CLN_CCS_ND` (no code).

1. **Outcome** — the odds ratio + confidence interval (past the robustness gate) select one cell.
2. **No aggregation** — a single per-study assessment; no multiplier.
3. **Roll-up** — `CLN_CCS` = the cell; when applied, it silences the other CLN codes (except
   `CLN_DNV`).

| Proposed code | condition | points |
|---|---|---|
| `CLN_CCS_SIG` | robust · **OR > 5.0** · CI **excludes** 1.0 | **+4.0** |
| `CLN_CCS_NS`  | robust · OR ≤ 5.0, **or** CI includes 1.0, **or** OR ≤ 1.0 | **0.0** |
| `CLN_CCS`     | roll-up | **0 or +4.0** |
| *(no code → `_ND`)* | not robust, or no odds ratio | — |

`OR > 5.0` is **strict**. A CI that includes 1.0 vetoes the award even when OR > 5 (SM 4's example:
`OR = 5.5, CI = 0.9–7.4` → `0.0`). `OR ≤ 1.0` indicates *benignity*, but **SM 4 assigns no benign
`CLN_CCS` value** — a documented gap, so it lands in `NS` (`0.0`) with a provenance flag. Finer
case-control guidance is anticipated in future SVCv4 iterations.

| Attribute (real name) | Feeds | Threshold |
|---|---|---|
| `evidence.odds_ratio`                    | outcome    | `> 5.0` for `SIG` |
| `evidence.ci_lower`, `evidence.ci_upper` | CI veto    | must **exclude** 1.0 for `SIG` |
| `evidence.case_variant_count`            | robustness | `≥ 5` |
| `evidence.case_cohort_size`              | robustness | `≥ 100` |
| `evidence.controls_matched`              | robustness | `TRUE` |
| `evidence.ascertainment_bias_considered` | caution    | provenance note if not `TRUE` (not gated) |
