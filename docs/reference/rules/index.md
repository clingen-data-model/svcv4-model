# Rules as documented

!!! warning "Rules as documented"

    SVCv4 rules as documented in the October 2026 drafts and the November 2026 review version;
    the rules are owned by the specification (CSpec), not this model.

These pages hold the scoring tables of the SVCv4 Supplementary Materials as this project read
them: the points per cell, how cells add up, and the caps and gates between codes. They are the
pages that collect the rule values. The code pages under
[Explore](../../explore/codes/index.md) say what each line records and which data items it holds,
and link here for the numbers. When the rules are published in CSpec, these pages will link there
instead.

| Page | Codes | Source |
|---|---|---|
| [POP](pop.md) | `POP_FRQ`, `POP_HMZ` | SM 3 |
| [CLN](cln.md) | `CLN_AFF`, `CLN_DNV`, `CLN_ALT`, `CLN_UAF`, `CLN_CCS` | SM 4 |
| [LOC](loc.md) | `LOC_PHE`, `LOC_SEG` | SM 5 |
| [PFD](pfd.md) | `NUL`, `CDS`, `SPL`, `MIS` and their sub-codes; provisional `REG`, `NCG` | SM 6–17, SM 7, 18, 19, 20 |

The [reference scorer](../scoring.md) implements these tables to re-check the practice examples.
It is not authoritative.

![Human Observational Data with workflows](../../assets/images/hod-workflows.png){ loading=lazy }

*The Human Observational Data section of the SVCv4 Summary Table, with its code workflows.
(Figure provided by the SVCv4 Standards group.)*

## Gates — order your work so you don't collect what gets zeroed

A **gate** is a condition, set by an earlier input or assessment, that makes a
later assessment **not applicable** or forces its score to a fixed value. Knowing
the gates up front lets a curator sequence the work — settle the gating inputs
first, and skip data collection that a gate would discard. None of these are
enforced by the model this phase; they are documented so the ordering is
deliberate.

