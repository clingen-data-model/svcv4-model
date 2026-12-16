# Rules as documented: POP

!!! warning "Rules as documented"

    SVCv4 rules as documented in the October 2026 drafts and the November 2026 review version;
    the rules are owned by the specification (CSpec), not this model.

The scoring tables for the Population (POP) codes, [`POP_FRQ`](../../explore/codes/POP_FRQ.md)
and [`POP_HMZ`](../../explore/codes/POP_HMZ.md), as written in SVCv4 Supplementary Material 3.
The code pages say what each line records and which data items it holds; this page says how the
drafts score it. When the rules are published in CSpec, this page will link there instead.

In the tables, ✅ marks an SVCv4 code and ⬦ a label proposed by this model. `POP_FRQ` and
`POP_HMZ` are leaf codes: their frequency bands and inheritance weights are part of each code's
rule, not codes of their own.

## `POP` — category roll-up

`POP` is the SVCv4 parent code for population observations (Table 3 cap −10 to 0). It collects
two independent, **benignity-only**, **per-variant** codes: **`POP_FRQ`** (allele frequency vs
DAFT) and **`POP_HMZ`** (homozygous / hemizygous occurrences). The category total is their
**sum**. Table 3 caps POP at −10 to 0, which cannot bind (−6 + −4).

## `POP_FRQ` — population frequency

Evidence Code range **0.0 to –6.0** (SM 3, Figure 1). **Benignity-only** and **per-variant** —
computed once for the VBC from an unselected population database, *not* per proband. There is
**no multiplier and no cross-proband summation**: exactly one band applies to the variant.

**How the band is chosen.** `POP_FRQ` compares the VBC's **FAF** (filtering allele frequency,
gnomAD) to the MDE's **DAFT** (disease allele frequency threshold — computed per gene/MDE by the
calculator / binning / pathogenic-variants methods, SM 3). The **fold** = FAF ÷ DAFT selects the
band.

### The DAFT

