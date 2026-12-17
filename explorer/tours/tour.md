# Guided tour

This tour follows one practice variant, HNF4A NM_175914.5:c.421del
(p.Arg141AspfsTer29), from its classification down to the records the evidence
came from. Each section is one rung: the `Statement`, the two top lines, the
family lines, the leaf and cell lines, the data items, and the records. Each
shows a small excerpt of the bundle, in **Compact** and **JSON** tabs, with the
lines beneath it cut short. The
[variant page](../examples/practice-variant-set/v4-hnf4a.md) has every line in
full.

## 1. The classification

The bundle's `classification` section holds one `Statement`. Its Proposition
asks whether the variant is causal for monogenic diabetes (`MONDO:0015967`),
with HNF4A as the gene, autosomal dominant inheritance, moderate penetrance
and `NM_175914.5` as the transcript; most of these are JSON Pointers into the
`variants` and `concepts` sections. The answer is in `direction`, `score` and
`classification`: the evidence supports the Proposition, with a score of +15.0
and the class Pathogenic. `specifiedBy` names the root code, `svcv4:SVCV4:4.0`.

{{ window: v4-hnf4a #/classification/svcv4.classification:PVS-v4-HNF4A }}

- Code: [`SVCV4`](codes/SVCV4.md)
- Foundations: [Statement](../foundations/evidence/statement.md) ·
  [Proposition](../foundations/classified/proposition.md)

## 2. HOD and PFD

The `Statement`'s `hasEvidenceLines` holds two lines. `HOD`, human
observational data, scores +5.0. `PFD`, predictive and functional data, scores
+10.0. Their sum is the `Statement`'s score.

The `PFD` line carries one data item of its own, `variantConsequence`. It
records what the variant does to the MANE Select transcript: a deletion in the
coding sequence that does not preserve the frame, with the entry workflow
`frameshift`. That routes the variant to one family, `NUL`, shown as the stub
beneath it.

{{ window: v4-hnf4a #/classification/svcv4.classification:PVS-v4-HNF4A/hasEvidenceLines/1 }}

- Codes: [`HOD`](codes/HOD.md) · [`PFD`](codes/PFD.md)
- Pathway: [Frameshift variants](pathways/frameshift.md)
- Data item: [`variantConsequence`](blocks/data-items/variantConsequence.md)

## 3. Family lines

Under `HOD` sit the three families. [`POP`](codes/POP.md) scores 0.0,
[`CLN`](codes/CLN.md) +1.0 and [`LOC`](codes/LOC.md) +4.0. Each holds the lines
for its codes: `POP_FRQ` under `POP`, `CLN_AFF` under `CLN`, and `LOC_PHE` and
`LOC_SEG` under `LOC`.

Under `PFD` sits [`NUL`](codes/NUL.md), a null variant: the protein is lost.
It is the only family, and `PFD`'s `evidenceOutcome` names it, coded in
`SVCv4`: `PFD` selected `NUL`, so the `PFD` score is the `NUL` score. `NUL`
holds two lines: `NUL_PRD_FXN` (+6.0), which combines the prediction line
`NUL_PRD` and the functional line `NUL_FXN`, and `NUL_INF` (+4.0), the
informative variants.

{{ window: v4-hnf4a #/classification/svcv4.classification:PVS-v4-HNF4A/hasEvidenceLines/1/hasEvidenceItems/1 }}

`NUL_FXN` has no score. Its `evidenceOutcome` is coded `ND`: no functional
data was found. See
[Results: scored, ND, NA, NE, not selected](../foundations/evidence/evidence-lines.md#results-scored-nd-na-ne-not-selected).

- Codes: [`NUL_PRD_FXN`](codes/NUL_PRD_FXN.md) · [`NUL_PRD`](codes/NUL_PRD.md) ·
  [`NUL_FXN`](codes/NUL_FXN.md) · [`NUL_INF`](codes/NUL_INF.md)
- Rules as documented: [`POP`](../reference/rules/pop.md) · [`CLN`](../reference/rules/cln.md) ·
  [`LOC`](../reference/rules/loc.md) · [`PFD`](../reference/rules/pfd.md)

## 4. Leaf and cell lines

A leaf line holds the data items its rule reads. Some leaf codes have cells
beneath them, and then the leaf holds cell lines and the cells hold the data
items. This bundle has both kinds:

| Leaf | Cell | Score |
|---|---|---|
| [`POP_FRQ`](codes/POP_FRQ.md) | | 0.0 |
| [`CLN_AFF`](codes/CLN_AFF.md) | [`CLN_AFF_MONO_SPEC_EXCL`](codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_EXCL) | +1.0 |
| [`LOC_PHE`](codes/LOC_PHE.md) | | +1.0 |
| [`LOC_SEG`](codes/LOC_SEG.md) | [`LOC_SEG_AD_AFF_HET`](codes/LOC_SEG.md#LOC_SEG_AD_AFF_HET) | +3.0 |
| [`NUL_PRD_INIT`](codes/NUL_PRD_INIT.md) | | +6.0 |
| [`PRD_MECH_EXON_REL`](codes/PRD_MECH_EXON_REL.md) | | multiplier 1.0 |
| [`NUL_INF`](codes/NUL_INF.md) | [`NUL_INF_PLP`](codes/NUL_INF.md#NUL_INF_PLP) | +4.0 |

The `CLN_AFF` cell counts the proband once: a monoallelic case with a
specific phenotype and other causes excluded. A cell has its own method id,
`svcv4:CLN_AFF_MONO_SPEC_EXCL:4.0`, and is a row on its leaf's code page.

{{ window: v4-hnf4a #/classification/svcv4.classification:PVS-v4-HNF4A/hasEvidenceLines/0/hasEvidenceItems/1/hasEvidenceItems/0/hasEvidenceItems/0 }}

The `LOC_SEG` cell holds three `segregationObservation`s, one per affected
heterozygous relative. The `NUL_INF_PLP` cell holds three
`informativeVariant`s, one per pathogenic variant upstream of the VBC in
exon 4.

- Foundations: [Combining lines and leaf lines](../foundations/evidence/evidence-lines.md#combining-lines-and-leaf-lines)

## 5. Data items

A data item is the curated value a rule reads. `POP_FRQ` reads two. The
`alleleFrequency` item records that gnomAD has no copies of the variant
(`alleleCount` 0, `faf` 0.0). The `daft` item records the DAFT, 4e-05, and
the calculator inputs it came from: prevalence, penetrance, and locus and
allelic heterogeneity.

{{ window: v4-hnf4a #/classification/svcv4.classification:PVS-v4-HNF4A/hasEvidenceLines/0/hasEvidenceItems/0/hasEvidenceItems/0/hasEvidenceItems/1 }}

Each data item lists its `sourceRecords`, pointers into the `evidence` section.
Some point further. The `affectedCaseObservation` names the proband's record
in `case`, and holds the judgments made against this variant and disease:
phenotype specificity, testing extent, and zygosity. Each
`segregationObservation` names its relative by a pointer into that record's
`members`, such as `#/evidence/svcv4.record:PVS-v4-HNF4A.proband-1/members/0`.

- Data items: [`alleleFrequency`](blocks/data-items/alleleFrequency.md) ·
  [`daft`](blocks/data-items/daft.md) ·
  [`affectedCaseObservation`](blocks/data-items/affectedCaseObservation.md) ·
  [`segregationObservation`](blocks/data-items/segregationObservation.md) ·
  [`informativeVariant`](blocks/data-items/informativeVariant.md)
- Foundations: [Data items](../foundations/evidence/data-items.md)

## 6. Records and concepts

The `evidence` section holds the records, each once, keyed by its id. Records
point to variants and concepts, never into the classification.

The gnomAD result is a `CohortAlleleFrequencyStudyResult`. Its `focus` is the
VBC, and `focusCount` and `alleleFrequency` are both 0: the variant is absent.

{{ window: v4-hnf4a #/evidence/svcv4.record:PVS-v4-HNF4A.gnomad }}

The other records include:

- the [epidemiology record](../examples/practice-variant-set/v4-hnf4a.md#r-svcv4.record-HNF4A-monogenic-diabetes.epidemiology),
  a `DataItem` named `epidemiologyRecord` with the DAFT calculator inputs. It
  is a gene and disease record, which any HNF4A classification for this
  disease can cite.
- the [proband's record](../examples/practice-variant-set/v4-hnf4a.md#r-svcv4.record-PVS-v4-HNF4A.proband-1),
  a `CaseObservation`. It holds facts only: phenotypes, testing, zygosity, and
  three affected relatives in `members`. `CaseObservation` is proposed for
  VA-Spec and has no upstream schema yet.
- four [Monogenic Diabetes VCEP classifications](../examples/practice-variant-set/v4-hnf4a.md#r-clinvar.submission-SCV004812229.1)
  from ClinVar. Each is a summarized `Statement`: the VCEP's assertion, with
  its evidence summary in `description` and no `hasEvidenceLines`. Three are
  the sources of the `informativeVariant`s on `NUL_INF_PLP`.

The `concepts` section holds the gene, the disease, the mode of inheritance
and the transcript, and the condition the VCEP classified for, ClinVar's
Monogenic diabetes (`clinvar.trait:37052`). The `variants` section holds the
VBC and the four VCEP variants.

- Records: [`CohortAlleleFrequencyStudyResult`](blocks/records/CohortAlleleFrequencyStudyResult.md) ·
  [`epidemiologyRecord`](blocks/records/epidemiologyRecord.md) ·
  [`CaseObservation`](blocks/records/CaseObservation.md) · [`Statement`](blocks/records/Statement.md)
- Concepts: [`Gene`](blocks/concepts/Gene.md) · [`Disease`](blocks/concepts/Disease.md) ·
  [`MOI`](blocks/concepts/MOI.md) · [`Transcript`](blocks/concepts/Transcript.md)
- Foundations: [Records and the bundle](../foundations/evidence/records-and-bundle.md)

## Detours

Other practice variants show a few things HNF4A does not.

**A case looked at but not counted: MYH7 c.4909G>A.** The variant is common
enough that `POP_FRQ` disputes it, and at that score the affected-proband line
does not apply. The `CLN_AFF` line has no score and an `evidenceOutcome` coded
`NA`, but it still holds two `affectedCaseObservation`s. Each gives its
reason in `notCountedReason`. See
[`CLN_AFF` on the MYH7 page](../examples/practice-variant-set/v5-myh7.md#line-SVCV4.HOD.CLN.CLN_AFF).

**Canonical splice: ATM c.5005+1G>A.** `variantConsequence` routes the variant
to `SPL` only. `SPL_PRD_INIT` holds a `proteinConsequencePrediction` (exon 33
skipped, in frame, no NMD), a `criticalRegion`, and two `splicePrediction`s,
from SpliceAI and Pangolin. See the
[ATM page](../examples/practice-variant-set/v2-atm.md) and the
[canonical splice pathway](pathways/canonical-splice.md).

**In-frame deletion: FOXG1 c.234_236delGCC.** The deletion removes one GCC unit
of a repeat. `CDS_PRD_INIT` reads a `simpleSequenceRepeat` data item, whose
source is a record of the repeat lengths seen in gnomAD, and `CDS_INF_BLB`
holds two longer repeat lengths that a VCEP classified Benign and Likely
benign. The two splice predictions sit on the `PFD` line beside
`variantConsequence`. See the
[FOXG1 page](../examples/practice-variant-set/v3-foxg1.md) and the
[in-frame indel pathway](pathways/inframe-indel.md).

**Start loss: DICER1 c.2T>C.** `CDS_PRD_INIT` reads a
`proteinConsequencePrediction` that lists three in-frame alternative starts,
the one used, and the two pathogenic variants considered as blocking rescue,
neither eligible. See the
[DICER1 page](../examples/practice-variant-set/v15-dicer1.md) and the
[start-lost pathway](pathways/start-lost.md).

**Multi-exon deletion: USH2A c.12295-?_14133+?del.** The breakpoints are
unknown, so the VBC is a ClinVar `CategoricalVariant` whose member is a VRS
`CopyNumberChange`. `CDS_PRD_INIT` reads the share of the protein removed. See
the [USH2A page](../examples/practice-variant-set/v20-ush2a.md) and the
[exon deletion pathway](pathways/exon-deletion.md).

## Where next

- The [code map](map.md) shows the whole code tree on one page.
- The [code index](codes/index.md) lists every code, with a filter.
- The [PFD tour](tour-pfd.md) follows FBN1 c.7003C>T, a missense variant
  scored under two PFD families, one of them counted.
