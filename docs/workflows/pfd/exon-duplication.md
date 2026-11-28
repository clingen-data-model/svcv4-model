# Single/Multi-Exon Duplication/Gain variants (`NUL_` / `CDS_`)

**Single- or multi-exon duplication/gain variants** begin and end within a single gene
(the sequence ontology calls these "transcript amplification"); a whole-gene duplication is
also assessed here. SVCv4 (Supplementary Material 14) carries a decision axis the other LoF
workflows do not: whether the variant is **molecularly proven to be a tandem duplication**
("duplication") or is an **unproven copy-number gain** ("gain"). Only ~80% of subgenic gains
are actually tandem, which sits in the VUS-High posterior range, so gains accrue fewer
points than proven tandem duplications.

One question splits every subgenic VBC, tandem or gain: **are both breakpoints inside the
start and end points of the CDS?** If so, the VBC follows a table path split on NMD; if not,
it goes to the **green** path, which has no table and is scored by an experienced analyst.
The table paths run the shared pipeline: **PRD** (predictive) → **FXN** (functional, SM 20;
not considered on the gain paths) → **INF** (informative, SM 19) → the capped parent total.
Modeled as one `ExonDuplicationAssessment` (`prediction_outcome` = `ExonDuplicationOutcome`).

!!! note "Modeled here — inputs captured"

    Both models (`ExonDuplicationAssessment`, `ExonDuplicationPredictiveEvidence`) capture
    the analyst's inputs. `exon_duplication_outcome` derives the path from the predictive
    inputs, and `reference_score_exon_duplication` (non-authoritative) scores it.

## Decision tree

Each terminal node is tinted its SM 14 color-path. (Diagram derived from the SM 14 flow
logic; not the source figure.)

```mermaid
flowchart TD
    START([Duplication / gain VBC]) --> D1{Involves more<br/>than one gene?}
    D1 -->|Yes| CNV[/CNV standards<br/>out of scope/]:::escape
    D1 -->|No or unknown| NC{Non-coding<br/>gene?}
    NC -->|Yes| REG[/Regulatory & non-coding<br/>REG_ / NCG_/]:::escape
    NC -->|No| SEX{Within a<br/>single exon?}
    SEX -->|Yes| INDEL[/In-Frame InDel · SM 10<br/>out of scope/]:::escape
    SEX -->|No| D2{Whole gene?}
    D2 -->|Yes| WG[WHOLE_GENE<br/>CDS_ · PRD 0.0 or −1..−4]:::na
    D2 -->|No — subgenic| D3{Molecularly<br/>proven tandem?}
    D3 -->|Yes · tandem| D4{Both breakpoints<br/>inside the CDS?}
    D3 -->|No · gain| D5{Both breakpoints<br/>inside the CDS?}
    D4 -->|No| GRN[BREAKPOINT_OUTSIDE_CDS<br/>green · expert-assigned]:::green
    D5 -->|No| GRN
    D4 -->|Yes| D6{NMD predicted?}
    D6 -->|Yes| YEL[TANDEM_NMD<br/>yellow · NUL_ · PRD +6.0]:::yellow
    D6 -->|No| UO[TANDEM_NO_NMD<br/>upper orange · CDS_ · PRD 0..+3]:::orange
    D5 -->|Yes| D7{NMD predicted?}
    D7 -->|Yes| BLU[GAIN_NMD<br/>blue · NUL_ · PRD +4.0 · FXN NA]:::blue
    D7 -->|No| VIO[GAIN_NO_NMD<br/>violet · CDS_ · PRD 0..+2 · FXN NA]:::violet

    classDef escape fill:#eef0f5,stroke:#c2c7d6,color:#4a4f60,font-style:italic;
    classDef na fill:#b7bccb,stroke:#9aa0b4,color:#20232e;
    classDef yellow fill:#f4cf5a,stroke:#d8ad2f,color:#3a3005;
    classDef orange fill:#ef9d4a,stroke:#cf7f2c,color:#3a2405;
    classDef blue fill:#5b8def,stroke:#3f6fd0,color:#08122e;
    classDef violet fill:#9b6bd6,stroke:#7d4dbd,color:#faf7ff;
    classDef green fill:#58b368,stroke:#3d9a4d,color:#08240f;
```

## Branches

| Branch (`prediction_outcome`) | Tandem? | Parent | PRD initial | FXN | Parent total |
|---|---|---|---|---|---|
| `TANDEM_NMD` (yellow) | proven | `NUL_` | `+6.0` | SM 20 | `−8.0 to +10.0` |
| `TANDEM_NO_NMD` (upper orange) | proven | `CDS_` | `0.0 to +3.0` | SM 20 | `−8.0 to +10.0` |
| `GAIN_NMD` (blue) | not proven | `NUL_` | `+4.0` | `NA` | `−1.0 to +6.0` |
| `GAIN_NO_NMD` (violet) | not proven | `CDS_` | `0.0 to +2.0` | `NA` | `−1.0 to +6.0` |
| `BREAKPOINT_OUTSIDE_CDS` (green; lower orange routes here) | either | analyst's | expert-assigned | expert-assigned | expert-assigned |
| `WHOLE_GENE` | — | `CDS_` | `0.0`, or `−1.0 to −4.0` | SM 20 | `−8.0 to +10.0` |