| Gate | Set by | Effect when it trips | Do this first |
| --- | --- | --- | --- |
| **POP_FRQ gate** | `pop_frq_points` (from the POP assessment) | If `pop_frq_points` is **not** `0.0` or `−1.0` (the variant is too common), `CLN_AFF` and `CLN_DNV` become **NA** — affected/de-novo probands won't be scored. At `−3.0`, SM 3 Figure 1 lets case-control and confirmed de novo evidence be applied with caution. | Do **POP first**. If the variant fails the frequency gate, don't collect affected/de-novo case evidence for scoring. |
| **High-frequency stop** | `pop_frq_points` on `SVCV4` | At 15× the DAFT or more, unless another source calls the VBC P/LP, `POP_FRQ` is `−6.0` and every other code is **NA** (SM 3 Figure 1; the prose makes the stop optional). | Check the frequency before anything else; a variant this common may need nothing more. |
| **Gene-disease validity gate** | `gene_disease_validity` (see [below](#gene-disease-validity)) | Below **Moderate** (or unclassified), the PFD molecular-mechanism multiplier (SM 18) is treated as Uncertain and can zero the mechanism-scaled predictive/functional contribution; it also limits the highest reachable class (manuscript Table 2). | Record gene-disease validity **before** investing in predictive/functional (PFD) collection for a weakly-validated gene↔MDE pair. |
| **CLN_CCS exclusivity** | A variant-specific case-control study (`CLN_CCS`) being used | When `CLN_CCS` scores above 0, all other clinical codes are **NA except `CLN_DNV`** — `CLN_AFF`, `CLN_UAF`, and `CLN_ALT` won't be scored. | Decide whether a case-control study is your clinical evidence **before** compiling individual probands you can't also score. |
| **Non-segregation flip** | An observed non-segregation in a family (`LOC_SEG`) | A non-segregation **zeroes `LOC_PHE`** and **flips `LOC_SEG` to `−4.0`** (benign evidence) for the relevant MOI. | Confirm segregation and parental relationships early; a single non-segregation overrides accumulated locus support. |

The through-line: **frequency and validity are settled first, the clinical
evidence *type* is chosen before probands are compiled, and family relationships
are confirmed before locus evidence is banked.** Gates are cited to their
Supplemental Material (POP_FRQ + CLN_CCS: SM 4; mechanism multiplier: SM 18;
segregation: SM 5); CSpec remains authoritative for the arithmetic.

### Gene-disease validity

The **ClinGen gene-disease validity** for the gene ↔ MDE pair (Definitive, Strong, Moderate,
Limited, Disputed, Refuted, or Not Classified) is recorded up front. It is not a per-workflow
evidence input like MOI; it is a **precondition** that gates scoring and outcomes in two distinct
places, independent of how much variant-level evidence is accumulated:

- **Downstream — which classification tiers are reachable** (manuscript Table 2).
  `Definitive` and `Strong` allow every class; `Moderate` allows up to `Likely
  Pathogenic`; `Limited` allows up to VUS-high (lower by judgement). Below
  `Limited`, the variant is not classified and is reported as a variant in a gene
  of uncertain significance. This is a gate evaluated *after* the points-based
  scoring, bounding what the score is allowed to conclude. The code list keeps
  these limits on `SVCV4` (`gdv_max_classification`).
- **Upstream — whether molecular-mechanism evidence counts at all.** Per SM 18,
  the molecular-mechanism multiplier that scales predictive points in the PFD
  (Predictive & Functional Data) workflows may only be applied for MDEs at
  **Moderate or higher** validity. For MDEs at **Limited or below**, the
  mechanism is treated as `Uncertain`, which zeroes the mechanism multiplier
  (and hence the mechanism-scaled predictive points). So validity feeds the
  PFD scoring pipeline upstream, before any final-tier gate.

**Not classified vs. not captured.** A gene↔MDE pair ClinGen has not assessed is recorded as
`NOT_CLASSIFIED`, which is *not* the same as leaving the value absent. An absent value means the
curator did not capture validity at all; `NOT_CLASSIFIED` means they looked and ClinGen has no
classification for this pair (SM 18 notes such an MDE must then be assessed manually).

## Scores depend on each other

A `score` is a **computed** value, not a fixed annotation. Cross-code rules make one line's score
depend on *other* lines' values: the **`POP_FRQ` gate** zeroes `CLN_AFF` / `CLN_DNV` unless the
VBC's `POP_FRQ` score is `0.0` or `−1.0`, and at 15× the DAFT or more the high-frequency stop can
make every other code NA; **`CLN_CCS` exclusivity** silences its siblings;
**category caps** bound sums; the take-higher `MIS` vs `SPL` choice picks one path. So when a
curator revises **previously collected evidence** — say a new gnomAD release lifts the VBC's FAF
and flips `POP_FRQ` from `−1.0` to `−3.0` — the change **ripples**: `CLN_AFF` and `CLN_DNV` drop
to NA, the `CLN` subtotal shifts, and the (VBC, MDE) total and classification band can move with
it. A scoring engine must **re-evaluate every dependent code whenever any input changes**, and a
reviewer can trace exactly *why* a code is NA back to the input that gated it.

A code that is not scored carries a coded result instead of a score, and counts 0: **NA** (not
applicable: not relevant to the variant and the MDE's mechanism), **ND** (no data: none is
available now, though some could arise) or **NE** (not evaluated: the curator did not search). See
[evidence lines](../../foundations/evidence/evidence-lines.md#results-scored-nd-na-ne-not-selected).

## The (VBC, MDE) total → classification

The observational **`HOD`** roll-up (`POP + CLN + LOC`) and the applied **`PFD`** parent total
(the take-higher result for missense) sum to the **(VBC, MDE) total**, which the `SVCV4`
Statement **bands** into the classification. The posterior is the Bayesian probability of
pathogenicity:

| (VBC, MDE) total | posterior | Classification |
|---|---|---|
| **≥ +10.0** | > 99% | **Pathogenic (P)** |
| **+6.0 … < +10.0** | 90–99% | **Likely Pathogenic (LP)** |
| ≥ +4.0 … < +6.0 | 66–90% | VUS-high |
| ≥ +2.0 … < +4.0 | 34–66% | VUS-mid |
| > −1.0 … < +2.0 | 10–34% | VUS-low |
| > −4.0 … ≤ −1.0 | 1–10% | **Likely Benign (LB)** |
| **≤ −4.0** | < 1% | **Benign (B)** |

This is where the ripples cash out: the `POP_FRQ` gate, `CLN_CCS` exclusivity, a
non-segregation, or the `MIS`/`SPL` take-higher can each move the total across a band boundary.
It is also why the `LOC` cap (`+4.0`) sits **below** the LP threshold (`+6.0`): locus evidence
alone can never reach LP — some variant-specific (`PFD` or `CLN`) evidence is always required
(SM 5).
