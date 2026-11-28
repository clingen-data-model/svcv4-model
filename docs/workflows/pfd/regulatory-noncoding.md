# Regulatory and Non-coding RNA Gene variants (`REG_` / `NCG_`)

SVCv4 (Supplementary Material 17) scores three groups of variants that the coding workflows
do not reach:

- variants in a **promoter** (of a coding or a non-coding RNA gene) or in the **5′ or 3′ UTR**
  of a protein-coding gene;
- variants in a **distal cis-regulatory element** (CRE): an enhancer, repressor or insulator;
- variants inside a **non-coding RNA gene** (lncRNA, snRNA, miRNA and so on).

It covers SNVs, small indels, deletions and duplications of one or more non-coding exons,
and whole-gene deletions of ncRNA genes. It adds two parent codes: **`REG_`** for a change to
the regulation or expression of a gene, and **`NCG_`** for a change inside a non-coding RNA
gene.

The prior probability that such a variant is pathogenic is low. SM 17 expects most of them
**not to exceed VUS-Low**. That is guidance, not a cap: the reference scorer adds a note
when a `REG_` or `NCG_` total reaches VUS-Mid or higher, and does not clamp it. No in-silico
tool is calibrated for these variants, so in-silico evidence earns **at most +1.0 and is
never negative** for `REG_`, and earns **nothing** for `NCG_`.

!!! note "Modeled here — inputs captured, reference scorer"

    `RegulatoryNoncodingAssessment` captures the inputs for all four scored paths, and
    `reference_score_regulatory_noncoding` (non-authoritative) scores them. CSpec is
    authoritative.

## Decision tree

Each terminal node is tinted its SM 17 color path. (Diagram derived from the SM 17 flow
logic; not the source figure.)

```mermaid
flowchart TD
    START([Non-coding / regulatory VBC]) --> NCG{In a non-coding<br/>RNA gene?}
    NCG -->|Yes| MG{Deletion involves<br/>more than one gene?}
    MG -->|Yes| CNV[/CNV standards<br/>out of scope/]:::escape
    MG -->|No| WG{Whole-gene<br/>deletion?}
    WG -->|Yes| YEL[NCRNA_WHOLE_GENE<br/>yellow · NUL_ · PRD +10.0]:::yellow
    WG -->|No| NSPL{Predicted to<br/>alter splicing?}
    NSPL -->|Yes| SPL[/Canonical Splice · Intronic<br/>no-frameshift path · SPL_/]:::escape
    NSPL -->|No| ORA[NCRNA_OTHER<br/>orange · NCG_ · PRD 0..+2]:::orange
    NCG -->|No| COD{Includes coding<br/>sequence?}
    COD -->|Yes| BOTH[/Coding workflow too<br/>keep the higher/]:::escape
    COD -->|No| USPL{UTR intron or exon,<br/>affects splicing?}
    USPL -->|Yes| SPL
    USPL -->|No| PROX{Promoter<br/>or UTR?}
    PROX -->|Yes| VIO[PROXIMAL_REGULATORY<br/>violet · REG_ · PRD 0..+6]:::violet
    PROX -->|No · distal CRE| GRN[DISTAL_CRE<br/>green · REG_ · expert, gated]:::green
    BOTH -.-> PROX

    classDef escape fill:#eef0f5,stroke:#c2c7d6,color:#4a4f60,font-style:italic;
    classDef yellow fill:#f4cf5a,stroke:#d8ad2f,color:#3a3005;
    classDef orange fill:#ef9d4a,stroke:#cf7f2c,color:#3a2405;
    classDef violet fill:#9b6bd6,stroke:#7d4dbd,color:#faf7ff;
    classDef green fill:#58b368,stroke:#3d9a4d,color:#08240f;
```

## Paths

