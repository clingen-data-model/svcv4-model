# Rules as documented: LOC

!!! warning "Rules as documented"

    SVCv4 rules as documented in the October 2026 drafts and the November 2026 review version;
    the rules are owned by the specification (CSpec), not this model.

The scoring tables for the Locus Specificity (LOC) codes, [`LOC_PHE`](../../explore/codes/LOC_PHE.md)
and [`LOC_SEG`](../../explore/codes/LOC_SEG.md), as written in SVCv4 Supplementary Material 5.
The code pages say what each line records and which data items it holds; this page says how the
drafts score it. When the rules are published in CSpec, this page will link there instead.

In the tables, ✅ marks an SVCv4 code and ⬦ a case-type code (a cell) in this model's registry;
the SM figures give the rows and points, not these names. Each cell is a row under *Cells* on its
code page. `LOC_PHE` is a leaf code: its diagnostic-yield bands are part of
its rule, not cells.

## `LOC` — category roll-up

`LOC` is the SVCv4 parent code for locus specificity (Table 3: 0 to +4). It collects two
**pathogenic** codes: **`LOC_PHE`** (phenotype specificity / diagnostic yield) and **`LOC_SEG`**
(co-segregation / linkage). `LOC = LOC_PHE + LOC_SEG`, **capped at +4.0** (SM 5). The code list
gives `LOC` a floor of −4.0, since a non-segregation scores `LOC_SEG` −4.0 by Figure 2 (open,
Q173).

**Why the +4.0 cap matters.** `LOC` evidence implicates the **gene / locus**, not the specific
variant — it applies to *every* variant in the gene. The cap keeps locus evidence **below the LP
threshold (+6.0)** on its own, so some variant-specific evidence is always needed to move a variant
past VUS-high (SM 5 L5).

**Non-segregation zeroes both children.** A single observed **non-segregation** (an affected
relative *without* the VBC, or — at near-100% penetrance — an unaffected relative *carrying* it)
zeroes `LOC_PHE` and `LOC_SEG`, and for AD / AR-homozygous / X-linked flips `LOC_SEG` to **−4.0**.
So editing a relative's phenotype/genotype can collapse the whole `LOC` subtotal — the dependency
runs from the case's relatives into both codes.

## `LOC_PHE` — phenotype specificity

**Pathogenic**, **0.0 to +4.0** (SM 5 Figure 1). **Per-VBC / locus**, a **single** assessment —
based on the **most-specific proband** (not a per-proband multiplier). The score reflects the
**diagnostic yield**: the % of individuals with a precisely defined phenotype who are found to have
a causative genotype.

1. **Band** — the diagnostic yield selects one of five bands (part of the rule, not codes). Every
   scored `LOC_PHE` line records its band as `diagnosticYieldBand`; the figure itself stays on the yield record.
2. **No aggregation** — one assessment per locus (the single most-specific proband).
3. **Roll-up** — `LOC_PHE` = the band, unless a **non-segregation** zeroes it; feeds `LOC`.

| Band | diagnostic yield | Points |
|---|---|---|
| none           | < 33% or unknown | **0.0** |
| low            | 33–50%  | **+1.0** |
| moderate       | 51–67%  | **+2.0** ‡ |
| high           | 68–81%  | **+3.0** |
| highest        | ≥ 82%   | **+4.0** |
| `LOC_PHE`      | roll-up | **0.0 … +4.0** |

‡ Figure 1 gives every band; only the prose's ">83%" example disagrees (Q29). Figure 1 scores an
unknown yield 0.0; the prose allows ND instead (Q28). For ultra-rare disorders with no yield data,
up to **+2.0** may instead come from phenotype **semantic-similarity** scores (an alternate path to
the same cap).

**Patient-sample data.** Data from the patient's own samples, such as RNA-seq or proteomic
outliers or a validated episignature, count as phenotype specificity and are scored with Figure 1
(SM 5).

**Non-segregation zeroing.** If a band of `+1.0…+4.0` is awarded, an observed non-segregation
**zeroes it to 0.0** — a non-segregation excludes the locus (log-odds −∞ at Θ=0), far stronger than
any yield. Triggers: a relative **affected but VBC-absent** (MOI-independent), or an **unaffected
VBC-carrier at near-100% penetrance** (not for AR).

## `LOC_SEG` — co-segregation

**−4.0 to +4.0** by Figure 2 (Table 3 says 0 to +4; open, Q173). Points from **informative
meiotic segregations** of the VBC through a family, **summed** across observations and capped at
+4.0.

Figure 2 starts by asking for more than one locus; a single-locus trait is `LOC_SEG` NA (the prose
adds a high diagnostic yield, Q34).

The per-co-segregation tiers are read from the SM 5 **Figure 2 image** (resolved 2026-09-18):
**AD** affected-het / unaffected-WT `+1.0`; **AR** affected hom-or-comp-het `+2.0`, unaffected
`+0.4`; **semidominant** severe `+2.0` / affected `+1.0` / unaffected `+1.0`; **X-linked** `+1.0`.
Each tier is a case type, named `LOC_SEG_<MOI>_<relative>_<genotype>`, scored **per relative**.
Every affected row needs a zero or very low phenocopy rate, and every unaffected row an
age-matched penetrance near 100%.

| Case-type code | MOI | relative | genotype | Points |
|---|---|---|---|---|
| `LOC_SEG_AD_AFF_HET`            | AD           | affected                 | heterozygous | **+1.0** |
| `LOC_SEG_AD_UNAFF_WT`           | AD           | unaffected               | wild type | **+1.0** |
| `LOC_SEG_AR_AFF_BIAL`           | AR           | affected                 | homozygous or compound het | **+2.0** |
| `LOC_SEG_AR_UNAFF_NONBIAL`      | AR           | unaffected               | heterozygous or wild type | **+0.4** |
| `LOC_SEG_SD_SEVERE_BIAL`        | semidominant | severely affected        | homozygous or compound het | **+2.0** |
| `LOC_SEG_SD_AFF_HET`            | semidominant | affected                 | heterozygous | **+1.0** |
| `LOC_SEG_SD_UNAFF_WT`           | semidominant | unaffected               | wild type | **+1.0** |
| `LOC_SEG_XL_SEVERE_MALE_HEMI`   | X-linked     | severely affected male   | hemizygous | **+1.0** |
| `LOC_SEG_XL_SEVERE_FEMALE_BIAL` | X-linked     | severely affected female | homozygous or compound het | **+1.0** |
| `LOC_SEG_XL_AFF_FEMALE_HET`     | X-linked     | affected female          | heterozygous | **+1.0** |
| `LOC_SEG_XL_UNAFF_MALE_WT`      | X-linked     | unaffected male          | wild type | **+1.0** |
| `LOC_SEG_NONSEG_AFF`            | any          | affected, VBC absent     | — | **0.0 + flip −4.0** ‡ |
| `LOC_SEG_NONSEG_UNAFF`          | any          | unaffected, VBC present, penetrance near 100% | — | **0.0 + flip −4.0** ‡ |
| `LOC_SEG`                       | roll-up      | Σ relatives × points     | | **−4.0 … +4.0** |

Summed across relatives (count × points per case type), then capped at +4.0. X-linked disease has
no row for unaffected females, so they are not counted. The two non-segregation rows are not
counted: a single non-segregation ends the counting (Figure 2).

‡ a non-segregation **zeroes** any co-segregation points **and** assigns **−4.0** for
**AD / AR-homozygous / X-linked** — but **not plain AR** (an AR non-segregation may just mean
another locus explains that family, not benignity of the VBC).
