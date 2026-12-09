# V13 AIPL1 c.150C>T

Likely benign at −3.5: HOD −0.5 (POP −0.5; CLN and LOC no data) and PFD −3.0 (SPL). This is the first page where POP_HMZ scores: gnomAD has two homozygotes for a near fully penetrant, early-onset recessive disease, and the second one earns −0.5. It is also the first synonymous change with no predicted splice effect, which takes SM 12's lilac path: −1.0 for the prediction and −2.0 for a Benign synonymous variant in the same exon. There are no clinical data. Like NF1, the page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. Which benign variants count as informative decides the class: counted across the gene, the total reaches Benign.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| AIPL1 NM_014336.5:c.150C\>T (p.Asp50=) | AIPL1-related retinopathy (MONDO:0100438), AR | PVS v13 tab; scores worked from SM 3, 12, 19 (November 2026 review version) | PVS-V13-AIPL1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the VCEP classified the informative variant for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:359](#r-HGNC-359) or [\#/evidence/svcv4.record:AIPL1-aipl1-related-retinopathy.epidemiology](#r-svcv4.record-AIPL1-aipl1-related-retinopathy.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -3.5 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | -0.5 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | -0.5 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | -0.5 points | homozygousObservation ×2 |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | -3.0 points | variantConsequence |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | -3.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | -1.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | -1.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | -1.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | -1.0 points | proteinConsequencePrediction, splicePrediction ×2 |
| [SPL_PRD_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | not applicable |  |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | no data |  |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | no data |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | -2.0 points |  |
| [SPL_INF_BLB](#l-SPL) | [SPL_INF](#l-SPL) | count_times_points | -2.0 points | informativeVariant |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD is POP's −0.5 alone: CLN and LOC have no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the grpmax FAF in gnomAD v4.1, 0.00042724 (South Asian), is 0.49 times the biallelic DAFT of 0.000866. POP_HMZ scores −0.5: gnomAD has two homozygotes, and SM 3 Table 7 gives −0.5 for each AR homozygote from the second. The PVS tab says the disease is near fully penetrant and early in onset, so homozygotes are not expected, and to subtract one observation. POP has no cap: −0.5.

### CLN: Clinical observations {#l-CLN}

The PVS tab gives no clinical data, so CLN is ND, with no sub-line run. POP_FRQ 0.0 leaves the frequency gate open.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the synonymous change to SPL, the only candidate family. PFD selects SPL, and its evidenceOutcome names it. Its line is shown in its own section below.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.039) and Pangolin predict no splice effect, so SM 12's lilac path applies: SPL_PRD_INIT −1.0. The path does not weigh exon relevance, so SPL_PRD_EXON_REL is NA. SPL_SPA and SPL_FXN are ND. SPL_INF −2.0 for c.111C\>T p.Phe37=, a synonymous change in the same exon with the same unlikely splice prediction, which the LCA/eoRD VCEP classified Benign. The path caps every held value and SPL at 0.0. −3.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA8328608, is not used as the Allele's id. The informative variant, c.111C\>T, is a ClinVar CategoricalVariant with its member Allele.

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
<td><a href="#r-ga4gh-VA.DCXLtTnin1Sn4aODdY3926tvQ9IVQMvL"><span class="cut" title="ga4gh:VA.DCXLtTnin1Sn4aODdY3926tvQ9IVQMvL">ga4gh:VA.DCXLtTnin1…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V13-AIPL1.gnomad">svcv4.record:PVS-V13-AIPL1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.gnomad">svcv4.record:PVS-V13-AIPL1.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.vep">svcv4.record:PVS-V13-AIPL1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.spliceai">svcv4.record:PVS-V13-AIPL1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.pangolin">svcv4.record:PVS-V13-AIPL1.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-99789">clinvar:99789</a></td>
<td><a href="#r-clinvar.submission-SCV006336905.1">clinvar.submission:SCV006336905.1/proposition/subject</a><br />
<a href="#l-SPL">SPL_INF_BLB › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA._TXWCZs8wNkZ4FSkGYCGD08NTE30usA2"><span class="cut" title="ga4gh:VA._TXWCZs8wNkZ4FSkGYCGD08NTE30usA2">ga4gh:VA._TXWCZs8wN…</span></a></td>
<td><a href="#r-clinvar-99789">clinvar:99789/constraints/0/allele</a><br />
<a href="#r-clinvar-99789">clinvar:99789/members/0</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.spliceai-c111CT">svcv4.record:PVS-V13-AIPL1.spliceai-c111CT/focus</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's AIPL1-related retinopathy (clinvar.trait:61387, MedGen CN305590), the condition the LCA/eoRD VCEP classified for. ClinVar relates it to the MDE, MONDO:0100438, as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:23746, an exactMatch of HGNC:359, so the VCEP Statement points to the HGNC concept; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-359">HGNC:359</a></td>
<td><a href="#r-svcv4.record-AIPL1-aipl1-related-retinopathy.epidemiology">svcv4.record:AIPL1-aipl1-related-retinopathy.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.vep">svcv4.record:PVS-V13-AIPL1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-clinvar.submission-SCV006336905.1">clinvar.submission:SCV006336905.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0100438">MONDO:0100438</a></td>
<td><a href="#r-svcv4.record-AIPL1-aipl1-related-retinopathy.epidemiology">svcv4.record:AIPL1-aipl1-related-retinopathy.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-AIPL1-aipl1-related-retinopathy.epidemiology">svcv4.record:AIPL1-aipl1-related-retinopathy.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV006336905.1">clinvar.submission:SCV006336905.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_014336.5">NM_014336.5</a></td>
<td><a href="#r-svcv4.record-PVS-V13-AIPL1.vep">svcv4.record:PVS-V13-AIPL1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.spliceai">svcv4.record:PVS-V13-AIPL1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.pangolin">svcv4.record:PVS-V13-AIPL1.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V13-AIPL1.spliceai-c111CT">svcv4.record:PVS-V13-AIPL1.spliceai-c111CT/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-61387">clinvar.trait:61387</a></td>
<td><a href="#r-clinvar.submission-SCV006336905.1">clinvar.submission:SCV006336905.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The gnomAD v4.1 result from the PVS v13 tab's link, from the gnomAD browser API, 2026-11-27: 54 alleles in 1,613,852, 50 of them South Asian, and 2 homozygotes, both South Asian and both in the exomes. The homozygote counts behind POP_HMZ are in ancillaryResults; gnomAD gives an age bin for one of them. There is no case record: the PVS tab gives no clinical data. An attribute or record left out means the curator did not find or report it.

The DAFT calculator inputs, a gene–disease record every AIPL1 classification can cite, with the PVS tab's statement that homozygotes are not expected. The biallelic DAFT, √(1/6,000) × 0.15 × √0.20 ÷ √1.00 = 0.000866, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The SpliceAI deltas behind SPL_PRD_INIT, all below 0.1.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

The LCA/eoRD VCEP's classification of c.111C\>T p.Phe37=, Benign, expert panel (3 stars), as ClinVar-GKM 1.2 has it. Its codes are BA1, BS2, BP4 and BP7, none of which uses the VBC. It is the B variant SPL_INF counts.

SpliceAI for c.111C\>T: largest delta 0.076, so its predicted splice impact is unlikely, the same as the VBC's.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[AIPL1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive (ClinGen Retina GCEP, 2023) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely benign (illustrative), −4.0, which is in the Benign range | Likely benign, −3.5 |
| [POP_FRQ](#l-POP) | 0 (biallelic threshold) | 0.0: grpmax FAF 0.00042724 (sas) is 0.49 times the biallelic DAFT of 0.000866 |
| [POP_HMZ](#l-POP) | −2.0 (strong), 2 homozygotes minus 1 | −0.5: SM 3 Table 7 gives −0.5 per AR homozygote from the second, and the PVS tab subtracts one |
| PFD family | MIS, −2.0 for a synonymous change | SPL (SM 12, splice impact unlikely), −3.0: SPL_PRD −1.0 and SPL_INF −2.0 (c.111C\>T, Benign, LCA/eoRD VCEP) |
| CLN, LOC | Not encoded | No data |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: POP_HMZ −0.5 (SM 3 Table 7), SPL_PRD_INIT −1.0 (SM 12, lilac path), SPL_INF −2.0 (SM 12 Figure 18 and SM 19) and POP_FRQ 0.0 against the biallelic DAFT (SM 3 Figure 1).
- Which benign variants inform the VBC (the class turns on this). **On the lilac path SM 12 counts B/LB variants with the same predicted splice impact as the VBC, classified for the same MDE; it sets no distance. SM 19 says informative variants are generally near the VBC or alike in effect. This page counts only c.111C\>T p.Phe37=, Benign from the LCA/eoRD VCEP (3 stars, SpliceAI 0.076), the one benign synonymous variant in the VBC's exon: SPL_INF −2.0, total −3.5, Likely benign. The VCEP has three more synonymous B/LB variants elsewhere in the gene: c.651A\>G p.Pro217= (B, exon 5, SpliceAI 0.076), c.756C\>T p.His252= (LB, exon 5, SpliceAI 0.100) and c.51G\>A p.Leu17= (LB, exon 1, SpliceAI 0.004). Adding c.651A\>G gives −4.5; with c.756C\>T, −5.5; with all three, −6.5. Each of these is** Benign\*\*. The VCEP also has an intronic Benign variant, c.642+48G\>A (SpliceAI 0.01); counting it too gives −7.5. Same exon only, or gene-wide?
- LB on prediction alone.\*\* SM 19 says an LP informative variant should not count when its classification rests on predictive data alone, or on the same codes as the VBC. c.51G\>A is LB from PM2_Supporting, BP4 and BP7, the same predictive basis as the VBC's own SPL_PRD. Should the rule apply to LB too? c.111C\>T and c.651A\>G are B from BA1 and BS2 as well, and c.756C\>T is LB from BS2 (7 homozygotes), so they are not predictive only.
- SpliceAI exactly 0.100.\*\* c.756C\>T has a donor gain of 0.100. SM 12 calls a score below 0.1 unlikely and one above 0.1 uncertain, so 0.100 is neither; the VCEP reads it as at or below 0.1. It matters only on the gene-wide reading.
- POP_HMZ, the first one scored (affects FOXG1).\*\* SM 3 Table 7 gives −0.5 for each AR homozygote from the second, so two homozygotes give −0.5. The PVS tab's instruction (enter the count, subtract one observation) gives the same. The older fixture had −2.0. Both homozygotes are in the South Asian group (one XX, one XY), where consanguinity raises homozygosity, and gnomAD puts one in the 50 to 55 age bin. SM 3 asks whether affected people could realistically be in the database; gnomAD v4's exomes include large adult biobanks, and the disease is severe visual impairment, not early death. This page follows the PVS tab and scores them. Not counted, POP_HMZ would be NA and the total −3.0, still Likely benign.
- POP_HMZ leaf (affects FOXG1).\*\* The registry has two cells under POP_HMZ, POP_HMZ_DOM and POP_HMZ_OTH (AR, semidominant, X-linked). FOXG1 and this page put the count on POP_HMZ itself, with one homozygousObservation data item per homozygote, as CLN cells carry one item per proband. Use POP_HMZ_OTH as the leaf, under POP_HMZ? The total is the same.
- Eligibility fields on homozygousObservation.\*\* Each item carries SM 3 Table 7's two conditions (age-matched penetrance near 100%, affected people not expected in the database) as booleans, taken from the PVS tab. They are the same on both items. Should they live on the epidemiology record instead? Moving them changes no score.
- POP has no cap.\*\* SM 3 sets no combined cap for POP_FRQ and POP_HMZ, and the repository's reference scorer sums them uncapped. POP is −0.5. POP_FRQ 0.0 leaves SM 4's frequency gate open, so the clinical lines would apply had there been any clinical data.
- The VCEP's frequency rules.\*\* SM 3 prefers a VCEP threshold where one exists. The LCA/eoRD VCEP's specification (v1.0.0, as quoted in its 2025 SCVs) sets BA1 at 0.0057 or more, BS1 above 0.00057, PM2_Supporting below 0.0004 and BS2 at 6 or more adult homozygotes. The VBC's FAF, 0.00042724, is below BS1, so POP_FRQ is 0.0 either way. But under the VCEP's BS2 bar the two homozygotes would count for nothing: −3.0, still Likely benign. The page uses the PVS tab's DAFT and SM 3 Table 7.
- DAFT, biallelic.\*\* The calculator's biallelic setting: √(1/6,000) × 0.15 × √0.20 ÷ √1.00 = 0.000866, so 1.5 × DAFT is 0.0013. The FAF is 0.49 times the DAFT. SM 3 Table 2's binned AR value for 1/5,000 at 80% penetrance is 0.0158, far higher. POP_FRQ is 0.0 under any of these.
- CLN with no sub-lines (affects FOXG1).\*\* The PVS tab gives no clinical data, so CLN is ND with no child lines. FOXG1 lists CLN_AFF and CLN_DNV under CLN (there as NA), and this page lists LOC_PHE and LOC_SEG under LOC (ND). Should an ND family list its sub-lines, or stand alone?
- LOC_PHE ND.\*\* The PVS tab gives no diagnostic yield. LOC_PHE is a gene-level property and needs no proband, but with no phenotype to judge it against there is nothing to score.
- Exon relevance.\*\* SM 12 does not weigh mechanism or exon relevance on the lilac path, so SPL_PRD_EXON_REL is NA, as on PAH. The PVS tab says the exon is in clinically relevant transcripts. Two Ensembl models put the VBC in an intron; on one (ENST00000570466) it is c.97-13C\>T, which is why VEP's most severe consequence is a polypyrimidine tract change. That model is not used. ClinGen has no dosage curation for AIPL1.
- Predictor chosen in advance.\*\* SM 12 asks for one splice tool used consistently. The page uses SpliceAI (largest delta 0.039, acceptor loss) and records Pangolin (−0.033) beside it, as on FBN1 and PAH. Both say unlikely.
- The VBC in ClinVar.\*\* Its only SCV is Likely benign from Labcorp (SCV003451933.4, one star); the VCEP has not classified it. It is not used here.
- New names (affects FOXG1, NF1, ATM, PAH).\*\* SPL_INF_BLB is made up, like CDS_INF_BLB on FOXG1 and SPL_INF_PLP on ATM. homozygousObservation is a new data item name, with karyotypicSex, ageMatchedPenetranceNearComplete and affectedExpectedInDatabase. informativeVariant gains consequence, exon, sameExonAsVbc, predictedSpliceImpact and spliceScore. It still has no field for the MDE the variant was classified for (affects HNF4A).
- Penetrance qualifier.\*\* 1.00 is entered as Typified by complete penetrance (HP:0034950), the first page to use it.
- sumed, not stated in the sources: that the PVS tab's "near 100% penetrant and early onset" meets SM 3 Table 7's conditions for both homozygotes. Looked up: gnomAD v4.1 counts, homozygote groups and ages (gnomAD browser API); SpliceAI and Pangolin for the VBC and for c.111C\>T, c.651A\>G, c.756C\>T and c.51G\>A (Broad SpliceAI Lookup); VEP and the transcripts (Ensembl 116); the VRS Alleles and the LCA/eoRD VCEP SCVs (ClinVar-GKM 1.2, release 2026-11-22); AIPL1's gene-disease validity (ClinGen, Definitive for AR AIPL1-related retinopathy, Retina GCEP, 2023); the MONDO and HPO labels (OLS). Left as placeholders: the validity record, the specification document. Not in the sources, so left out: any proband, relatives, diagnostic yield, splice or functional assays.
