# Rules as documented: PFD

!!! warning "Rules as documented"

    SVCv4 rules as documented in the November 2026 review version; the rules are owned by the
    specification (CSpec), not this model.

The scoring rules shared by the Predictive & Functional Data (PFD) codes —
[`NUL`](../../explore/codes/NUL.md), [`CDS`](../../explore/codes/CDS.md),
[`SPL`](../../explore/codes/SPL.md), [`MIS`](../../explore/codes/MIS.md),
[`REG`](../../explore/codes/REG.md) and [`NCG`](../../explore/codes/NCG.md) and their sub-codes —
as written in the SVCv4 Supplementary Materials: the pipeline and its caps, and the four shared
submodules (SM 7, 18, 19, 20). The per-branch initial points of each variant type are on its
[variant-type pathway](../../explore/pathways/index.md) page. The code pages say what each line
records and which data items it holds; this page says how the drafts score it. When the rules are
published in CSpec, this page will link there instead.

![Predictive & Functional Data with workflows](../../assets/images/variant-impact-workflows.png){ loading=lazy }

*The Variant Impact (Predictive & Functional Data) section of the SVCv4 Summary Table, with its
code workflows. (Figure provided by the SVCv4 Standards group.)*

## The pipeline

**Parent codes** (SM 1). A variant-type workflow resolves to exactly one:

| Parent | Meaning | Parent total range |
|---|---|---|
| **`NUL`** | Null effect: no protein from the allele (NMD, non-stop decay, whole-gene deletion, start loss with no usable alternative start) | −8.0 … +10.0 |
| **`CDS`** | Coding-sequence alteration: the protein altered, shortened or extended without losing the transcript (alternative-start rescue, no NMD, in-frame indels, extensions, in-CDS duplications) | −8.0 … +10.0 |
| **`SPL`** | Splice effect | −8.0 … +10.0 |
| **`MIS`** | Missense (amino-acid effect) | −8.0 … +9.0 |
| **`REG`** | Regulatory change (SM 17, [below](#reg-ncg-regulatory-and-non-coding-gene-sm-17)) | −8.0 … +10.0 |
| **`NCG`** | Non-coding RNA gene (SM 17) | −8.0 … +10.0 |

**A pipeline, not cells × a multiplier.** Where the CLN counting codes multiply cases across cells,
a PFD parent code is built by a **fixed sequence of sub-code steps**, each **capped**, then combined:

```
PRD  →  (SPA, splice only)  →  FXN  →  [held]  →  INF  →  parent total
```

| Sub-code | Source | Computed or analyst-coded? |
|---|---|---|
| **`_PRD`** | initial points (a path table or an in-silico predictor), reduced by **SM 18** when positive (mechanism × exon relevance × GDV gate) | **computed** |
| **`_SPA`** | splice assay (SPL path only) | analyst-coded (consumed raw) |
| **`_FXN`** | functional assay, calibrated to points (**SM 20** / Brnich OddsPath) | analyst-coded (consumed raw) |
| **`_INF`** | informative variants at the locus (**SM 19**) | **computed** tally |

**Held combined values.** Between steps the running subtotal is **held and capped** but has **no
code of its own** — SVCv4 is explicit (SM 8 L15): *"there is not a distinct evidence code for the
combination … it is just held until the next step … the VCI will record the separate values."* So
a scoring engine records **both** the separate sub-codes **and** the held combined value. The LoF
path holds `PRD+FXN`; the splice path holds `PRD+SPA` then `PRD+SPA+FXN`. (The registry names
these combination lines, e.g. `NUL_PRD_FXN`; see their code pages.)

### Caps at each step

| Step | LoF (`NUL`/`CDS`) | Splice (`SPL`) | Missense (`MIS`) |
|---|---|---|---|
| `_PRD` | `NUL` `[0, +6]` (`+10` whole-gene deletion only); `CDS` `[−1, +6]` (`−4` whole-gene duplication only); narrower on some paths, below | branch | `[−4, +4]` |
| held `PRD+SPA` | — | `[−6, +6]`² | — |
| held `PRD(+SPA)+FXN` | `[−8, +9/+10]`; `+8` on the SM 10 repeat path, `0` on SM 13 grey and SM 15 violet | `[−8, +9]`² | `[−8, +6]` |
| `_INF` | `[−8, +8]`¹ | `[−8, +8]`¹ | `[−8, +8]` |
| **parent total** | `[−8, +10]`; `[−8, 0]` on SM 13 grey and SM 15 violet, `[−1, +6]` on SM 14 blue and violet | `[−8, +10]` | `[−8, +9]` |

The manuscript's Table 3 allows a path to cap narrower than the code's range. The `NUL` and `CDS`
paths that do:

| Path | `_PRD` | held `PRD+FXN` | parent |
|---|---|---|---|
| SM 9 non-stop decay, SM 16 yellow (`NUL`) | `[0, +4]` | `[−8, +9]` | `[−8, +10]` |
| SM 14 blue (`NUL`, gain with NMD) | `[0, +4]` | none (FXN NA) | `[−1, +6]` |
| SM 9 extension, SM 16 orange (`CDS`) | `[0, +4]` | `[−8, +9]` | `[−8, +10]` |
| SM 10 repeat (`CDS`) | `[−1, 0]` | `[−8, +8]` | `[−8, +10]` |
| SM 13 grey, SM 15 violet (`CDS`, functional alternative start) | `−1` | `[−8, 0]` | `[−8, 0]` |
| SM 14 upper orange (`CDS`, tandem, no NMD) | `[0, +3]` | `[−8, +9]` | `[−8, +10]` |
| SM 14 violet (`CDS`, gain, no NMD) | `[0, +2]` | none (FXN NA) | `[−1, +6]` |
| SM 14 whole-gene duplication (`CDS`) | `[−4, −1]` when the gene is shown not triplosensitive (with no evidence either way, `0.0` or NA: open with the authors) | not stated | not stated |

¹ Some paths cap `_INF` more narrowly, as the manuscript Table 3 footnote allows: `SPL_INF`
`[−8, 0]` on the violet paths (SM 6 Figure 22, SM 11, SM 12); `CDS_INF` `[−8, 0]` on the
grey exon-deletion path (SM 13) and the proven-rescue start-lost path (SM 15); `NUL_INF` and
`CDS_INF` `[−8, +6]` on the blue and violet exon-duplication paths (SM 14). On the `[−8, 0]`
paths only B/LB variants count. The registry records these as `path_caps` on each `_INF` code.

² The held caps are narrower on some paths. Held `PRD+SPA`: yellow `[0, +6]`, orange `[−1, +6]`,
blue `[−2, +2]`, violet `[−3, 0]` (SM 6, 11, 12; manuscript Table 3 gives `[−6, +6]`). Held
`PRD+FXN`: `NUL` `+10`, but `+9` on the frameshift non-stop-decay path (SM 9) and stop-lost
(SM 16); `CDS` `+9`, but `+8` on the in-frame repeat path (SM 10) and `0` on the grey
exon-deletion path (SM 13) and the start-lost path with a functional alternative start (SM 15).
Held `PRD+SPA+FXN` and the `SPL` parent: `[−8, 0]` on the violet paths. The parent `NUL` and `CDS`
take `[−1, +6]` on the SM 14 blue and violet exon-duplication paths, and `CDS` `[−8, 0]` on the
two paths above. The registry records these as `path_caps` on each code.

## `NUL` / `CDS` — loss of function

The **Nonsense** workflow (SM 8) is the canonical LoF pipeline; Frameshift,
Exon-Deletion/Duplication, Start-Lost and Stop-Lost share it. The **NMD prediction routes the
parent code**:

| Prediction outcome | Parent | `_PRD` initial | `_PRD` cap |
|---|---|---|---|
| NMD predicted, **no** rescue *(yellow)* | **`NUL`** | +6.0 | `[0, +6]` |
| NMD predicted, **rescue** by alt-Met *(orange)* | **`CDS`** | −1.0 … +6.0 | `[−1, +6]` |
| **No** NMD *(escapes; downstream loss; violet)* | **`CDS`** | 0.0 … +6.0 (first row that applies) | `[0, +6]` |

The line records the prediction (`nmdPredicted`) and the fact behind it, the stop's distance to the
last exon-exon junction (`ptcDistanceToLastJunction`, in nucleotides, positive when the stop is
upstream of it).

1. **`_PRD`** — initial points (from the NMD prediction) **× SM 18**, capped to the branch range.
   The initial points are one leaf code, `NUL_PRD_INIT` or `CDS_PRD_INIT`: a fixed award on a
   `NUL` path, or on a `CDS` path the first row of the path's ordered table that applies (the
   rows are on each [variant-type pathway](../../explore/pathways/index.md) page).
2. **`_FXN`** — a calibrated functional assay (SM 20; mechanism and capability gates), raw;
   `_ND` if none. *(NA on gain paths.)*
3. **held `PRD+FXN`** — `cap(PRD + FXN, [−8, +9/+10])`; **recorded, no code.**
4. **`_INF`** — informative NMD variants in the same exon (SM 19), capped `[−8, +8]`.
5. **parent** — `cap(held + INF, [−8, +10])`.

The `CDS` branches run the identical pipeline with a `+9.0` held cap. Their `_PRD` floor is set by
the path: `0.0` on the violet (no-NMD) paths of SM 8 and 9, `−1.0` on the orange (rescue) paths,
where a proven functional alternative start scores `−1.0`. The paths that cap narrower are in the
table above.

For a **frameshift whose new stop lies past the native stop** (SM 9), the violet `CDS` path and
the non-stop decay (`NUL`) or extension (`CDS`) path are both assessed, and the higher applies;
the two are never summed.

An **in-frame indel** whose splice prediction suggests an effect is also assessed on the missense
splice path (SM 10), and the higher applies. In the **mitochondrial genome** there are no introns,
so splicing and NMD do not apply (SM 22): the `SPL` line is NA and NMD is not asked.

## `SPL` — splice

**Canonical-Splice** (SM 11) and **Intronic / Synonymous** (SM 12) share this pipeline (the missense
splice path reuses it too). Unlike LoF, it inserts a **splice-assay (`_SPA`)** step, so it holds
**two** intermediate values.

`PRD → SPA → [held PRD+SPA] → FXN → [held PRD+SPA+FXN] → INF → parent`

1. **`SPL_PRD`** — initial points (`SPL_PRD_INIT`: a fixed award, or the first row of the path's
   ordered table that applies) **× SM 18**, capped to the branch.
2. **`SPL_SPA`** — RNA splice-assay result, coded to points (raw); `_ND` if none. *(On canonical
   splice the assay usually **reduces** the PRD; on the missense splice path it scales it up.)*
3. **held `PRD+SPA`** — `cap(PRD + SPA, branch)`; recorded, no code.
4. **`SPL_FXN`** — protein/functional assay (SM 20), raw.
5. **held `PRD+SPA+FXN`** — `cap(…, [−8, +9])`; recorded, no code.
6. **`SPL_INF`** — informative splice variants (SM 19), capped `[−8, +8]`.
7. **parent** — `cap(held + INF, [−8, +10])`.

The splice **prediction outcome** sets the caps (Canonical splice, SM 11):

| Prediction outcome | `_PRD` cap | notes |
|---|---|---|
| NMD predicted | `[0, +6]` | strongest LoF splice |
| Frameshift, no NMD | `[−1, +6]` | |
| Splice change, no frameshift (in-frame) | `[−1, +6]` | |
| Uncertain | `[0, 0]` | PRD 0; parent `[−8, +10]`, held PRD+SPA+FXN `+9` |
| Unlikely *(violet)* | `[−1, 0]` | **benignity-only** — every cap `≤ 0` |

*(Intronic/Synonymous, SM 12, runs the same pipeline with its own path set.)*

**Choosing the path.** The pre-selected splice predictor sorts the VBC. For SpliceAI, a score
above 0.2 is likely, below 0.1 unlikely, and between them indeterminate (blue); SM 12 also sends a
high score with an ambiguous product to blue. Scores of exactly 0.1 and 0.2 fall in no band; the
model treats them as indeterminate. A likely effect takes yellow or orange by the predicted
product.

**Splice assay by path** (`SPL_SPA`, coded `−6` to `+3`):

| Path | Canonical splice (SM 11) | Missense (SM 6), intronic / synonymous (SM 12) |
|---|---|---|
| yellow, orange | near-complete `0`; substantial `−25%` of `SPL_PRD`; incomplete or none `−100%` | near-complete `+100%` of `SPL_PRD`; substantial `+50%`; incomplete or none `0` |
| blue | `+2` … `−2` by how clearly the product is present or absent | the same |
| violet | near-complete: reconsider the path; low-level `0`; none `−2` | the same |

On the SM 11 orange paths, when `SPL_PRD` is `0.0` or below the assay gives `0.0` (Figure 7
prints "≤0.0"; the text says "−1.0 or 0.0"). "Near-complete" means 100% aberrant product in vitro,
or 50% in a patient sample with a second working allele. Patient RNA counts on the canonical
yellow and orange paths; SM 6 blue, SM 11 blue and violet, and SM 12 violet take controlled
constructs only (SM 6 violet allows patient RNA with a caution). The line item's `sampleSource`
says which: `patient` or `engineered`. A product that differs from the
prediction sends the analyst back to the path choice. A calibrated assay may adjust the table.

## `MIS` — missense (dual path, take-higher)

A missense VBC is scored on **two paths** and the **higher applies** (SM 6): an **amino-acid** path
(`MIS_`) and a **splice** path (`SPL_`, the pipeline above). SM 6 L157: a negative/absent splice
total → amino-acid; a positive splice total → the higher; a **positive tie → amino-acid** (the
amino-acid effect has the higher prior). Editing splice inputs can therefore flip *which parent
code the variant reports*.

`MIS_PRD → [held PRD+FXN] → MIS_INF → mis_total`

- **`MIS_PRD`** — one **pre-selected calibrated predictor** (AlphaMissense / BayesDel / ESM1b /
  MutPred2 / REVEL / VARITY_R / VEST4), initial **+4** (pathogenic) down to **−3…−4** (benign),
  **× transcript relevance** (exon fraction only — **no** mechanism axis and **no** GDV gate, since
  predictors already capture LoF + GoF). Cap **[−4, +4]**.
- **`MIS_FXN`** — functional assay (SM 20), raw. held `PRD+FXN` cap **[−8, +6]**.
- **`MIS_INF`** — six leaf codes (below), cap **[−8, +8]**.
- **mis_total** — `cap(held + INF, [−8, +9])`.

### `MIS_INF` — informative variants (SM 6) {#mis_inf-four-categories-sm-6}

An informative variant here is a distinct, classified variant at the **same codon** as the VBC
(different nucleotide). Each is placed in one leaf code. A line scores its variants at a set
value each, plus a one-time extra when any of them is Pathogenic (Benign on the benign rows); the
leaf lines add, cap **[−8, +8]**.

| Leaf code | meaning | each variant | once more, if any is P (B) |
|---|---|---|---|
| `MIS_INF_PLP_SAME_AA` | P/LP, **same** amino-acid change | +2.0 | +2.0 |
| `MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE` | P/LP, **different** amino acid, Grantham distance ≤ the VBC's | +1.0 | +1.0 |
| `MIS_INF_BLB_DISTINCT_AA_GRANTHAM_GE` | B/LB, different amino acid, Grantham distance ≥ the VBC's | −1.0 | −1.0 |
| `MIS_INF_BLB_SAME_AA` | B/LB, same amino-acid change | −2.0 | −2.0 |
| `MIS_INF_OTHER` | classified, but meets none of the four rows | 0 | — |
| `MIS_INF_MOTIF` | the VBC is at a robust deleterious motif residue (SM 7) | +1.0, once | — |

So the first P with the same amino acid is +4.0 and each further P/LP +2.0, as SM 6 words it. A
VUS, or a variant meeting none of the four rows, scores 0. Only variants that act through the
amino-acid change count here; one that acts through splicing counts under `SPL_INF`, and the
converse holds. The motif award applies only when there is no P/LP and no
B/LB informative variant at the codon.

### Take-higher

| splice total `SPL_` | result |
|---|---|
| negative or absent | amino-acid `MIS_` applies |
| 0, with `MIS_` negative | splice `SPL_` applies (total 0) |
| positive, `> MIS_` | splice `SPL_` applies (parent code becomes `SPL`) |
| positive, `≤ MIS_` (incl. tie) | amino-acid `MIS_` applies |

SM 6 Table 1 gives the zero row; the text is silent on a splice total of exactly 0, and the
table governs.

## `REG` / `NCG` — regulatory and non-coding gene (SM 17)

!!! note "A first framework"

    The manuscript names `REG`, `NCG` and their `_PRD`, `_FXN` and `_INF` as standard codes.
    SM 17 calls its rules an initial framework that later versions may change substantially,
    and no practice variant reaches either family yet.

`REG` scores a VBC in a promoter or a 5′ or 3′ UTR that changes how much of a gene is made; `NCG`
scores a VBC that damages a non-coding RNA gene. Both follow the pattern of the coding families:

```
REG = (REG_PRD + REG_FXN → REG_PRD_FXN) + REG_INF      REG_PRD = REG_PRD_INIT × PRD_MECH_EXON_REL
NCG = (NCG_PRD + NCG_FXN → NCG_PRD_FXN) + NCG_INF      NCG_PRD = NCG_PRD_INIT × PRD_MECH_EXON_REL
```

| Step | `REG` | `NCG` |
|---|---|---|
| `_PRD_INIT` | first row that applies: whole promoter `+6.0`; part of the promoter, or a whole UTR or element implicated in the mechanism `+4.0`; a confirmed critical motif `+2.0`; a new upstream start codon `+2.0`; a predictor suggests damage `+1.0`; otherwise `0.0` | a critical motif, structure or region implicated in the mechanism `+2.0`; otherwise `0.0` |
| `PRD_MECH_EXON_REL` | the SM 18 mechanism × relevance fraction, positive points only | the same |
| `_FXN` | `−8.0 … +8.0` | `−8.0 … +8.0` |
| held `PRD+FXN` | `[−8, +9]` | `[−8, +9]` |
| `_INF` | `[−8, +8]` | `[−3, +3]` |
| parent | `[−8, +10]` | `[−8, +10]` |

No prediction row is negative: no predictor is yet calibrated for these variants. Manuscript
Table 3 gives `REG_PRD` a −1 floor, and the code list takes that range; whether a −1 row is
intended is open with the authors; the reference scorer holds `REG_PRD` at 0 or above meanwhile.
In the mechanism step, the MDE's mechanism must be consistent with the predicted direction of
effect (a VBC predicted to lower the gene's product is weighed against loss of function); the
code list gives `PRD_MECH_EXON_REL` a second mechanism type, `CONSISTENT_WITH_EFFECT`, for `REG`
and `NCG`.

A VBC that reaches the coding sequence is also scored on its coding path, and the higher result
is kept. A deletion of a whole non-coding RNA gene, and no other gene, is scored on `NUL`, not
`NCG`. Routing (SM 17):

- a VBC in a UTR intron, or in a non-coding RNA gene, that is predicted to affect splicing takes
  the canonical splice or intronic workflow (SM 11, 12) instead;
- a VBC in a distal regulatory element is classified only when the element has a validated link
  to the target gene and the gene's validity for the MDE is Moderate or stronger; an expert then
  adapts the promoter and UTR rows (SM 17 gives no table, and says more guidance will follow);
- a deletion that reaches more than one gene follows the CNV standards;
- exon deletions and duplications in a non-coding RNA gene use SM 17, not SM 13 or 14.

Informative variants follow the SM 19 schedule in both families, with two added rules (SM 17):

- **`REG_INF`**: a variant in the same region, binding site or motif counts only when it is
  predicted to act through the same mechanism, not merely because it lies in the same region.
  A P/LP variant counts when its impact is the same or lesser than the VBC's; a B/LB variant
  when the same or greater.
- **`NCG_INF`**: a variant counts only when it has been independently shown to have the same
  mechanistic effect as the VBC. Sharing the critical motif or region that set the initial
  points does not count; that would count the same evidence twice.

## Molecular Mechanism & Exon Relevance (SM 18)

The SM 18 multiplier has two axes — how well established it is that the MDE's **mechanism is
consistent with the VBC's predicted effect**, and the **exon relevance** category
(Supplementary Material 18).
It is applied to **positive** initial points only (`≤ 0` passes through unchanged):

- **GDV gate:** if gene-disease validity is Limited or below (or unknown), the mechanism is
  treated as *Uncertain* → **× 0** (such an MDE earns no predictive points). See
  [gene-disease validity](index.md#gene-disease-validity).
- Otherwise the fraction carried forward is **mechanism × exon**:

| Mechanism consistent with predicted effect | × | | Exon relevance | × |
|---|---|---|---|---|
| Established | 1.0 | | All | 1.0 |
| Likely | 0.5 | | Most | 0.5 |
| Suspected | 0.25 | | Few | 0 |
| Uncertain or Inconsistent (incl. not assessed) | 0 | | *(none given)* | 1.0 † |

† The model's default when no tier is recorded; SM 18 gives no rule for it.

- Every cell is the product of the two fractions, so `Suspected × Most` is **0.125** (SM 18
  Figure 1). The matrices copied into SM 6, 8 and 11 print 0% for that cell (Q139) and still
  head the mechanism axis "LOF" (Q174); both are open with the authors. Whole-gene deletions (SM 13) use **mechanism only** (no exon axis).
- **Exon overrides:** an exon known not to be disease-relevant multiplies by **0**; an exon that
  harbours expert-classified or well-established P variants takes **no reduction** (× 1.0),
  whatever its tier.
- The tiers are defined on **disease-relevant** transcripts. An exon in neither MANE Select nor
  MANE Plus Clinical takes **Few** only.

The missense amino-acid path is the exception: `MIS_PRD` uses **transcript relevance only** (the
exon fraction), **no** mechanism axis and **no** GDV gate — predictors already capture LoF + GoF.

## Informative Variants (SM 19)

An informative variant is a variant **other than the VBC** that informs its classification
(Supplementary Material 19).
Which variants count:

- it is classified under SVCv4 standards, **or** it is 3–4 stars in ClinVar, and the analyst is
  satisfied the VBC was not used as evidence for it;
- an LP classified on predictive data alone does not count;
- SM 19 *recommends* counting only variants whose evidence codes differ from the VBC's; the
  model's baseline requires it;
- for a VBC in a loss-of-function MDE, variants from a gain-of-function MDE are not informative;
- the variant is classified against the same MDE. SM 19 also allows an allelic MDE with the same
  mechanism; whether that overrides the "same MDE" wording of SM 6 and SM 8–17 is open with the
  authors.

Distinct classified variants at the locus (same-consequence, same MDE) are tallied: **+2.0** for
the first distinct Pathogenic informative variant and **+1.0** each additional distinct P;
**+1.0** each for LP-only. **Only distinct variants count** — a single observation counts the
same as ten; repeats of the same variant don't re-count. VUS → 0. This evidence has its
own cap of **−8 to +8** (`NCG_INF` −3 to +3; some paths narrower, see the caps table). The
Benign / Likely-Benign side mirrors it: **−2.0** for the first distinct B, **−1.0** for the first
LB, and **−1.0** for each further B or LB (SM 6 Figure 22, SM 11–13, and SM 8 and 9 by "similar
logic"). `_ND` when nothing is classified.
Unlike the other pipeline steps, informative-variant points are **not** reduced by the
[Molecular Mechanism & Exon Relevance](#molecular-mechanism-exon-relevance-sm-18) matrix.
Each family records this as three leaf codes — `NUL_INF_PLP` / `_VUS` / `_BLB`, and the same for
`CDS_INF` and `SPL_INF`: each P or LP `+1.0`, plus `+1.0` once if any is P; each VUS `0.0`; each B
or LB `−1.0`, plus `−1.0` once if any is B. This gives the same totals as the tally. Which variants
are eligible depends on the VBC's path through its variant-type workflow. Missense uses its own
six leaf codes — see [`MIS_INF`](#mis_inf-four-categories-sm-6).

## Functional Assays (SM 20)

Functional evidence comes in two kinds
(Supplementary Material 20):

- **protein / cellular assays** — assay type, OddsPath, pathogenic and benign controls (with
  counts), whether there were false positives or negatives, and fidelity to the disease mechanism;
- **animal models** — model type, species, whether the ortholog is established, phenotype
  replication, inheritance match, local sequence similarity, and fidelity to the disease
  mechanism.

The steps (SM 20 Figure 1): no data is `*_FXN_ND`. An assay that does **not** measure a mechanism
consistent with the MDE's pathogenic variants, or **cannot measure the VBC's molecular
consequence**, is **not applicable** (`*_FXN_NA`). Otherwise the strength is set or read.

Strength comes from a likelihood ratio (Brnich et al.), a published MaveMD calibration, or
Tables 1–2 for small experiments with no false results. Protein/cellular assays are calibrated by
an **OddsPath** that **requires both pathogenic and benign variant controls** (text rule; Figure 1
has no controls step; the outcome on failure is open). Table 1 (pathogenicity) and Table 2
(benignity) read the points from the numbers of benign and pathogenic controls, up to `+3` and
`−3`. Animal-model evidence ranges **`_FXN_0.0` to `+4.0`** per Table 3, weighted by phenotype
replication and inheritance match, and awarded only when protein-level similarity is high. For an
ortholog, mouse protein identity above 90% is high and below 70% low; zebrafish above 80% is high.

Multiple assays combine by rule (same readout + same direction → strongest only; opposite
directions → sum; distinct functions → the most disease-relevant). Functional (`*_FXN`) points
**add to** predictive (`*_PRD`) points. **Carve-outs:** RNA splicing assays (RT-PCR / RNAseq /
minigene / edited splice sites) are **not** `*_FXN` — they are `SPL_SPA`, handled in the splice
flow diagrams (SM 6/11/12). Assays of samples from affected individuals are phenotype evidence
(`LOC_PHE`, SM 5), unless three or more unrelated individuals with the VBC show the same
abnormality. The line item's `sampleSource` says which: `patient` or `engineered`.

Some paths narrow the line: violet `SPL_FXN` and the SM 15 functional-alternative-start
`CDS_FXN` take benign points only (`−8` to `0`); SM 10 in-frame indels take only assays of the
amino-acid change's effect on protein function; the SM 14 blue and violet exon-duplication paths
are `NA`; an SM 17 whole-gene deletion needs an assay confirming complete loss of the gene.

## Determining Critical Amino Acids (SM 7)

An analyst may determine that a VBC lies in a critical residue or domain
(Supplementary Material 7).
It is scored as `MIS_INF_MOTIF` under `MIS_INF` (SM 6); SM 7 describes it as added on top of the
in-silico points.

```mermaid
flowchart TD
    START([VBC in a critical residue or domain?]) --> D1{Residue or domain?}
    D1 -->|Critical domain| DOM[No specific point recommendation<br/>double-counting risk · analyst discretion]:::domain
    D1 -->|Critical residue| D2{Function role well-established<br/>AND no informative variants?}
    D2 -->|Yes| ADD[May add +1.0<br/>on top of the in-silico score]:::residue
    D2 -->|No| NONE[No additional points]:::none

    classDef domain fill:#cdb4db,stroke:#9d7bb0,color:#241a2e;
    classDef residue fill:#8ecae6,stroke:#4f9fc4,color:#06222e;
    classDef none fill:#e5e7eb,stroke:#b8bcc6,color:#20232e;
```

For **critical domains**, SM 7 makes no specific point recommendation — v4 substantially
strengthened the in-silico predictors (which already capture much of the critical-domain signal),
so adding domain points risks *double-counting*. Not every conserved domain is critical:
immunoglobulin-like domains generally do not qualify, and a duplicated domain (e.g. the BRCA1 BRCT
motif) may tolerate disruption of one copy. A domain counts as critical only with experimental
evidence that disrupting it impairs function. For **critical residues** (e.g. the Gly-X-Y motif
glycine in triple-helical collagens; Cys-Cys bridge cysteines in FBN1/NOTCH3; the cys/his of a
C2H2 zinc finger in GLI3), an analyst may add **+1.0 point**, but **only if** the residue's
functional role is well-established **and** there are no informative variants (`_INF_`). A
caution applies throughout: avoid using this to reach **+5.0 on prediction alone**, especially
for a variant never observed in an affected individual.