| Path (`prediction_outcome`) | Parent | PRD | FXN | PRD + FXN cap | INF cap | Parent total |
|---|---|---|---|---|---|---|
| `PROXIMAL_REGULATORY` (violet) | `REG_` | `0.0 to +6.0` | `−8.0 to +8.0` | `−8.0 to +9.0` | `±8.0` | `−8.0 to +10.0` |
| `DISTAL_CRE` (green) | `REG_` | expert, `0.0 to +6.0` | `−8.0 to +8.0` | `−8.0 to +9.0` | `±8.0` | `−8.0 to +10.0` |
| `NCRNA_WHOLE_GENE` (yellow) | `NUL_` | `+10.0` × mechanism | `−8.0 to +8.0` | `−8.0 to +10.0` | `±8.0` | `−8.0 to +10.0` |
| `NCRNA_OTHER` (orange) | `NCG_` | `0.0 to +2.0` | `−8.0 to +8.0` | `−8.0 to +9.0` | `±3.0` | `−8.0 to +10.0` |

**Not scored here.** A deletion of more than one gene follows the CNV standards. A
splice-affecting variant in a UTR intron, a UTR exon or an ncRNA gene goes to the
[Canonical Splice](canonical-splice.md) or [Intronic & Synonymous](intronic-synonymous.md)
workflow; for an ncRNA gene, the path where the predicted exon skipping or cryptic site use
does not shift the reading frame.

**Coding overlap.** A VBC that also includes coding sequence (e.g. a deletion of a UTR exon
and the coding part of the first exon, or of the 5′ UTR and the start codon) is scored on
the coding workflow ([Exon Deletion](exon-deletion.md), [Start Lost](start-lost.md) or
[Stop Lost](stop-lost.md)) **and** on the violet path, and the higher result is kept.
`reference_keep_higher_pathogenicity` makes that comparison; a tie keeps the coding path.

## Promoter and UTR (violet, `REG_PRD`)

The initial points come from an ordered table, read **top to bottom; the first row that
applies scores** (`regulatory_criteria`, any order):

| Criterion (`RegulatoryImpactCriterion`) | Initial points |
|---|---|
| Removes or alters the TSS and extends at least 500 bp upstream (`TSS_AND_500BP_UPSTREAM`) | `+6.0` |
| Removes or alters part of the promoter, or an entire UTR or element experimentally implicated in the molecular mechanism (`PARTIAL_PROMOTER_UTR_OR_ELEMENT`) | `+4.0` |
| Removes or alters an experimentally confirmed critical motif, e.g. a polyadenylation signal or TF-binding motif (`CRITICAL_MOTIF`) | `+2.0` |
| Creates an upstream AUG in the 5′ UTR (`UPSTREAM_AUG_CREATED`) | `+2.0` |
| A predictive tool suggests a damaging impact (`PREDICTED_DAMAGING`) | `+1.0` |
| No predicted or a benign impact, or no prediction available | `0.0` |

The TSS is the most 5′ position of the MANE Select transcript. The promoter is an
experimentally defined region in a relevant tissue, else an ENCODE promoter element that
overlaps the TSS, else 500 bp upstream to 200 bp downstream of the TSS.

The points then pass through a **mechanism × region-relevance matrix**, applied to positive
points only. Region relevance asks whether the promoter or UTR exon holding the VBC is
relevant to All / Most / Few disease-relevant transcripts (recorded in
`mechanism_exon_relevance.exon_relevance`). The mechanism must be **consistent with the
direction of effect**: reduced expression is scored against a loss-of-function mechanism.
When `mechanism_consistent_with_effect` is False the mechanism column is 0%. The cells are
the product of the two axes (All 100 / 50 / 25 / 0%; Most 50 / 25 / 12.5 / 0%; Few 0%),
giving `REG_PRD 0.0 to +6.0`.

