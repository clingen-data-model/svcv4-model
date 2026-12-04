# v17 LDLR c.1216C>A

Pathogenic at +13.0: HOD +7.0 (POP 0.0, CLN +5.0, LOC +2.0) and PFD +6.0 (SPL). Every score is the one SM 24 §4 (November 2026 review version) works out for this pilot variant. The tree below holds only the lines that ran, and each leaf carries its full data items. It is the second practice variant on these pages, after v4 HNF4A; the open questions say where LDLR bears on decisions made there.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| LDLR NM_000527.5:c.1216C\>A (p.Arg406=) | familial hypercholesterolemia (MONDO:0005439), semidominant | SM 24 §4 (November 2026 review version); PVS v17 tab | PVS-v17-LDLR |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript, the disease ClinGen's dosage curation names and the condition the VCEP classified for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:6547](#r-HGNC-6547) or [\#/evidence/svcv4.record:LDLR-familial-hypercholesterolemia.epidemiology](#r-svcv4.record-LDLR-familial-hypercholesterolemia.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +13.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +7.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +5.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +5.0 points |  |
| [CLN_AFF_MONO_SPEC_THOR](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +2.0 points | affectedCaseObservation ×2 |
| [CLN_AFF_BIAL_RARE_CTP](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +3.0 points | affectedCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +2.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | +2.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +6.0 points | variantConsequence |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | +6.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | +6.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | +6.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | +3.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | +3.0 points | proteinConsequencePrediction, splicePrediction |
| [SPL_PRD_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | +3.0 points | spliceAssayResult ×2 |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | no data |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +5.0 and LOC +2.0, for +7.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0. gnomAD v4.1 has one allele, so it gives no FAF; the East Asian group frequency, 0.00002229, is below 1.5 × the DAFT of 0.000112 (0.000168).

### CLN: Clinical observations {#l-CLN}

Semidominant, so the probands split across SM 4's two tables. Probands 1 and 2 are monoallelic, specific phenotype, thorough testing: +1.0 each. Proband 3 is compound heterozygous with c.760C\>T (P), confirmed in trans, at a genotype likelihood of 0.000016: +3.0. CLN_AFF holds the case types directly, as the Evidence Code Mapping tab has it.

### LOC: Locus data {#l-LOC}

LOC_PHE +2.0 for a diagnostic yield of about 60% in homozygous FH with LDLc above 600 mg/dl, with no non-segregation. No segregation data, so LOC_SEG is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the synonymous change to SPL, the only candidate family. The SPL line is shown in its own section below.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SPL_PRD is initial +3.0 (synonymous, NMD predicted) × exon multiplier 1.0. SPL_SPA matches it at +3.0, because the assays agree with the prediction and abnormal splicing is near to complete. SPL_FXN and SPL_INF are ND. +6.0 in all.

## The variants section {#s-the-variants-section}

The VBC and the second allele in proband 3, as ClinVar-GKM 1.2 has them (release 2026-11-22). The VBC is a VRS Allele. c.760C\>T is a ClinVar CategoricalVariant, the subject of the VCEP's proposition, whose defining member is a VRS Allele, also here. The VBC's ClinGen Allele Registry id, CA023436, is not used as the Allele's id.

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
<td><a href="#r-ga4gh-VA.36t0axoO4ObisPehYYKzV0XgDt2dgGBG"><span class="cut" title="ga4gh:VA.36t0axoO4ObisPehYYKzV0XgDt2dgGBG">ga4gh:VA.36t0axoO4O…</span></a></td>
<td><a href="#r-svcv4.record-PVS-v17-LDLR.gnomad">svcv4.record:PVS-v17-LDLR.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-v17-LDLR.gnomad">svcv4.record:PVS-v17-LDLR.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-v17-LDLR.vep">svcv4.record:PVS-v17-LDLR.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-v17-LDLR.splice-prediction">svcv4.record:PVS-v17-LDLR.splice-prediction/value/variant</a><br />
<a href="#r-svcv4.record-LDLR.transcripts">svcv4.record:LDLR.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-v17-LDLR.splice-assays">svcv4.record:PVS-v17-LDLR.splice-assays/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-251436">clinvar:251436</a></td>
<td><a href="#r-svcv4.record-PVS-v17-LDLR.proband-3">svcv4.record:PVS-v17-LDLR.proband-3/compoundHetVariant/variant</a><br />
<a href="#r-clinvar.submission-SCV002568017.1">clinvar.submission:SCV002568017.1/proposition/subject</a><br />
<a href="#l-CLN">CLN_AFF_BIAL_RARE_CTP › affectedCaseObservation/value/secondAllele/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.J3IifVt2tshVKvTAhVxvVq32vZCLSSBu"><span class="cut" title="ga4gh:VA.J3IifVt2tshVKvTAhVxvVq32vZCLSSBu">ga4gh:VA.J3IifVt2ts…</span></a></td>
<td><a href="#r-clinvar-251436">clinvar:251436/constraints/0/allele</a><br />
<a href="#r-clinvar-251436">clinvar:251436/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance, the transcript, the disease ClinGen's dosage curation names (MONDO:0007750) and the condition the VCEP classified for. That is ClinVar's Hypercholesterolemia, familial, 1 (MedGen C0745103), which ClinVar maps to MONDO:0007750 only as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:3949, an exactMatch of HGNC:6547, so the VCEP Statement points to the HGNC concept; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-6547">HGNC:6547</a></td>
<td><a href="#r-svcv4.record-LDLR-familial-hypercholesterolemia.epidemiology">svcv4.record:LDLR-familial-hypercholesterolemia.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-LDLR.gnomad-cooccurrence">svcv4.record:LDLR.gnomad-cooccurrence/value/gene</a><br />
<a href="#r-clinvar.submission-SCV002568017.1">clinvar.submission:SCV002568017.1/proposition/geneContextQualifier</a><br />
<a href="#r-svcv4.record-LDLR-homozygous-FH.diagnostic-yield">svcv4.record:LDLR-homozygous-FH.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-v17-LDLR.vep">svcv4.record:PVS-v17-LDLR.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-LDLR.transcripts">svcv4.record:LDLR.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-LDLR.clingen-dosage">svcv4.record:LDLR.clingen-dosage/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0005439">MONDO:0005439</a></td>
<td><a href="#r-svcv4.record-LDLR-familial-hypercholesterolemia.epidemiology">svcv4.record:LDLR-familial-hypercholesterolemia.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-LDLR-homozygous-FH.diagnostic-yield">svcv4.record:LDLR-homozygous-FH.diagnostic-yield/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0032113">HP:0032113</a></td>
<td><a href="#r-svcv4.record-LDLR-familial-hypercholesterolemia.epidemiology">svcv4.record:LDLR-familial-hypercholesterolemia.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV002568017.1">clinvar.submission:SCV002568017.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000527.5">NM_000527.5</a></td>
<td><a href="#r-svcv4.record-PVS-v17-LDLR.vep">svcv4.record:PVS-v17-LDLR.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-v17-LDLR.splice-prediction">svcv4.record:PVS-v17-LDLR.splice-prediction/value/transcript</a><br />
<a href="#r-svcv4.record-LDLR.transcripts">svcv4.record:LDLR.transcripts/value/transcripts/25/refseq</a><br />
<a href="#r-svcv4.record-PVS-v17-LDLR.splice-assays">svcv4.record:PVS-v17-LDLR.splice-assays/value/transcript</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0007750">MONDO:0007750</a></td>
<td><a href="#r-svcv4.record-LDLR.clingen-dosage">svcv4.record:LDLR.clingen-dosage/value/condition</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-15983">clinvar.trait:15983</a></td>
<td><a href="#r-clinvar.submission-SCV002568017.1">clinvar.submission:SCV002568017.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: met the FH clinical criteria; an FH gene panel found no other variant. The record holds facts only. Judgments made against this VBC and MDE, such as phenotype specificity and testing extent, are on affectedCaseObservation. An attribute left out means the curator did not find or report it: the sources give no sex, age or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: as proband 1. The record holds facts only. Judgments made against this VBC and MDE, such as phenotype specificity and testing extent, are on affectedCaseObservation. An attribute left out means the curator did not find or report it: the sources give no sex, age or relatives.

Proband 3: homozygous or autosomal recessive FH with LDLc 704 mg/dl, and c.760C\>T confirmed in trans. reportedIn cites Du et al. 2016 (PMID 28028493), patient F3: the sources give no citation, but the FH VCEP's PM3 describes that patient as compound heterozygous with c.760C\>T, LDLc 18.21 mmol/l (704 mg/dl). compoundHetVariant points to the variant; its classification is on the line's data item, with the VCEP's record as source. The case model has no field for a lab value, so the LDLc is a free-text phenotype. The record holds facts only. Judgments made against this VBC and MDE, such as phenotype specificity and testing extent, are on affectedCaseObservation. An attribute left out means the curator did not find or report it: the sources give no sex, age or relatives.

The gnomAD v4.1 result: one allele in 1,613,508, in the East Asian group (1 in 44,870). subCohortFrequency holds the group, which is what SM 24 compares with the DAFT. Counts from the gnomAD browser API, 2026-11-27.

The DAFT calculator inputs, a gene–disease record every LDLR classification can cite. The DAFT itself, 0.005 × 0.06 × 0.6 ÷ 0.8 × ½ = 0.000112, stays on POP_FRQ's daft data item.

The gnomAD co-occurrence counts behind proband 3's genotype likelihood. It is a gene record, not a case one, so it is cited from secondAllele's sourceRecords.

The FH VCEP's classification of c.760C\>T, proband 3's second allele, as ClinVar-GKM 1.2 has it (release 2026-11-22). Fields are ClinVar-GKM's, trimmed as on HNF4A. The proposition points into variants and concepts.

The diagnostic yield behind LOC_PHE, a gene–phenotype record. LOC_PHE's data item carries the value used (0.60) and nonSegregationObserved, and points here.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The splice prediction behind SPL_PRD_INIT, kept apart from the VEP record, which has no splice output. The tool is a placeholder; the scores, events and predicted products are as SM 24 and the PVS tab give them.

The transcript facts behind transcriptRelevance: every LDLR protein-coding transcript in Ensembl 116, with whether it contains the VBC's position. 26 of 28 have it; the 2 that do not are short models ending before exon 9 of the MANE transcript, and transcriptRelevance lists them as not relevant.

ClinGen's dosage curation of LDLR, behind mechanismClass Established. ClinGen names MONDO:0007750 as the haploinsufficiency disease, not the MDE, so condition points to that concept.

The splice assays behind SPL_SPA. One record holds both, since the sources cite the two papers together. Each spliceAssayResult on the line is one assay.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[LDLR gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Pathogenic (illustrative), no total | Pathogenic, +13.0 |
| [CLN_AFF](#l-CLN) | Probands 1 and 2, monoallelic | +5.0: probands 1 and 2 at +1.0 each (CLN_AFF_MONO_SPEC_THOR), proband 3 at +3.0 (CLN_AFF_BIAL_RARE_CTP) |
| LOC_PHE, LOC_SEG | Not encoded | +2.0 for a yield of about 60%; LOC_SEG ND |
| [SPL](#l-SPL) | SPL as one line | +6.0: SPL_PRD +3.0 (initial +3.0 × 1.0) and SPL_SPA +3.0; SPL_FXN and SPL_INF ND |
| DAFT inputs | Allelic 0.05, locus 0.80 (PVS tab) | Allelic 0.06, locus 0.60 (SM 24); POP_FRQ 0.0 either way |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **CLN_AFF tree shape (affects HNF4A).** LDLR is the first page with monoallelic and biallelic probands together. Following the Evidence Code Mapping tab, CLN_AFF holds the case types directly, as on HNF4A. The assessment registry instead puts the CLN_AFF_MONO and CLN_AFF_BIAL subtotals (SM 4 Tables 1 and 2) between CLN_AFF and the case types. If the registry is right, both pages gain a subtotal line: HNF4A one, LDLR two.
- faf for an absent or singleton variant (affects HNF4A).\*\* At AC 1 gnomAD gives no FAF, so LDLR's alleleFrequency has no faf. HNF4A's absent variant has faf 0.0, which gnomAD does not report either. Leave faf out on HNF4A too?
- Testing coverage (affects HNF4A).\*\* The LDLR cases record coversAllGenesRelevantToMde TRUE, which is what backs testingExtent THOROUGH. The HNF4A case has only the panel name. Add the field there?
- establishedPathogenicInExon (affects HNF4A).\*\* HNF4A's transcriptRelevance sets it true from the VCEP's exon 4 variants. SM 24 does not use it for LDLR, so it is left out here, although the FH VCEP has P and LP missense variants at codon 406 in exon 9. Is the field an input to the exon-relevance matrix when the tier is All, or only when it is Most or Few?
- Leaf codes.\*\* The registry names the SPL initial-points spectra SPL_PRD_INIT_SPLICE and SPL_PRD_INIT_MECH_IMP, as it names NUL_PRD_INIT_PROT_IMP for NUL. Both pages follow the mapping tab, which uses SPL_PRD_INIT and NUL_PRD_INIT. Which is the leaf code?
- Circularity of the VBC's own VCEP classification.\*\* The FH VCEP classified the VBC Likely Pathogenic (SCV001960923.1, evaluated 2021-10-08), applying PM3 for a compound heterozygote with c.760C\>T and LDLc 18.21 mmol/l, which is 704 mg/dl: proband 3, from Du et al. 2016 (PMID 28028493). Its PS3_Moderate reads PMID 19371225 as patient lymphocyte RNA with 25-45% mutant mRNA. The SCV is left out of the evidence, as on HNF4A.
- Case citations.\*\* Proband 3's reportedIn is PMID 28028493, inferred from the match with Du et al. 2016's patient F3; SM 24 and the PVS tab cite no case reports. Probands 1 and 2 keep the \[case report\] placeholder: the VCEP's PP4 and PS4 count 2 index cases, one from the PathWest Cardiovascular Genetics Laboratory (unpublished) and one in PMID 28028493 (perhaps F3 again), so neither maps to a paper. Leave them as placeholders, drop reportedIn, or treat SM 24's probands 1 and 2 as stipulated for the exercise?
- Second allele circularity.\*\* The VCEP's Pathogenic classification of c.760C\>T (SCV002568017.1) also applies PM3 from the same proband, with the VBC as the other allele. Without PM3 it still has PVS1, PM2 and PP4, which make it Pathogenic, so circularityChecked would hold. secondAllele has no circularityChecked field; should it have one, as informativeVariant does?
- Condition match.\*\* The MDE is MONDO:0005439, familial hypercholesterolemia. The VCEP classified for ClinVar's Hypercholesterolemia, familial, 1 (MedGen C0745103), which ClinVar maps to MONDO:0007750 as a relatedMatch, and ClinGen's dosage curation names MONDO:0007750 too. This page points both records to their own conditions. Is MONDO:0007750 the same MDE for SM 4 and SM 18?
- POP_FRQ with no FAF.\*\* SM 24 compares the East Asian group allele frequency, 0.00002229, with 1.5 × DAFT. alleleFrequency has no field for it, so this page adds groupAlleleFrequency. The Evidence Data Items tab says SM 3 scores POP_FRQ 0.0 at AC 1 without a comparison. Both give 0.0 here; which rule is meant?
- DAFT inputs.\*\* SM 24 gives allelic heterogeneity 0.06 and locus heterogeneity 0.60, which give its stated DAFT of 0.000112. The PVS tab gives 0.05 and 0.80, which give 0.000125. This page uses SM 24. SM 24's Figure 17 caption says MSH2 where it means LDLR.
- LOC_PHE source.\*\* SM 24 gives a yield of about 60% without a citation; the PVS tab cites PMID 40908092. locusPhenotypeSpecificity also has no field for which proband's phenotype it was judged on (SM 24 picks proband 3, the most specific).
- Phase confidence.\*\* "Confirmed in trans" is entered as phaseConfidence HIGH. genotypeLikelihood is a number (0.000016) here; the Evidence Data Items tab types it as a string.
- Splice data items.\*\* splicePrediction has no field for the predicted RNA or protein product, and spliceAssayResult has no field for the observed one or for concordance with the prediction, which SM 12's assay path reads first. The records carry them. The papers are cited together, so neither spliceAssayResult says which paper reports it, and the RT-PCR sample is left out. The VCEP's Evidence Repository entry reads both papers as RNA assays of a heterozygous patient's EBV-transformed lymphocytes (PMID 19371225: mutant mRNA 25-45% of the total; PMID 17335829: 31 nt skipped from exon 9), with no minigene. The PVS tab's minigene may be in one of them, or the PVS tab may be wrong.
- SPL_INF ND.\*\* SM 24 gives ND because the exon 9 canonical acceptor P/LP variants have stronger predictions (acceptor loss 1.00 against the VBC's 0.43). The PVS tab gives a different reason: the P/LP variants at codon 406 act as missense. In ClinVar the canonical acceptor variants are from single submitters (no VCEP); the codon 406 missense variants are the VCEP's. Should the examined but ineligible variants be recorded on the ND line?
- Penetrance qualifier.\*\* 0.8 is entered as Typified by high penetrance (HP:4000158), as HNF4A's 0.5 was entered as moderate. Neither source names a category.
- Semidominant MOI.\*\* POP_FRQ uses the calculator's monoallelic setting, and probands 1 and 2 go to SM 4 Table 1 and proband 3 to Table 2, as SM 24 does. The older fixture asked how CLN_AFF handles a semidominant gene; SM 24 answers it this way.
- sumed, not stated in the sources: the HPO codes for the probands' phenotypes; that the co-occurrence counts are gnomAD v2 exomes (125,748 individuals). Looked up: the gnomAD v4.1 allele and group counts (gnomAD browser API); the VEP annotation and the transcripts (Ensembl 116); NM_000527.5 is MANE Select; ClinGen's dosage curation; the VCEP variant, SCV, review status and condition, and every variant's VRS Allele (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the splice predictor and its version, the case reports for probands 1 and 2. Not in the sources, so left out: sex, ages and relatives.