The DAFT is an estimated ceiling for how common a truly pathogenic variant for
the specific MDE could plausibly be. A VCEP/community-curated threshold is
preferred when available; otherwise SVCv4
([Supplementary Material 3](https://docs.google.com/document/d/1XON2eq4HSM-guWlqitEnb8PghY0quNbA7_1WmmxvLj8/edit))
defines three derivation methods, recorded in `daft_method`:

| `daft_method` | When |
|---|---|
| `VCEP_CURATED` | An expert-consensus threshold exists (preferred). |
| `CALCULATOR` | Data support prevalence, penetrance, and locus/allelic heterogeneity estimates. |
| `BINNING` | Sparse data or X-linked inheritance — DAFT read from lookup tables by inheritance. |
| `PATHOGENIC_VARIANTS` | ≥ 10 known P/LP variants with frequency data; also a cross-check on the other methods. |

The calculator takes the phenotype prevalence as "1 in X" (use the smallest reasonable X), the
expected penetrance (use the lowest reasonable estimate), the fraction of cases attributable to
this locus, and the fraction of disease alleles this variant could represent. The inheritance
pattern is the fifth input.

The pathogenic-variants method anchors the DAFT on the highest Grpmax FAF among the known P/LP
variants, leaving out outliers more than 5× the others, and adds gnomAD pLoF variants when loss of
function is the mechanism. With fewer than 10 such variants, SM 3 asks the curator to reconsider
the method.

For a semidominant MDE, use the calculator's monoallelic setting. For a gene with both dominant and
recessive disease where the two are not clearly separated, compute both DAFTs and use the higher.
SM 21 also allows dominant and recessive disease to be merged into one semidominant MDE; who
decides that is open with the authors (N4).

### As written in SM 3

`POP_FRQ` awards benignity points by the fold-difference between the variant's FAF and the DAFT:

| FAF vs DAFT | `POP_FRQ` points |
|---|---|
| < 1.5× | 0.0 |
| > 1.5× and < 5× | −1.0 |
| > 5× and < 15× | −3.0 |
| ≥ 15× | −6.0 |

These inequalities are reproduced from the SM 3 prose. Figure 1 and the FBN1 worked example make
every lower edge inclusive; the prose is strict.

### The bands

1. **Band** — the FAF/DAFT fold selects exactly **one** of four bands; the bands are part of the
   `POP_FRQ` rule, not codes of their own.
2. **No aggregation** — a single per-variant assessment: no `n × per-case` multiplier, no summation
   across probands.
3. **Roll-up** — `POP_FRQ` = the selected band (0.0 … –6.0); it feeds the **POP** category subtotal
   alongside `POP_HMZ` (Table 3 caps POP at −10 to 0, which cannot bind).

Only `POP_FRQ` is an official SVCv4 code (the bands are its rule); SVCv4 writes the band as a point value
(`POP_FRQ_-3.0`), which this model avoids (no code ends in a number). The strength labels are
proposed descriptors. Bands are **lower-edge-inclusive**, as in Figure 1 (the SM 3 prose uses
strict `>`/`<` at the exact multiples).

| Band | FAF vs DAFT (fold) | Points | Official? | SM 3 (Figure 1) |
|---|---|---|---|---|
| none           | FAF < 1.5× DAFT       | **0.0**  | ⬦ | below threshold — no benign evidence |
| supporting     | 1.5× ≤ FAF < 5× DAFT  | **–1.0** | ⬦ | supporting benign |
| moderate       | 5× ≤ FAF < 15× DAFT   | **–3.0** | ⬦ | moderate benign |
| strong         | FAF ≥ 15× DAFT        | **–6.0** | ⬦ | strong benign |
| `POP_FRQ`      | the selected band     | **0.0 … –6.0** | ✅ | Figure 1 |

Every variant is assessable — **absent-in-database is `faf = 0.0` → the none band (+0.0)**, not
"no data". gnomAD gives no FAF at an allele count of 1; an allele count of 1 scores 0.0 (SM 3).
`_ND` (no code) is reserved for when FAF or DAFT cannot be computed: a non-robust AF from a low
allele number (for example a site with a gnomAD low-complexity-region flag, as in SM 3's MSH2
example), or `daft ≤ 0`. Whether a FAF set aside for a technical reason is ND, NA or NE is open
with the authors.

| Band | fold = `faf / daft` |
|---|---|
| none       | < 1.5 |
| supporting | 1.5 – < 5 |
| moderate   | 5 – < 15 |
| strong     | ≥ 15 |
| none (allele count 1) | no FAF; scores 0.0 |
| *(no band → `_ND`)* | `faf` or `daft` missing, or `daft ≤ 0` |

## `POP_HMZ` — homozygous / hemizygous occurrences

**Benignity-only (≤ 0)**, capped at −4.0 (Table 3; SM 3 Table 7 gives no cap). **Per-variant**,
like `POP_FRQ` — read from an
unselected population database, not per proband. The presence of **homozygous** (or, for X-linked,
**hemizygous**) individuals in the database is benign evidence *when the MDE's penetrance and
severity would preclude affected individuals from that database*.

**Eligibility gate.** Both must hold: age-matched penetrance is near 100%
(`penetrance_near_complete`), and affected individuals are not expected in population databases
(`hmz_eligible`). If the phenotype is mild enough that carriers
could appear (SM 3's F8 example: 89 hemizygotes but only mild factor-VIII reduction → **not**
eligible), no points are awarded.

**The `n − 1` rule.** Points count **only from the 2nd occurrence** — the first
homozygote/hemizygote is free. `score = weight × max(count − 1, 0)`, where `count` =
`homozygote_count` (+ `hemizygote_count` for X-linked).

`POP_HMZ` awards benignity **per eligible occurrence, counted only from the 2nd** — homozygous
occurrences for AD/AR/semidominant MDEs, homozygous *or* hemizygous for X-linked — and only when
`hmz_eligible` holds. The weight per observation is **−1.0 for Autosomal Dominant** and **−0.5 for
AR / semidominant / X-linked** (SM 3 Table 7). Example: three homozygous occurrences for an **AR**
MDE → `POP_HMZ_-1.0` (1st free; 2nd and 3rd −0.5 each); for an **AD** MDE → `POP_HMZ_-2.0` (−1.0
each). This is distinct from `CLN_UAF`, which requires explicit clinical details.

1. **Weight** — the MDE's inheritance selects one per-occurrence **weight**.
2. **Aggregation** — the **`n − 1` multiplier**: `weight × (count − 1)`; the first occurrence
   scores 0.
3. **Roll-up** — `POP_HMZ` = that result, capped at −4.0; feeds the **POP** category alongside
   `POP_FRQ`.

| Weight | inheritance · genotype | per-occurrence (from the 2nd) |
|---|---|---|
| dominant      | Autosomal Dominant · homozygous          | **−1.0** |
| other         | Semidominant / AR / X-linked · homo/hemi | **−0.5** |
| `POP_HMZ`     | roll-up = `weight × (count − 1)`         | **−4.0 … 0** |

Only one weight applies per MDE (set by its MOI). SD, AR, and X-linked share the `−0.5` weight → one
"other" weight (point-identical); only Autosomal Dominant homozygous is `−1.0`.

| Weight | `moi` | count = |
|---|---|---|
| dominant | AD        | `homozygote_count` |
| other    | SD / AR   | `homozygote_count` |
| other    | XLD / XLR | `homozygote_count + hemizygote_count` |
| *(none → `_ND`)* | any | `hmz_eligible` or `penetrance_near_complete` not TRUE, or no count |
