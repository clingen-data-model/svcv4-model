# Single/Multi-Exon Duplication/Gain variants (`NUL_` / `CDS_`)

**Single- or multi-exon duplication/gain variants** begin and end within a single gene
(the sequence ontology calls these "transcript amplification"), with some branches also
covering variants that extend beyond one end of the gene. SVCv4 (Supplementary
Material 14) carries a decision axis the other LoF workflows do not: whether the variant
is **molecularly proven to be a tandem duplication** ("duplication") or is an **unproven
copy-number gain** ("gain"). Only ~80% of subgenic gains are actually tandem, which sits
in the VUS-High posterior range — so gains accrue fewer points than proven tandem
duplications. Tandem and gain alike then split on whether **both breakpoints of the VBC lie
inside the start and end points of the CDS**. If they do, NMD-predicted routes the VBC to a
`NUL_` or `CDS_` parent code through the shared pipeline: **PRD** (predictive) → **FXN**
(functional, SM 20; not considered on the gain paths) → **INF** (informative, SM 19) → the
capped parent total. If a breakpoint lies outside the CDS, the VBC goes to the green path,
which has no table: the analyst assigns codes and points. Modeled as one
`ExonDuplicationAssessment` (`prediction_outcome` = `ExonDuplicationOutcome`); each step is
**documented, not computed**.

!!! note "Modeled here — inputs captured"

    Both models (`ExonDuplicationAssessment`, `ExonDuplicationPredictiveEvidence`) capture
    the analyst's inputs; the scoring is documented, not computed.

## Decision tree

The branch is selected by a decision tree over three axes — molecularly proven tandem vs
an unproven gain, whether both breakpoints lie inside the CDS, and NMD-predicted. Each
terminal node is tinted its SM 14 color-path. (Diagram derived from the SM 14 flow logic;
not the source figure.)

