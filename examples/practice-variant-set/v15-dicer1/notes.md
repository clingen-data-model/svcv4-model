# V15 DICER1 c.2T>C

VUS-Low at 0.0: HOD 0.0 (POP 0.0, CLN 0.0, LOC ND) and PFD 0.0 (CDS). Like NF1 and ACTC1, this page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. It is the first start-lost page. DICER1 has three in-frame alternative starts in its first coding exon, and the two P frameshifts before the first of them are one-star, prediction-only classifications, so SM 15's orange path applies, not the yellow one: losing the first 23 amino acids (1.2%) earns 0.0. Neither proband counts. The open questions give the total under the other readings; the yellow path would make it Likely pathogenic.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| DICER1 NM_177438.3:c.2T\>C (p.Met1Thr) | DICER1-related tumor predisposition (MONDO:0100216), AD | PVS v15 tab; scores worked from SM 3–5, 7, 15, 18, 19 (November 2026 review version) | PVS-V15-DICER1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition Labcorp classified for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:17098](#r-HGNC-17098) or [\#/evidence/svcv4.record:DICER1-tumor-predisposition.epidemiology](#r-svcv4.record-DICER1-tumor-predisposition.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | 0.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_AFF_MONO_ALT](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | 0.0 points | affectedCaseObservation |
| [CLN_UAF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_UAF_LOW](#l-CLN) | [CLN_UAF](#l-CLN) | count_times_points | 0.0 points | unaffectedIndividualObservation |
| [CLN_ALT](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | not applicable | alternativeCauseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | 0.0 points | variantConsequence |
| [CDS](#l-CDS) | [PFD](#l-PFD) | sum_with_cap | 0.0 points |  |
| [CDS_PRD_FXN](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | 0.0 points |  |
| [CDS_PRD](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | product | 0.0 points |  |
| [CDS_PRD_INIT](#l-CDS) | [CDS_PRD](#l-CDS) | value_by_path | 0.0 points | proteinConsequencePrediction |
| [CDS_PRD_EXON_REL](#l-CDS) | [CDS_PRD](#l-CDS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [CDS_FXN](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | classify_and_combine | no data |  |
| [CDS_INF](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN 0.0 and LOC ND, for 0.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: eight alleles in gnomAD v4.1, a group maximum FAF of 2.9e−6, far below the DAFT of 4.4e−4, which is high because penetrance is 0.10. That keeps the CLN_AFF tables open.

### CLN: Clinical observations {#l-CLN}

Neither proband counts. Proband 1 is unaffected; with penetrance under 80%, CLN_UAF_LOW gives 0.0. Proband 2's breast cancer is not specific to the MDE and a pathogenic BRCA1 variant explains it, so Table 1 gives 0.0 (CLN_AFF_MONO_ALT). CLN_ALT is NA, as the PVS tab says, and its line carries the case with the reason. CLN 0.0.

### LOC: Locus data {#l-LOC}

No diagnostic yield in the PVS tab and no genotyped relatives: LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the start-lost change to SM 15. Its first branch point sends it to CDS (the orange path) rather than NUL, because an alternative start is predicted to rescue it; no splicing change is predicted. The CDS line is shown in its own section below.

### CDS: A VBC that alters the coding sequence {#l-CDS}

Met11, Met17 and Met24 are in-frame in the first coding exon, and the only P frameshifts ahead of them are one-star, prediction-only classifications, so rescue is not ruled out: SM 15's orange path. Starting at Met24 would lose 23 of 1,922 amino acids (1.2%), with no annotated domain, which is Figure 5's lowest row, CDS_PRD_INIT 0.0. Exon relevance is All with LoF established (× 1.0), so CDS_PRD is 0.0. CDS_FXN and CDS_INF are ND. CDS 0.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA10583232, is not used as the Allele's id. The two P frameshifts ahead of Met11, c.8dup and c.11del, are ClinVar CategoricalVariants, each with its member Allele.

<div class="tablewrap">

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>Id</th>
<th>Used at</th>
</tr>
</thead>
<tbody>
<tr>
<td><a href="#r-ga4gh-VA.FR6HMFdBEqWM8ZjJdM4XWqqwvTZMjWHM"><span class="cut" title="ga4gh:VA.FR6HMFdBEqWM8ZjJdM4XWqqwvTZMjWHM">ga4gh:VA.FR6HMFdBEq…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V15-DICER1.gnomad">svcv4.record:PVS-V15-DICER1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V15-DICER1.gnomad">svcv4.record:PVS-V15-DICER1.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V15-DICER1.vep">svcv4.record:PVS-V15-DICER1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V15-DICER1.spliceai">svcv4.record:PVS-V15-DICER1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V15-DICER1.pangolin">svcv4.record:PVS-V15-DICER1.pangolin/focus</a><br />
<a href="#r-svcv4.record-DICER1.transcripts">svcv4.record:DICER1.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-1376724">clinvar:1376724</a></td>
<td><a href="#r-clinvar.submission-SCV002141320.5">clinvar.submission:SCV002141320.5/proposition/subject</a><br />
<a href="#l-CDS">CDS_PRD_INIT › proteinConsequencePrediction/value/alternativeStart/candidateBlockingVariants/0/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.pKHHWQfUvalIeC69W8hy7BFD0SDNl-_m"><span class="cut" title="ga4gh:VA.pKHHWQfUvalIeC69W8hy7BFD0SDNl-_m">ga4gh:VA.pKHHWQfUva…</span></a></td>
<td><a href="#r-clinvar-1376724">clinvar:1376724/constraints/0/allele</a><br />
<a href="#r-clinvar-1376724">clinvar:1376724/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-3653575">clinvar:3653575</a></td>
<td><a href="#r-clinvar.submission-SCV005755988.2">clinvar.submission:SCV005755988.2/proposition/subject</a><br />
<a href="#l-CDS">CDS_PRD_INIT › proteinConsequencePrediction/value/alternativeStart/candidateBlockingVariants/1/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.w2Khc-xEm6ctV1B9rxST4ARMVS-BhV0x"><span class="cut" title="ga4gh:VA.w2Khc-xEm6ctV1B9rxST4ARMVS-BhV0x">ga4gh:VA.w2Khc-xEm6…</span></a></td>
<td><a href="#r-clinvar-3653575">clinvar:3653575/constraints/0/allele</a><br />
<a href="#r-clinvar-3653575">clinvar:3653575/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's DICER1-related tumor predisposition (clinvar.trait:13889), the condition Labcorp classified the two frameshifts for. ClinVar relates it to the MDE, MONDO:0100216, as a relatedMatch. Proband 2's BRCA1 gene is written inline on the records that name it.

<div class="tablewrap">

<table>
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th>Id</th>
<th>Used at</th>
</tr>
</thead>
<tbody>
<tr>
<td><a href="#r-HGNC-17098">HGNC:17098</a></td>
<td><a href="#r-svcv4.record-DICER1-tumor-predisposition.epidemiology">svcv4.record:DICER1-tumor-predisposition.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V15-DICER1.vep">svcv4.record:PVS-V15-DICER1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-DICER1.transcripts">svcv4.record:DICER1.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-DICER1.alternative-starts">svcv4.record:DICER1.alternative-starts/value/gene</a><br />
<a href="#r-svcv4.record-DICER1.protein-features">svcv4.record:DICER1.protein-features/value/gene</a><br />
<a href="#r-svcv4.record-DICER1.clingen-dosage">svcv4.record:DICER1.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV002141320.5">clinvar.submission:SCV002141320.5/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV005755988.2">clinvar.submission:SCV005755988.2/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0100216">MONDO:0100216</a></td>
<td><a href="#r-svcv4.record-DICER1-tumor-predisposition.epidemiology">svcv4.record:DICER1-tumor-predisposition.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-DICER1.clingen-dosage">svcv4.record:DICER1.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-DICER1-tumor-predisposition.epidemiology">svcv4.record:DICER1-tumor-predisposition.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_177438.3">NM_177438.3</a></td>
<td><a href="#r-svcv4.record-PVS-V15-DICER1.vep">svcv4.record:PVS-V15-DICER1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V15-DICER1.spliceai">svcv4.record:PVS-V15-DICER1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V15-DICER1.pangolin">svcv4.record:PVS-V15-DICER1.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-DICER1.transcripts">svcv4.record:DICER1.transcripts/value/transcripts/0/refseq</a><br />
<a href="#r-svcv4.record-DICER1.alternative-starts">svcv4.record:DICER1.alternative-starts/value/transcript</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-13889">clinvar.trait:13889</a></td>
<td><a href="#r-clinvar.submission-SCV002141320.5">clinvar.submission:SCV002141320.5/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV005755988.2">clinvar.submission:SCV005755988.2/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: unaffected, with a family history of nonspecific cancer. The record carries the unaffected status as excludedPhenotypes and the history as familyHistory; the PVS tab names no relatives, so there are no members, and gives no age or sex. The record holds facts only; phenotype specificity and penetrance are judged on the line's data items. An attribute left out means the curator did not find or report it.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: a 40-year-old female with breast cancer who also carries a pathogenic BRCA1 variant, which the PVS tab does not name. Age follows the case model's Age shape; sex is the HL7 sex parameter. The record holds facts only; phenotype specificity and penetrance are judged on the line's data items. An attribute left out means the curator did not find or report it.

The gnomAD v4.1 query from the PVS v15 tab: eight alleles, six in exomes and two in genomes, all European (non-Finnish). The group maximum FAF is under ancillaryResults; POP_FRQ compares it with the DAFT.

The DAFT calculator inputs, a gene–disease record every DICER1 classification for this MDE can cite. The DAFT, 0.00125 × 0.07 × 1.0 ÷ 0.10 × ½ = 4.4e−4, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown. Every DICER1 protein-coding transcript gets start_lost.

The SpliceAI deltas behind spliceImpactPredicted false: the largest is 0.03, far under SM 6's 0.2 threshold.

The Pangolin scores, a second predictor agreeing with SpliceAI.

The transcript facts behind transcriptRelevance: DICER1's 22 protein-coding transcripts in Ensembl 116. All 22 hold the VBC, and all translate from the same ATG, so the tier is All with nothing to set aside.

The in-frame ATG codons behind alternativeStart: Met11, Met17 and Met24 in the first coding exon, then Met150. Worked from the Ensembl CDS; the share lost is what SM 15 Figure 5 reads.

UniProt's features for the segment an alternative start would remove: none in residues 1 to 23. This is behind criticalRegionLost false, the SM 7 check.

ClinGen's dosage curation of DICER1: haploinsufficiency score 3, for the MDE itself (MONDO:0100216). It is behind mechanismClass Established on transcriptRelevance. Triplosensitivity (score 0) is not used here and is left out.

Labcorp's DICER1 classification of c.8dup, Pathogenic, one star, as ClinVar-GKM 1.2 has it. It and the next, for c.11del, are the PVS tab's two P/LP variants between Met1 and Met11. Both rest on predicted loss of function alone, which is why proteinConsequencePrediction marks them not eligible to block rescue.

Same shape as clinvar.submission:SCV002141320.5.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[DICER1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Hereditary Cancer GCEP, 2023-07-05) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), no total | VUS-Low, 0.0 |
| PFD family | NUL, LoF weight uncertain | CDS (SM 15 orange path): CDS_PRD_INIT 0.0 for a 1.2% loss (Figure 5) × exon relevance 1.0; CDS_FXN and CDS_INF ND |
| [POP_FRQ](#l-POP) | 0.0 | 0.0: group maximum FAF 2.9e−6 against a DAFT of 4.4e−4 |
| Probands | Both excluded, no case records | Two case records. Proband 1 on CLN_UAF_LOW 0.0; proband 2 on CLN_AFF_MONO_ALT 0.0 and on an NA CLN_ALT line with notCountedReason |
| [LOC](#l-LOC) | Not mentioned | ND: no diagnostic yield and no relatives |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: the orange-path routing and CDS_PRD_INIT 0.0 (SM 15, Figure 5), CDS_PRD_EXON_REL × 1.0 (SM 18), CDS_INF ND (SM 15), CLN_AFF_MONO_ALT 0.0 and CLN_UAF_LOW 0.0 (SM 4 Tables 1 and 5), CLN_ALT NA (SM 4) and POP_FRQ 0.0 (SM 3).
- Yellow or orange path (the main call).\*\* SM 15 takes the yellow path, +6.0, when P/LP variants that introduce a PTC lie between the VBC and the alternative start, and asks that they be robustly classified: by SVCv4, or three or four stars in ClinVar, as SM 19 does. The two the PVS tab means are c.8dup (p.Ser3fs) and c.11del (p.Pro4fs), both ahead of Met11 and so ahead of all three starts. Each has one DICER1 classification: Labcorp, Pathogenic, one star, resting on the predicted loss of function and absence from gnomAD, with no word on alternative starts. SM 19 also warns against prediction-only evidence. So this page takes the orange path. The PVS tab raises the same doubt but does not say which path to take. If they are accepted: NUL_PRD_INIT +6.0 × 1.0, NUL_FXN and NUL_INF ND, NUL +6.0, total +6.0, Likely pathogenic. The class changes.
- Which alternative start sets the loss.\*\* SM 15 scores the share of the protein lost if the alternative start is used, but does not say which start to use when there are several. This page uses the furthest, Met24 (23 amino acids, 1.2%), as the PVS tab does. Met11 (10 amino acids, 0.5%) or Met17 (16, 0.8%) also fall under 10%, so CDS_PRD_INIT is 0.0 whichever is used. The first annotated domain starts at residue 51, so SM 7's critical-region rows do not apply either.
- More P frameshifts than the PVS tab lists.\*\* The PVS tab says there are no other P/LP variants between Met1 and Met24. ClinVar-GKM 1.2 has two: c.56dup (p.Ala20fs; Ambry, P, evaluated 2026-10-31) and c.66_72del (p.Pro23fs, which removes the Met24 codon; Ambry P, Labcorp P, Baylor LP). Both are single-submitter, prediction-only classifications, and they would bear on Met24 only, not on Met11 or Met17. Nothing changes; the PVS tab may predate c.56dup.
- The VCEP has classified the VBC.\*\* The DICER1 and miRNA-Processing Gene VCEP has c.2T\>C as Uncertain significance (SCV002540826.4, three stars). It does not apply PVS1 because downstream start sites exist, and it applies BS2_Supporting for 10 or more unaffected females to age 50 from one laboratory. It is left out as circular. Those unaffected females, if entered under CLN_UAF, would still score 0.0 at penetrance under 80%.
- Proband 1 and CLN_UAF (affects ACTC1, TRDN).\*\* The PVS tab says proband 1 does not contribute to CLN_UAF because penetrance is low. This page reads that as SM 4 Table 5's dominant row for penetrance under 80%, CLN_UAF_LOW 0.0, as on ACTC1. The PVS tab gives no age, which SM 4 also needs; coding the line NA instead gives the same total. The family history of nonspecific cancer is not scored.
- Proband 2's Table 1 row.\*\* SM 4 lists cancer as a phenotype that is not specific for an MDE, which is its CONSISTENT category, and a P variant in another gene that explains the phenotype gives 0.0 there: CLN_AFF_MONO_ALT. Breast cancer is not one of the DICER1 tumors, so NOT CONSISTENT (0.0, then CLN_UAF) is the other reading. As a 40-year-old unaffected for the MDE she would score CLN_UAF_LOW 0.0. The total is 0.0 either way. Her testing extent is not given, so the data item has none.
- Proband 2 and CLN_ALT (affects ACTC1).\*\* The PVS tab rules CLN_ALT out because breast cancer has high genetic heterogeneity, so two causes need not give a more severe phenotype. SM 4 says CLN_ALT is not for an MDE in which affected people can have more than one genetic contribution; SM 4 also describes CLN_ALT for people affected with the MDE, and breast cancer is not this MDE. The line is NA and carries the alternativeCauseObservation with a notCountedReason, the pattern from ACTC1. Under Table 4 instead, "not more severe than expected" gives −0.5 (CLN_ALTG_ONE): total −0.5, still VUS-Low.
- Exon relevance All.\*\* All 22 protein-coding transcripts in Ensembl 116 translate from the same ATG, and ClinGen scores DICER1 haploinsufficiency 3 for this MDE, so SM 18 gives × 1.0. It does not change the orange 0.0, but on the yellow reading it is what keeps the full +6.0.
- CDS_INF ND.\*\* SM 15 counts only distinct variants at c.1, c.2 or c.3, plus, for benignity, B/LB variants that introduce a PTC before the alternative start. ClinVar has no other variant at c.1 to c.3, and the B/LB variants between Met1 and Met24 are all synonymous or missense. The P frameshifts are not informative variants under SM 15, since they belong to the first step.
- Leaf names (affects every page).\*\* The registry names the orange initial step CDS_PRD_INIT_ALT_START_IMP, an alt-start-impact pattern whose tier points are not filled in. This page uses CDS_PRD_INIT, as FOXG1 does, with the points read from SM 15 Figure 5 (as the October register transcribes it). proteinConsequencePrediction carries the alternative starts in a new alternativeStart object (candidates, used, rescueBlockedByPtc, candidateBlockingVariants), extending the HNF4A one. Are these the fields to keep?
- LOC ND.\*\* The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC, as on FOXG1 and TRDN.
- Age and sex (new).\*\* This is the first page with a proband age and sex. The case record uses the case model's Age shape (value 40, unit YEAR, qualifier EXACT) and the HL7 sex parameter female-typical for the PVS tab's "Female". Proband 1's "unaffected" is excludedPhenotypes Neoplasm, and the family history is familyHistory Neoplasm.
- Penetrance qualifier.\*\* 0.10 is entered as Typified by low penetrance (HP:4000160).
- sumed, not stated in the sources: the HPO codes (Neoplasm for "unaffected" and for "nonspecific cancer", Breast carcinoma); that both probands are heterozygous; the HL7 sex code. Looked up: gnomAD v4.1 frequency (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, transcripts and the CDS that places Met11, Met17 and Met24 (Ensembl 116); UniProt features; ClinGen dosage and gene-disease validity; the ClinVar DICER1 submissions and VRS Alleles (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case reports, the BRCA1 variant, the gene-disease validity record. Not in the sources, so left out: proband 1's age and sex, both probands' testing methods and extent, the relatives, a diagnostic yield, and any functional data on the alternative starts.
