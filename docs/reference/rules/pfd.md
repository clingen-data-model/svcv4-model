# Rules as documented: PFD

!!! warning "Rules as documented"

    SVCv4 rules as documented in the October 2026 drafts; the rules are owned by the
    specification (CSpec), not this model.

The scoring rules shared by the Predictive & Functional Data (PFD) codes —
[`NUL`](../../explore/codes/NUL.md), [`CDS`](../../explore/codes/CDS.md),
[`SPL`](../../explore/codes/SPL.md) and [`MIS`](../../explore/codes/MIS.md) and their sub-codes —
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
| **`NUL`** | Null / loss-of-function with NMD | −8.0 … +10.0 |
| **`CDS`** | Coding-sequence LoF that escapes NMD (rescue / no-NMD) | −8.0 … +10.0 |
| **`SPL`** | Splice effect | −8.0 … +10.0 |
| **`MIS`** | Missense (amino-acid effect) | −8.0 … +9.0 |
| `NCG` / `REG` | Non-coding / regulatory | *(not yet modeled)* |

**A pipeline, not cells × a multiplier.** Where the CLN counting codes multiply cases across cells,
a PFD parent code is built by a **fixed sequence of sub-code steps**, each **capped**, then combined:

```
PRD  →  (SPA, splice only)  →  FXN  →  [held]  →  INF  →  parent total
```

| Sub-code | Source | Computed or analyst-coded? |
|---|---|---|
| **`_PRD`** | in-silico prediction, reduced by **SM 18** (mechanism × exon relevance × GDV gate) | **computed** |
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
| `_PRD` | branch `[0/−1, +6]` | branch | `[−4, +4]` |
| held `PRD+SPA` | — | branch `[−8, +10]` | — |
| held `PRD(+SPA)+FXN` | `[−8, +9/+10]` | `[−8, +9]` | `[−8, +6]` |
| `_INF` | `[−8, +8]` | `[−8, +8]` | `[−8, +8]` |
| **parent total** | `[−8, +10]` | `[−8, +10]` | `[−8, +9]` |

## `NUL` / `CDS` — loss of function

The **Nonsense** workflow (SM 8) is the canonical LoF pipeline; Frameshift,
Exon-Deletion/Duplication, Start-Lost and Stop-Lost share it. The **NMD prediction routes the
parent code**:

| Prediction outcome | Parent | `_PRD` initial | `_PRD` cap |
|---|---|---|---|
| NMD predicted, **no** rescue *(yellow)* | **`NUL`** | +6.0 | `[0, +6]` |
| NMD predicted, **rescue** by alt-Met *(orange)* | **`CDS`** | −1.0 … +6.0 | `[−1, +6]` |
| **No** NMD *(escapes; downstream loss)* | **`CDS`** | +6.0 | `[0, +6]` |

1. **`_PRD`** — initial points (from the NMD prediction) **× SM 18**, capped to the branch range.
2. **`_FXN`** — a calibrated functional assay confirming loss of transcript/protein (SM 20), raw;
   `_ND` if none. *(NA on gain paths.)*
3. **held `PRD+FXN`** — `cap(PRD + FXN, [−8, +9/+10])`; **recorded, no code.**
4. **`_INF`** — informative NMD variants in the same exon (SM 19), capped `[−8, +8]`.
5. **parent** — `cap(held + INF, [−8, +10])`.

The `CDS` branches (rescue / no-NMD) run the identical pipeline with a `−1.0`-floored `_PRD` and a
`+9.0` held cap.

## `SPL` — splice

**Canonical-Splice** (SM 11) and **Intronic / Synonymous** (SM 12) share this pipeline (the missense
splice path reuses it too). Unlike LoF, it inserts a **splice-assay (`_SPA`)** step, so it holds
**two** intermediate values.

`PRD → SPA → [held PRD+SPA] → FXN → [held PRD+SPA+FXN] → INF → parent`

