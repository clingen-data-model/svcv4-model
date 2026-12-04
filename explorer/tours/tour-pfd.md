# Guided tour: Predictive and Functional Data

This tour follows FBN1 NM_000138.5:c.7003C>T (p.Arg2335Trp), a practice
variant classified for Marfan syndrome, from its classification down to its
records. It looks most closely at `PFD`: a missense variant is scored under two
families, and only one of them counts. On the way it shows de novo evidence,
predictor results and a line that does not apply.

As in the [main tour](tour.md), each section is one rung, with a small excerpt
of the bundle. The [variant page](../examples/practice-variant-set/example-fbn1.md)
has every line in full.

## 1. The classification

The Proposition asks whether the variant is causal for Marfan syndrome
(`MONDO:0007947`), with FBN1 as the gene, autosomal dominant inheritance and
high penetrance. The `Statement` gives a score of +12.5 and the class
Pathogenic.

{{ window: example-fbn1 #/classification/svcv4.classification:PVS-EXAMPLE-FBN1 }}

- Code: [`SVCV4`](codes/SVCV4.md)
- Foundations: [Statement](../foundations/evidence/statement.md) ·
  [Proposition](../foundations/classified/proposition.md)

## 2. HOD and PFD

`HOD` scores +10.5 and `PFD` +2.0.

The `PFD` line's `variantConsequence` data item records a substitution in the
coding sequence that keeps the frame, with the entry workflow `missense`. A
missense variant is assessed on two paths: its effect on the amino acid,
under `MIS`, and its effect on splicing, under `SPL`. So `PFD` holds two
family lines, and both are scored.

{{ window: example-fbn1 #/classification/svcv4.classification:PVS-EXAMPLE-FBN1/hasEvidenceLines/1 }}

`PFD` counts one family. Each family line says whether it is counted in its
`svcv4Contributing` extension: `true` on `MIS` (+2.0), `false` on `SPL`
(−1.0). The `PFD` score is the `MIS` score. The
[missense pathway](pathways/missense.md#selecting-the-final-code-mis_-vs-spl_)
sets out how one path is selected.

- Codes: [`HOD`](codes/HOD.md) · [`PFD`](codes/PFD.md)
- Pathway: [Missense](pathways/missense.md)
- Rules as documented: [`PFD`](../reference/rules/pfd.md)

## 3. Family lines

Under `HOD`, [`CLN`](codes/CLN.md) holds two leaf lines:
[`CLN_AFF`](codes/CLN_AFF.md), affected probands, and
[`CLN_DNV`](codes/CLN_DNV.md), probands in whom the variant arose de novo.
Proband 2 has ectopia lentis, and the variant arose de novo with parentage
confirmed. Its de novo cell,
[`CLN_DNV_SPEC_CONF`](codes/CLN_DNV.md#CLN_DNV_SPEC_CONF), scores +7.0. Under
[`LOC`](codes/LOC.md), `LOC_SEG` is coded `ND`: there were no segregation data.

Under `PFD`, the `SPL` line is assessed in full but not counted. It disputes
the Proposition at −1.0 and carries `svcv4Contributing` set to `false`.

{{ window: example-fbn1 #/classification/svcv4.classification:PVS-EXAMPLE-FBN1/hasEvidenceLines/1/hasEvidenceItems/2 }}

- Codes: [`MIS`](codes/MIS.md) · [`SPL`](codes/SPL.md)
- Foundations: [Results: scored, ND, NA, not contributing](../foundations/evidence/evidence-lines.md#results-scored-nd-na-not-contributing)

## 4. Leaf lines

On the `MIS` path, [`MIS_PRD_INIT_INSILICO`](codes/MIS_PRD_INIT_INSILICO.md)
takes its points from one missense predictor chosen in advance. Its data item
gives the predictor, REVEL, and its score, 0.841.

{{ window: example-fbn1 #/classification/svcv4.classification:PVS-EXAMPLE-FBN1/hasEvidenceLines/1/hasEvidenceItems/1/hasEvidenceItems/0/hasEvidenceItems/0/hasEvidenceItems/0 }}

[`MIS_PRD_EXON_REL`](codes/MIS_PRD_EXON_REL.md) applies a multiplier of 1.0.
[`MIS_FXN`](codes/MIS_FXN.md) and [`MIS_INF`](codes/MIS_INF.md) are `ND`.

### A line that does not apply

On the `SPL` path, [`SPL_PRD_INIT`](codes/SPL_PRD_INIT.md) scores −1.0.
[`SPL_PRD_EXON_REL`](codes/SPL_PRD_EXON_REL.md) has no score and an
`evidenceOutcome` coded `NA`: not applicable. `NA` is not the same as `ND`.
`ND` means no evidence was found for the code; `NA` means the code does not
apply to this variant. The variant page's note gives the reason here:
exon relevance does not scale negative points.

{{ window: example-fbn1 #/classification/svcv4.classification:PVS-EXAMPLE-FBN1/hasEvidenceLines/1/hasEvidenceItems/2/hasEvidenceItems/0/hasEvidenceItems/0/hasEvidenceItems/0/hasEvidenceItems/1 }}

- Foundations: [Evidence lines](../foundations/evidence/evidence-lines.md)

## 5. Data items

`SPL_PRD_INIT` reads three data items: a `proteinConsequencePrediction` with
the path taken (missense, splice impact unlikely), and one
`splicePrediction` each from SpliceAI and Pangolin. Both predict that
splicing is unlikely to be affected.

The de novo cell reads a `deNovoCaseObservation`. It names proband 2's record
in `case`, and holds the judgments made against this variant and disease: the
phenotype is specific, and parentage is confirmed.

{{ window: example-fbn1 #/classification/svcv4.classification:PVS-EXAMPLE-FBN1/hasEvidenceLines/0/hasEvidenceItems/1/hasEvidenceItems/1/hasEvidenceItems/0/hasEvidenceItems/0 }}

- Data items: [`variantConsequence`](blocks/data-items/variantConsequence.md) ·
  [`inSilicoPrediction`](blocks/data-items/inSilicoPrediction.md) ·
  [`splicePrediction`](blocks/data-items/splicePrediction.md) ·
  [`proteinConsequencePrediction`](blocks/data-items/proteinConsequencePrediction.md) ·
  [`deNovoCaseObservation`](blocks/data-items/deNovoCaseObservation.md)

## 6. Records

Each predictor result is a record of its own, a
`ComputationalVariantFunctionalImpactAnalysisResult`. Its `focus` is the VBC,
its `specifiedBy` names the tool, and `impactScore` holds the score. The REVEL
result:

{{ window: example-fbn1 #/evidence/svcv4.record:PVS-EXAMPLE-FBN1.revel }}

The SpliceAI and Pangolin results have the same shape, with a
`categoricalImpact` and the separate scores in `ancillaryResults`.

[Proband 2's record](../examples/practice-variant-set/example-fbn1.md#r-svcv4.record-PVS-EXAMPLE-FBN1.proband-2)
is a `CaseObservation` with `confirmedParentalRelationship` set, and two
`members`, the parents, neither of whom has the variant.

- Records: [`ComputationalVariantFunctionalImpactAnalysisResult`](blocks/records/ComputationalVariantFunctionalImpactAnalysisResult.md) ·
  [`CaseObservation`](blocks/records/CaseObservation.md)
- Foundations: [Records and the bundle](../foundations/evidence/records-and-bundle.md)

## Where next

- The [main tour](tour.md) follows HNF4A c.421del, a null variant with one PFD
  family.
- [`PFD`](codes/PFD.md) and the [pathways](pathways/index.md) describe each
  variant type's families.
- The [code map](map.md) and the [code index](codes/index.md) show every code.