```mermaid
flowchart TD
    START([Duplication / gain VBC]) --> D1{Involves more<br/>than one gene?}
    D1 -->|Yes| CNV[/CNV recommendations<br/>out of scope/]:::escape
    D1 -->|No or unknown| SEX{Within a<br/>single exon?}
    SEX -->|Yes| INDEL[/In-Frame InDel · SM 10<br/>out of scope/]:::escape
    SEX -->|No| D2{Whole gene?}
    D2 -->|Yes| WGN{Triplosensitivity?}
    WGN -->|Shown not to be| WGNOT[WHOLE_GENE<br/>CDS_ · PRD −1.0 to −4.0]
    WGN -->|Known| WGEXP[WHOLE_GENE<br/>CDS_ · expert]
    WGN -->|No evidence| WGNA[WHOLE_GENE<br/>CDS_ · NA, open]:::na
    D2 -->|No — subgenic| D3{Molecularly<br/>proven tandem?}
    D3 -->|Yes · tandem| D4{Both breakpoints<br/>inside the CDS?}
    D3 -->|No · gain| D5{Both breakpoints<br/>inside the CDS?}
    D4 -->|No · lower orange| GRN[BREAKPOINT_OUTSIDE_CDS<br/>green · analyst-assigned codes]:::green
    D4 -->|Yes| D6{NMD predicted?}
    D6 -->|Yes| YEL[TANDEM_NMD<br/>yellow · NUL_ · PRD +6.0]:::yellow
    D6 -->|No| UO[TANDEM_NO_NMD<br/>upper orange · CDS_ · PRD 0..+3]:::orange
    D5 -->|No| GRN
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
| `BREAKPOINT_OUTSIDE_CDS` (green; lower orange goes here) | either | analyst | analyst-assigned | analyst-assigned | not stated |
| `WHOLE_GENE` | — | `CDS_` | not triplosensitive: `−1.0 to −4.0` (analyst); known triplosensitive: expert; no evidence: `NA` (open) | not stated | not stated |

The parent code reuses `PfdParentCode` (`NUL` / `CDS`). The `molecularly_tandem`,
`nmd_predicted`, and `both_breakpoints_in_cds` predictive fields record the three
decision-tree axes that select the branch; on the PFD line they are the gates
`molecularlyTandem`, `nmdPredicted` and `bothBreakpointsInCds`.

## Predictive (`*_PRD_`)

**Tandem-proven, both breakpoints in the CDS:** the **yellow** branch (NMD predicted)
awards a fixed **+6.0**; the **upper-orange** branch (no NMD → in-frame elongated protein)
reads **0.0 to +3.0** from the fraction of ORF duplicated (>50% → `+3.0`; <10% → `0.0`) or,
alternatively, the criticality of the duplicated amino acids (an entire proven
disease-relevant domain → `+3.0`). Both then apply the SM 18 mechanism/exon matrix.

**Not-tandem "gain", both breakpoints in the CDS:** the **blue** branch (NMD predicted)
awards a fixed **+4.0** — lower than the tandem `+6.0` for the ~80% tandem uncertainty; the
**violet** branch (no NMD) reads **0.0 to +2.0** from predicted protein disruption (>50% or
an entire experimentally-implicated critical domain → `+2.0`; <10% or unknown role → `0.0`;
low analyst confidence → `0.0`). Both then apply the SM 18 matrix.

**A breakpoint outside the CDS (green; the tandem lower-orange path goes here too):** each end
may be exonic or intronic, or reach into a UTR or regulatory element, so SM 14 gives **no
table**. An experienced analyst assigns predictive evidence as `CDS_PRD`, `NUL_PRD` or
`SPL_PRD` (by whether a protein is made, NMD or non-stop decay is predicted, or splicing is
affected), splice data as `SPL_SPA`, other functional data as `NUL_FXN` or `CDS_FXN`, and
informative variants as `NUL_INF` or `CDS_INF`, erring toward zero on both sides. The model
records these as `expert_assigned` codes; because `SPL` codes may be used here, the route map
lets an exon duplication reach `SPL` when `bothBreakpointsInCds` is false.

**Whole-gene duplication:** recorded as `WHOLE_GENE`. SM 14 says both that it is coded
`CDS_PRD_NA` and that it scores `CDS_PRD_0.0` with no evidence of triplosensitivity, `−1.0`
to `−4.0` (by the analyst) with evidence the gene is not triplosensitive, and is left to an
expert for a known triplosensitive gene. Which applies with no evidence is open with the
authors; the `CDS_PRD_INIT` path table holds the `−1.0` to `−4.0` and expert rows. The
`triplosensitivity` field records which case applies; the reference scorer keeps `CDS_NA` when
there is no evidence either way.

## Functional (`*_FXN_`) and informative (`*_INF_`)

On the **tandem** table paths (yellow, upper orange) `FXN` reuses the generic
[Functional Assays](../../reference/rules/pfd.md#functional-assays-sm-20) module
(`FunctionalAssayEvidence`, `−8.0 to +8.0`) — the assay must confirm the *predicted*
consequence (transcript/protein loss for NMD; protein elongation for the in-frame paths),
not a truncated-protein effect. On the **gain** table paths (blue, violet) functional data
are **not considered** — coded `*_FXN_NA` — because these genomic consequences are unique
per occurrence and rarely assayed.

`INF` reuses the generic [Informative Variants](../../reference/rules/pfd.md#informative-variants-sm-19)
module (`InformativeVariantsEvidence`, SM 19): variants duplicating a similar region
(breakpoints need not match). For pathogenicity a P/LP informative variant's effect should
be same-or-less-damaging than the VBC (and ≤ VBC ORF size); for benignity a B/LB variant's
effect should be same-or-more-damaging — +2.0 first P / +1.0 first LP / +1.0 each additional
distinct variant. The tandem paths code `INF −8.0 to +8.0`; the blue/violet gain paths code
`INF −8.0 to +6.0`. On the **green** path the analyst scores informative variants as
`NUL_INF` or `CDS_INF`; individuals with the same breakpoints as the VBC count as case
evidence (`CLN_AFF`, `CLN_UAF`, `CLN_DNV`), not as informative variants.

## Held combined value and the parent total

On the two tandem branches that award functional points, the model records **both** the
separate coded values and the one held `PRD + FXN` combined value (`prd_fxn_combined`, no
distinct code) — capped `−8.0 to +10.0` (yellow `NUL_`) or `−8.0 to +9.0` (upper-orange
`CDS_`).

The parent total (`parent_total`) is coded `NUL_ −8.0 to +10.0` (yellow), `CDS_ −8.0 to
+10.0` (upper orange), `NUL_ −1.0 to +6.0` (blue), or `CDS_ −1.0 to +6.0` (violet). SM 14
states no cap for the green path; the analyst sums the assigned codes, and the reference
scorer holds the sum in the generic `−8.0 to +10.0`. The whole-gene NA outcome is coded `CDS_NA` (with `CDS_PRD_NA`,
`CDS_FXN_NA`, `CDS_INF_NA`) to document that the recommendations were evaluated and found
not applicable.

## Out of scope

Two situations are handled elsewhere and are **not** scored here: **multi-gene
duplications** (→ the CNV recommendations, PMID 31690835) and **duplications beginning and
ending within a single exon** (→ [In-Frame InDel](inframe-indel.md) SM 10). Few genes have
curated triplosensitivity, so most **whole-gene duplications** score little or nothing here
(see above). Gain-of-function
effects are not addressed. Analytic validity matters: laboratories should calibrate their
platform's positive predictive value for detecting a gain and adjust the recommended points
downward (toward 0.0) when PPV is low or orthogonal confirmation is absent.