1. **`SPL_PRD`** — initial points (from the splice prediction) **× SM 18**, capped to the branch.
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
| Uncertain | `[0, 0]` | PRD 0; parent capped `+8` |
| Unlikely *(violet)* | `[−1, 0]` | **benignity-only** — every cap `≤ 0` |

*(Intronic/Synonymous, SM 12, runs the same pipeline with its own path set. The missense splice
path, SM 6, inverts the blue/violet parent caps — a suspected SM 6 inconsistency, reproduced and
flagged.)*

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
- **`MIS_INF`** — the **four-category** tally (below), cap **[−8, +8]**.
- **mis_total** — `cap(held + INF, [−8, +9])`.

### `MIS_INF` — four categories (SM 6)

| Category | meaning | tally |
|---|---|---|
| `SAME_AA_PATHOGENIC` | different variant, **same** amino-acid change, P/LP | **doubled**: +4 first P / +2 first LP, +2 each more |
| `DISTINCT_AA_PATHOGENIC` | **different** AA change at the residue, P/LP | standard: +2 / +1 / +1 |
| `DISTINCT_AA_BENIGN` | different AA change, B/LB | standard *(negative)* |
| `SAME_AA_BENIGN` | same AA change, B/LB | **doubled** *(negative)* |

A VUS or off-polarity class scores 0. (The SM 7 motif-variant special case is deferred.)

### Take-higher

| splice total `SPL_` | result |
|---|---|
| negative or absent | amino-acid `MIS_` applies |
| positive, `> MIS_` | splice `SPL_` applies (parent code becomes `SPL`) |
| positive, `≤ MIS_` (incl. tie) | amino-acid `MIS_` applies |

## Molecular Mechanism & Exon Relevance (SM 18)