The `whole_gene`, `molecularly_tandem`, `both_breakpoints_inside_cds` and `nmd_predicted`
predictive fields record the decision-tree axes. When `prediction_outcome` is not captured,
`exon_duplication_outcome` derives it from them.

## Predictive (`*_PRD_`)

**Both breakpoints inside the CDS, tandem-proven:** the **yellow** branch (NMD predicted)
awards a fixed **+6.0**. The **upper-orange** branch (no NMD → in-frame elongated protein)
reads **0.0 to +3.0**: >50% of the protein duplicated, or an experimentally implicated
critical domain disrupted → `+3.0`; >25% or a portion of such a domain → `+2.0`; >10% or a
region with some evidence → `+1.0`; <10% or unknown role → `0.0`. Both then apply the SM 18
mechanism/exon matrix.

**Both breakpoints inside the CDS, unproven gain:** the **blue** branch (NMD predicted)
awards a fixed **+4.0**, lower than the tandem `+6.0` for the ~80% tandem uncertainty. The
**violet** branch (no NMD) reads **0.0 to +2.0**: >50% or a critical domain → `+2.0`; >25%
or a portion → `+1.0`; >10% or some evidence → `0.0`; <10% or unknown → `0.0`. Both then
apply the SM 18 matrix.

**At least one breakpoint outside the CDS (green):** SM 14 gives no flow diagram or table.
An experienced analyst applies the principles of the other workflows and records the codes
and points in `expert_assigned` (`ExpertAssignedCode`: `code`, `points`, `rationale`). The
codes available are `CDS_PRD`, `NUL_PRD` or `SPL_PRD` (predictive), `SPL_SPA` (splice
assays), `NUL_FXN` / `CDS_FXN`, and `CDS_INF` / `NUL_INF`; individuals with the same
breakpoints are captured as Cases under `CLN_AFF`, `CLN_UAF` or `CLN_DNV`. SM 14 asks the
analyst to err toward zero, but there is **no 0.0 ceiling**: pathogenic points are possible.
The parent code is the captured `parent_code`, or the one family the assigned codes share.
A tandem duplication with a breakpoint outside the CDS (the lower-orange node) keeps a full
uninterrupted copy of the gene and also goes to this path.

**Whole-gene duplication:** scored, using dosage evidence such as the ClinGen Dosage map
(`triplosensitivity`):

- no evidence of triplosensitivity → `CDS_PRD 0.0`;
- evidence the gene is **not** triplosensitive → `CDS_PRD −1.0 to −4.0`, assigned by the
  analyst in `initial_points` (the reference scorer holds the value in that range);
- a known triplosensitive gene (e.g. PMP22, PLP1) → individual expert evaluation, recorded in
  `expert_assigned`.

FXN comes through `CDS_FXN` and INF through `CDS_INF`.

## Functional (`*_FXN_`) and informative (`*_INF_`)

On the **tandem** table paths (yellow, upper orange) and the whole gene, `FXN` reuses the
generic [Functional Assays](index.md#functional-assays-modeled-inputs) module
(`FunctionalAssayEvidence`, `−8.0 to +8.0`). On the **gain** table paths (blue, violet)
functional data are **not considered** — coded `*_FXN_NA` — because these genomic
consequences are unique per occurrence and rarely assayed.

`INF` reuses the generic [Informative Variants](index.md#informative-variants-modeled-inputs)
module (`InformativeVariantsEvidence`, SM 19): variants duplicating a similar region
(breakpoints need not match). For pathogenicity a P/LP informative variant's effect should
be same-or-less-damaging than the VBC (and ≤ VBC ORF size); for benignity a B/LB variant's
effect should be same-or-more-damaging — +2.0 first P / +1.0 first LP / +1.0 each additional
distinct variant. The tandem paths code `INF −8.0 to +8.0`; the blue/violet gain paths code
`INF −8.0 to +6.0`.

## Held combined value and the parent total

On the tandem branches that award functional points, the model records **both** the
separate coded values and the one held `PRD + FXN` combined value (`prd_fxn_combined`, no
distinct code) — capped `−8.0 to +10.0` (yellow `NUL_`) or `−8.0 to +9.0` (upper-orange
`CDS_`).

The parent total (`parent_total`) is coded `NUL_ −8.0 to +10.0` (yellow), `CDS_ −8.0 to
+10.0` (upper orange, whole gene), `NUL_ −1.0 to +6.0` (blue) or `CDS_ −1.0 to +6.0`
(violet). SM 14 states no caps for the expert paths or the whole gene; the reference scorer
holds them in the generic `−8.0 to +10.0` parent range.

**Open questions.** What caps apply on the green path and to a whole-gene duplication; how
the `−1.0 to −4.0` grading is done; whether one VBC may carry codes from two families on the
green path (e.g. `SPL_SPA` with `CDS_PRD`); and whether "inside the CDS" is measured in
genomic coordinates (so a breakpoint in intron 1 upstream of the start codon is outside).

## Out of scope

Three situations are handled elsewhere and are **not** scored here: **multi-gene
duplications** (→ the CNV standards, PMID 31690835), **duplications in non-coding genes**
(→ the [Regulatory & Non-coding](regulatory-noncoding.md) workflow), and **duplications
beginning and ending within a single exon** (→ [In-Frame InDel](inframe-indel.md) SM 10).
Gain-of-function effects are not addressed.