`REG_FXN` uses the generic [Functional Assays](index.md#functional-assays-modeled-inputs)
module: no data → `REG_FXN_ND`; an assay that cannot measure the disease mechanism or the
VBC's molecular consequence → `REG_FXN_NA`. A partial effect earns reduced or no points
unless a P/LP variant shows a similar or lesser effect in an equivalent assay. The held
`REG_PRD + REG_FXN` value is capped **`−8.0 to +9.0`**.

`REG_INF` counts P/LP variants in the same binding site or motif with the same mechanism and
the same or a less severe downstream effect: +2.0 first P / +1.0 first LP / +1.0 each further
distinct variant; B/LB variants with the same or a more severe effect −2.0 / −1.0 / −1.0;
VUS 0.0; cap `±8.0`. The parent `REG_` is capped `−8.0 to +10.0`.

## Distal CRE (green)

There is no general definition of a distal CRE, so the path is expert-judged and gated. Both
must hold, or the path is not applicable:

- the CRE has a well-established or experimentally validated link to the target gene
  (`cre_gene_link_validated`);
- the gene–disease validity for the MDE is Definitive, Strong or Moderate.

When both hold, the expert adapts the violet-path concepts (e.g. initial points for deleting
a whole CRE, or an experimentally confirmed critical motif) and records `initial_points`;
FXN and INF follow the violet path.

## Whole-gene ncRNA deletion (yellow, `NUL_`)

A deletion of the whole ncRNA gene (it may extend past the TSS or TES, as long as it does not
reach a neighbouring gene) reuses the [Exon Deletion](exon-deletion.md) whole-gene path
unchanged: `NUL_PRD` `+10.0` × the mechanism only (the exon-relevance axis is removed),
mechanism loss-of-function. FXN must confirm complete loss of the gene; PRD + FXN cap
`−8.0 to +10.0`. Subgenic P/LP deletions count toward pathogenicity in `NUL_INF`; subgenic
B/LB deletions do not count toward benignity.

## Other ncRNA-gene variants (orange, `NCG_PRD`)

| Criterion (`ncrna_critical_region_implicated`) | Initial points |
|---|---|
| Removes or alters a critical motif, structure or region experimentally implicated in the molecular mechanism (True) | `+2.0` |
| The role of the region is unknown or uncertain (False) | `0.0` |

There is no in-silico option. The mechanism × exon-relevance matrix applies as above, giving
`NCG_PRD 0.0 to +2.0`. `NCG_FXN` follows `REG_FXN`; the held `NCG_PRD + NCG_FXN` is capped
**`−8.0 to +9.0`**. `NCG_INF` counts P/LP variants with an equivalent or lesser impact on the
non-coding gene, but not merely because they share the critical region already used for PRD:
same schedule as `REG_INF`, cap **`±3.0`**. The parent `NCG_` is capped `−8.0 to +10.0`.

## Codes

`REG`, `REG_PRD`, `REG_FXN`, `REG_INF`, `NCG`, `NCG_PRD`, `NCG_FXN` and `NCG_INF` are SM 17
codes. The model adds six provisional nodes to the ruleset tree: `REG_PRD_FXN` and
`NCG_PRD_FXN` (the combination caps), `REG_PRD_INIT` and `NCG_PRD_INIT` (the ordered
initial-points tables) and `REG_PRD_EXON_REL` and `NCG_PRD_EXON_REL` (the matrix). The
router sends `PROMOTER`, `UTR` and `DISTAL_CRE` to `REG`, and `NONCODING_RNA_GENE` to `NCG`,
or to `NUL` for a whole-gene deletion.

## Open questions

- **PRD + FXN cap.** The figures give `+9.0` for both `REG_` and `NCG_`; the text gives
  `+10.0` in one place for each. The reference scorer uses `+9.0`.
- Whether `NUL_` ("absent protein") is the right label for a whole-gene deletion of a gene
  that makes no protein.
- How an expert grades the distal-CRE initial points, and whether they are capped at the
  violet `+6.0` (the reference scorer caps them there).
- How the violet path's region relevance is counted when alternative TSSs exist.