The SM 18 multiplier has two axes — the GenCC **mechanism** level and the **exon relevance**
category ([Supplementary Material 18](https://docs.google.com/document/d/1BLnsgxLY0TibwylFWz0SeGGeCusWwSokrgU4qsmBiaw/edit)).
It is applied to **positive** initial points only (`≤ 0` passes through unchanged):

- **GDV gate:** if gene-disease validity is below **Moderate** (or unknown), the mechanism is
  treated as *Uncertain* → **× 0** (a below-Moderate MDE earns no predictive points). See
  [gene-disease validity](index.md#gene-disease-validity).
- Otherwise the fraction carried forward is **mechanism × exon**:

| GenCC mechanism | × | | Exon relevance | × |
|---|---|---|---|---|
| Established | 1.0 | | All | 1.0 |
| Likely | 0.5 | | Most | 0.5 |
| Suspected | 0.25 | | Few | 0 |
| Uncertain | 0 | | *(none given)* | 1.0 (generous default) |

- Every cell is the product of the two fractions, so `Suspected × Most` is **0.125** (SM 18
  Figure 1). Whole-gene deletions (SM 13) use **mechanism only** (no exon axis).

The missense amino-acid path is the exception: `MIS_PRD` uses **transcript relevance only** (the
exon fraction), **no** mechanism axis and **no** GDV gate — predictors already capture LoF + GoF.

## Informative Variants (SM 19)

An informative variant is a variant **other than the VBC** that informs its classification
([Supplementary Material 19](https://docs.google.com/document/d/1hNfdtdvDT4dob9oDBrL_UzVV_MYiWnwERfli76EAbyQ/edit)).
To count, it must have reached its classification via *different* evidence codes than the VBC;
an external classification is usable only at 3–4 stars, and only when the VBC was not used as
evidence for it.

Distinct classified variants at the locus (same-consequence, same MDE) are tallied: **+2.0** for
the first distinct Pathogenic informative variant and **+1.0** each additional distinct P;
**+1.0** each for LP-only. **Only distinct variants count** — a single observation counts the
same as ten; repeats of the same variant don't re-count. VUS → 0. This evidence has its
own cap of **−8 to +8**; the negative (Benign / Likely-Benign) side is *inferred from that cap*
rather than spelled out in SM 19 (symmetric negatives for B/LB). `_ND` when nothing is classified.
Unlike the other pipeline steps, informative-variant points are **not** reduced by the
[Molecular Mechanism & Exon Relevance](#molecular-mechanism-exon-relevance-sm-18) matrix.
Missense uses a richer **four-category** tally — see [`MIS_INF`](#mis_inf-four-categories-sm-6).

## Functional Assays (SM 20)

Functional evidence comes in two kinds
([Supplementary Material 20](https://docs.google.com/document/d/1X68otBl4YvdXlP1bOD83JO4kIod0Ol5BoLB4CLxqijA/edit)):

- **protein / cellular assays** — assay type, OddsPath, pathogenic and benign controls (with
  counts), whether there were false positives or negatives, and fidelity to the disease mechanism;
- **animal models** — model type, species, whether the ortholog is established, phenotype
  replication, inheritance match, local sequence similarity, and fidelity to the disease
  mechanism.

Protein/cellular assays are calibrated by an **OddsPath** (likelihood ratio) that **requires both
pathogenic and benign variant controls**; small experiments with no false positives/negatives read
points from lookup Tables 1/2, while experiments with FP/FN, trichotomized data, or MAVE need
expert calibration (out of scope). Animal-model evidence ranges **`_FXN_0.0` to `+4.0`** per
Table 3, weighted by phenotype replication, inheritance match, and local sequence similarity.

Two gates apply: an assay that does **not** faithfully recapitulate the disease molecular mechanism
scores `FXN_0.0`; and multiple assays combine by rule (same readout + same direction → strongest
only; opposite directions → sum; distinct functions → the most disease-relevant). Functional
(`*_FXN`) points **add to** predictive (`*_PRD`) points. **Carve-out:** RNA splicing assays
(RT-PCR / RNAseq / minigene) are **not** `*_FXN` — they are `SPL_SPA`, handled in the splice flow
diagrams (SM 6/11/12).

## Determining Critical Amino Acids (SM 7)

An analyst may determine that a VBC lies in a critical residue or domain
([Supplementary Material 7](https://docs.google.com/document/d/1a64UTev9P35YGStF7YjaprB8znWS5OC5qbBZBMMLA_s/edit)).
It has **no parent code** of its own — the points add to whichever `_PRD_` applies (most commonly
`MIS_PRD_`).

```mermaid
flowchart TD
    START([VBC in a critical residue or domain?]) --> D1{Residue or domain?}
    D1 -->|Critical domain| DOM[No specific point recommendation<br/>double-counting risk · analyst discretion]:::domain
    D1 -->|Critical residue| D2{Function role well-established<br/>AND max score not yet reached?}
    D2 -->|Yes| ADD[May add up to +2.0<br/>on top of the in-silico score]:::residue
    D2 -->|No| NONE[No additional points]:::none

    classDef domain fill:#cdb4db,stroke:#9d7bb0,color:#241a2e;
    classDef residue fill:#8ecae6,stroke:#4f9fc4,color:#06222e;
    classDef none fill:#e5e7eb,stroke:#b8bcc6,color:#20232e;
```

For **critical domains**, SM 7 makes no specific point recommendation — v4 substantially
strengthened the in-silico predictors (which already capture much of the critical-domain signal),
so adding domain points risks *double-counting*. Not every conserved domain is critical:
immunoglobulin-like domains generally do not qualify, and a duplicated domain (e.g. the BRCA1 BRCT
motif) may tolerate disruption of one copy. For **critical residues** (e.g. the Gly-X-Y motif
glycine in triple-helical collagens; Cys-Cys bridge cysteines in FBN1/NOTCH3; the cys/his of a
C2H2 zinc finger in GLI3 — SM 7 prints "C2H4", an apparent typo), an analyst may add **up to +2.0
points**, but **only if** the residue's functional role is well-established **and** the `_PRD_` +
`_INF_` combination has not already reached its cap. A caution applies throughout: avoid using this
to reach **+6.0 on prediction alone**, especially for a variant never observed in an affected
individual.
