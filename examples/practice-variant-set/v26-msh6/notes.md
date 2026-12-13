# V26 MSH6 c.107C>T

Likely benign at −2.0: HOD −1.0 (POP 0.0, CLN −1.0, LOC ND) and PFD −1.0 (MIS). The one proband has colorectal cancer and also carries the Pathogenic MSH6 c.3202C\>T p.(Arg1068\*), confirmed in trans, with no features of constitutional mismatch repair deficiency (CMMRD). SM 4 lets an alternative cause count in this semidominant setting: the proband is affected with Lynch syndrome, which the truncating variant explains, but not with CMMRD, the recessive disease two pathogenic alleles would cause. Table 4's third row gives −1.0. The same proband scores 0.0 under CLN_AFF. The frequency is under the DAFT built from the PVS tab's inputs, so POP_FRQ is 0.0, and BayesDel −0.20 gives −1.0. No SM 24 worked answer exists for this variant, so every score is worked from the SM rules (November 2026 review version) and needs checking.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| MSH6 NM_000179.3:c.107C\>T (p.Ala36Val) | Lynch syndrome (MONDO:0005835), AD | PVS v26 tab; scores worked from SM 3–6, 19 (November 2026 review version) | PVS-V26-MSH6 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition InSiGHT classified the second allele for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:7329](#r-HGNC-7329) or [\#/evidence/svcv4.record:MSH6-lynch-syndrome.epidemiology](#r-svcv4.record-MSH6-lynch-syndrome.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -2.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | -1.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | -1.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_AFF_MONO_ALT](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | 0.0 points | affectedCaseObservation |
| [CLN_ALT](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | -1.0 points |  |
| [CLN_ALTV_REC](#l-CLN) | [CLN_ALT](#l-CLN) | count_times_points | -1.0 points | alternativeCauseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | -1.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | -1.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | -1.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | -1.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | -1.0 points | inSilicoPrediction |
| [MIS_PRD_EXON_REL](#l-MIS) | [MIS_PRD](#l-MIS) | category_multiplier | not applicable |  |
| [MIS_FXN](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | classify_and_combine | no data |  |
| [MIS_INF](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | no data |  |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | -1.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | -1.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | -1.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | -1.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | -1.0 points | proteinConsequencePrediction, splicePrediction ×2 |
| [SPL_PRD_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | not applicable |  |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | no data |  |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | no data |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its families: POP 0.0 and CLN −1.0, for −1.0; LOC has no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the grpmax FAF in gnomAD v4.1, 1.45e−4 (South Asian), is 0.65 times the DAFT of 2.23e−4 built from the PVS tab's inputs, under the 1.5-times line, so the clinical lines are open. POP_HMZ is not applicable: the MDE's penetrance is 0.16, not near 100%, and gnomAD has no homozygote.

### CLN: Clinical observations {#l-CLN}

The proband has colorectal cancer and the Pathogenic c.3202C\>T in trans, with no features of CMMRD. Under SM 4 Table 1 that is 0.0 (CLN_AFF_MONO_ALT): the cancer is consistent with the MDE but explained by the other variant. Under Table 4 the proband counts as an alternative cause: unaffected by CMMRD, the recessive disease two P alleles would cause, so the third row, −1.0 (CLN_ALTV_REC). CLN −1.0.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no segregation, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD_INIT is −1.0 (BayesDel −0.20, band −0.359 to −0.179). Exon relevance is skipped for a score of 0 or below, so MIS_PRD_EXON_REL is NA. MIS_FXN is ND. MIS_INF is ND: codon 36's other missense changes have no classification at three stars or more. −1.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.005) and Pangolin (0.006) predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA007963, is not used as the Allele's id. The proband's second allele, c.3202C\>T p.Arg1068Ter (CA011916), is a ClinVar CategoricalVariant with its member Allele.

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
<td><a href="#r-ga4gh-VA.nOn4P4II6BPsHnEAkr0I2ipBExZc22FH"><span class="cut" title="ga4gh:VA.nOn4P4II6BPsHnEAkr0I2ipBExZc22FH">ga4gh:VA.nOn4P4II6B…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V26-MSH6.gnomad">svcv4.record:PVS-V26-MSH6.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.gnomad">svcv4.record:PVS-V26-MSH6.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.gnomad">svcv4.record:PVS-V26-MSH6.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.gnomad">svcv4.record:PVS-V26-MSH6.gnomad/subCohortFrequency/2/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.gnomad">svcv4.record:PVS-V26-MSH6.gnomad/subCohortFrequency/3/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.gnomad">svcv4.record:PVS-V26-MSH6.gnomad/subCohortFrequency/4/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.gnomad">svcv4.record:PVS-V26-MSH6.gnomad/subCohortFrequency/5/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.vep">svcv4.record:PVS-V26-MSH6.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.bayesdel">svcv4.record:PVS-V26-MSH6.bayesdel/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.spliceai">svcv4.record:PVS-V26-MSH6.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.pangolin">svcv4.record:PVS-V26-MSH6.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-89352">clinvar:89352</a></td>
<td><a href="#r-svcv4.record-PVS-V26-MSH6.proband-1">svcv4.record:PVS-V26-MSH6.proband-1/additionalVariants/0/variant</a><br />
<a href="#r-clinvar.submission-SCV000108028.3">clinvar.submission:SCV000108028.3/proposition/subject</a><br />
<a href="#l-CLN">CLN_ALTV_REC › alternativeCauseObservation/value/alternativeVariant/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.sXfbmd6QfQG_wITRTEOC5quY8dcfbfJ3"><span class="cut" title="ga4gh:VA.sXfbmd6QfQG_wITRTEOC5quY8dcfbfJ3">ga4gh:VA.sXfbmd6QfQ…</span></a></td>
<td><a href="#r-clinvar-89352">clinvar:89352/constraints/0/allele</a><br />
<a href="#r-clinvar-89352">clinvar:89352/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Lynch syndrome (clinvar.trait:14688), the condition InSiGHT classified c.3202C\>T for. ClinVar relates it to MONDO:0005835 as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:2956, an exactMatch of HGNC:7329, so the SCV's Statement points to the HGNC concept. CMMRD is written inline on the records that name it.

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
<td><a href="#r-HGNC-7329">HGNC:7329</a></td>
<td><a href="#r-svcv4.record-PVS-V26-MSH6.proband-1">svcv4.record:PVS-V26-MSH6.proband-1/additionalVariants/0/gene</a><br />
<a href="#r-svcv4.record-MSH6-lynch-syndrome.epidemiology">svcv4.record:MSH6-lynch-syndrome.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.vep">svcv4.record:PVS-V26-MSH6.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-MSH6.clingen-dosage">svcv4.record:MSH6.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV000108028.3">clinvar.submission:SCV000108028.3/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a><br />
<a href="#l-CLN">CLN_ALTV_REC › alternativeCauseObservation/value/alternativeVariant/gene</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0005835">MONDO:0005835</a></td>
<td><a href="#r-svcv4.record-MSH6-lynch-syndrome.epidemiology">svcv4.record:MSH6-lynch-syndrome.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-MSH6-lynch-syndrome.epidemiology">svcv4.record:MSH6-lynch-syndrome.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000179.3">NM_000179.3</a></td>
<td><a href="#r-svcv4.record-PVS-V26-MSH6.vep">svcv4.record:PVS-V26-MSH6.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.bayesdel">svcv4.record:PVS-V26-MSH6.bayesdel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.spliceai">svcv4.record:PVS-V26-MSH6.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V26-MSH6.pangolin">svcv4.record:PVS-V26-MSH6.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-14688">clinvar.trait:14688</a></td>
<td><a href="#r-clinvar.submission-SCV000108028.3">clinvar.submission:SCV000108028.3/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: colorectal cancer, and MSH6 c.3202C\>T p.(Arg1068\*), a Pathogenic truncating variant confirmed in trans, with no signs or features of CMMRD. The cancer is entered as Colon cancer (HPO has no colorectal term), and CMMRD, ruled out, as excludedDiagnoses. CLN_AFF and CLN_ALT point to it. The record holds facts only; the second variant's classification and the phenotype severity are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no age, sex, testing method, phasing method, tumour data or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 result from the PVS v26 tab's link, from the gnomAD browser API, 2026-11-27: 113 alleles in 1,610,428, none homozygous. The South Asian group sets the grpmax FAF; the East Asian and Finnish groups have similar frequencies from fewer alleles. Exome and genome FAFs are given; both are under the DAFT.

The DAFT calculator inputs, a gene–disease record every MSH6 Lynch syndrome classification can cite. The DAFT, 1/14 × 0.10 × 0.01 ÷ 0.16 × ½ = 2.23e−4 (monoallelic), stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The BayesDel score behind MIS_PRD_INIT_INSILICO: the PVS tab's −0.20, with the two dbNSFP values from VEP. The version the PVS tab used is a gap.

The SpliceAI deltas behind SPL_PRD_INIT: none above 0.005 on MANE, under SM 6's 0.1 line for an unlikely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

ClinGen's dosage curation of MSH6: haploinsufficiency score 3, sufficient evidence, for Lynch syndrome. Nothing on the tree reads a mechanism class, so it is cited from the Statement for the PVS tab's LoF mechanism. Triplosensitivity (no evidence) is not used here and is left out.

InSiGHT's classification of c.3202C\>T p.Arg1068Ter, the proband's second allele: Pathogenic, reviewed by expert panel, evaluated 2013-09-05, as ClinVar-GKM 1.2 has it. It rests on the stop codon and does not use the VBC. This is the pre-ClinGen InSiGHT panel; the ClinGen InSiGHT VCEP has no MSH6 record. The SCV names no publication, so it has no reportedIn.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[MSH6 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Hereditary Cancer GCEP, 2023-07-05) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), 0.0 | Likely benign, −2.0 |
| [POP_FRQ](#l-POP) | 0 (prevalence 1/14, penetrance 0.16) | 0.0: grpmax FAF 1.45e−4 (sas) is 0.65 times the DAFT of 2.23e−4 from the PVS tab's inputs (SM 3); POP_HMZ NA |
| CLN_ALT, same gene | −1.0, with pheno_severity MONO_EQ_EXPECTED | −1.0: CLN_ALTV_REC, phenotypeSeverity BIALLELIC_LT_EXPECTED, no CMMRD with a P variant in trans (SM 4 Table 4, third row). MONO_EQ_EXPECTED would be the −0.5 row |
| [CLN_AFF](#l-CLN) | Not encoded | 0.0: CLN_AFF_MONO_ALT, cancer consistent with the MDE and a P variant in trans (SM 4 Table 1) |
| [MIS](#l-MIS) | BayesDel −0.20 captured, MIS_PRD 0 | −1.0: BayesDel −0.20 is in the −0.359 to −0.179 band; exon relevance NA; MIS_FXN and MIS_INF ND |
| [SPL](#l-SPL) | "Splice impact none" noted under MIS | −1.0 (violet path), scored and not kept |
| [LOC](#l-LOC) | Not encoded | ND: the PVS tab gives no diagnostic yield or segregation |
| Second variant | Placeholder id (CAID:MSH6-c.3202C\>T-p.Arg1068Ter) | ClinVar variation 89352 with its VRS Allele, and InSiGHT's expert-panel SCV |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: CLN_ALTV_REC −1.0 (SM 4 Table 4), CLN_AFF_MONO_ALT 0.0 (SM 4 Table 1), POP_FRQ 0.0 (SM 3), MIS_PRD_INIT_INSILICO −1.0 (SM 6 Figure 2), MIS_INF ND (SM 6 and SM 19) and SPL_PRD_INIT −1.0 (SM 6, violet path).
- Which Table 4 row (affects ACVRL1).\*\* The PVS tab's curation note restates SM 4's semidominant use of CLN_ALT: a dominant phenotype explained by one P variant, where a second P variant in trans would give a severe biallelic disease. SM 4's example is BRCA2 with breast cancer and no Fanconi anemia, and it places that individual in Table 4's third row: phenotype not that of an established recessive disease with age-matched penetrance above 80%, same gene only, −1.0. This case fits it: CMMRD (MONDO:0010159, mismatch repair cancer syndrome 1) is Definitive, autosomal recessive, for MSH6 (ClinGen Hereditary Cancer GCEP, 2018-10-09). The page uses CLN_ALTV_REC, a registry code. The −0.5 row (phenotype not more severe than expected) gives −1.5, and the 0.0 row or NA gives −1.0; both stay Likely benign. ACVRL1 took the −0.5 row because biallelic ACVRL1 has no established disease.
- The penetrance condition.\*\* The third row asks for the recessive disease's age-matched penetrance above 80%, and the proband's age, which the PVS tab does not give. The page assumes CMMRD's penetrance is above 80% and that the proband is past the age when it would show; neither is sourced on the page (ageMatchedPenetrance is entered as an assumption). The InSiGHT VCEP's MSH6 specification (CSpec GN138, v2.0, 2026-09-09) has a similar rule, BS2 at strong: in trans with a known P variant, colorectal cancer after age 45, no CMMRD features by Aronson et al. 2022, and phase by testing parents or offspring. Without an age, that rule would not be met. Should the page require an age before using the −1.0 row? If not met, the −0.5 row gives −1.5, still Likely benign.
- Repo scorer reading (affects ACVRL1).\*\* `reference_score_cln_alt` in `scoring/hod/clinical.py` gives −1.0 for BIALLELIC_LT_EXPECTED only when the case's age_matched_penetrance is above 80%, and 0.0 otherwise. If that field is read as the MDE's penetrance (0.16 here), the scorer gives 0.0 and the total is −1.0. SM 4's row is about the recessive disease's penetrance. The case model may need a field that says whose penetrance it is.
- The second allele and circularity.\*\* c.3202C\>T (ClinVar 89352) has 37 SCVs, all Pathogenic; one is from InSiGHT at expert-panel review (SCV000108028.3, three stars, evaluated 2013-09-05, InSiGHT guidelines v1.9), on the grounds that it is a stop codon. That is the pre-ClinGen InSiGHT panel (clinvar.submitter:500189), not the ClinGen InSiGHT VCEP (clinvar.submitter:508966), which has no MSH6 record in ClinVar-GKM (release 2026-11-22). The classification does not use the VBC, so circularityChecked is true. It meets SM 19's three-star bar too, so the review-status question raised on ACVRL1 does not arise here. The InSiGHT VCEP's v2.0 PVS1 covers PTCs up to MSH6 codon 1341; codon 1068 is inside that.
- SM 4's bar on several genetic contributions (affects DICER1).\*\* SM 4 rules CLN_ALT out for an MDE whose affected people can have several genetic contributions, and DICER1 used that for breast cancer. Colorectal cancer is also heterogeneous, but SM 4's own BRCA2 example uses breast cancer in this semidominant setting, so the page reads the bar as not applying to a same-gene, in-trans case. Under the bar, CLN_ALT is NA: −1.0, still Likely benign.
- CLN_AFF 0.0 and the same proband.\*\* SM 4 Table 1 lists cancer as a phenotype consistent with, not specific for, an MDE, and gives 0.0 for an additional P/LP variant in trans in the same gene (CLN_AFF_MONO_ALT), sending the case to CLN_ALT. The one proband is on both lines, which follows SM 4. Coding CLN_AFF ND (no case contributes) gives the same total. No tumour MSI or immunohistochemistry is given, so nothing raises the phenotype to specific.
- Phenotype codes.\*\* HPO has no colorectal cancer term; the case uses Colon cancer (HP:0003003). CMMRD is entered as excludedDiagnoses with the MONDO disease (MONDO:0010159); excludedPhenotypes holds HPO features only. Phase confidence HIGH is read from "confirmed in trans"; the method is not given. Zygosity heterozygous is assumed.
- The DAFT inputs (affects MSH2).\*\* The PVS tab gives prevalence 1 in 14, which is not a Lynch syndrome prevalence; with locus heterogeneity 0.01 it reads like colorectal cancer as the phenotype with MSH6's share of it. SM 3 asks for the prevalence of the phenotype chosen to represent the MDE. The inputs give a DAFT of 1/14 × 0.10 × 0.01 ÷ 0.16 × ½ = 2.23e−4, which matches the InSiGHT VCEP's MSH6 BS1 threshold (grpmax FAF 0.00022) to two figures, so the PVS tab may have back-calculated it. The FAF, 1.45e−4, is 0.65 times it: POP_FRQ 0.0, and the CLN lines are open. With the other inputs fixed, a prevalence rarer than about 1 in 32 gives −1.0 (total −3.0, Likely benign), rarer than 1 in 107 gives −3.0 (total −5.0, Benign, a class change) and rarer than 1 in 322 gives −6.0 (total −8.0, Benign). A Lynch carrier frequency of about 1 in 279 (an outside figure, not from the sources) would give 13 times, −3.0. SM 3 prefers a VCEP threshold where one exists; read as the DAFT, the VCEP's 0.00022 gives the same 0.0.
- POP_HMZ NA.\*\* SM 3 Table 7 counts homozygotes for an AD MDE only when penetrance is near 100%; the PVS tab gives 0.16, and gnomAD has no homozygote.
- BayesDel band.\*\* SM 6 lists BayesDel among the seven calibrated predictors. Its bands come from the repo's `config.py` (MIS_PRD_INIT_INSILICO_V4), transcribed from the October SM 6 Figure 2; the November figure is an image and was not checked. −0.20 is in the band from −0.359 to below −0.179: −1.0. VEP's dbNSFP gives −0.205 (no allele frequency, the version ClinGen calibrated) and −0.247 (with allele frequency); both are in the same band. REVEL (0.184, on the −1.0 band's lower cut) and AlphaMissense (0.139) would also give −1.0, but SM 6 asks for one predictor chosen in advance, and the page uses the one the PVS tab gives. The InSiGHT VCEP uses HCI prior probabilities for PP3 and BP4, not looked up. With MIS_PRD 0.0 the total would be −1.0, still Likely benign.
- MIS_INF ND.\*\* ClinVar-GKM has four other missense changes at codon 36: p.Ala36Ser (c.106G\>T; Labcorp Benign, one star; three VUS), p.Ala36Pro (VUS), p.Ala36Asp (VUS) and p.Ala36Gly (two VUS). None is three-star or classified under SVCv4, so SM 19 counts none, which agrees with the PVS tab. Had Labcorp's Benign for p.Ala36Ser counted, its Grantham distance from Ala (99) is above the VBC's (Ala to Val, 64), so SM 6's third bullet gives −2.0: MIS −3.0 and a total of −4.0, Benign, a class change. Labcorp classified it for hereditary nonpolyposis colorectal neoplasms.
- SPL.\*\* SpliceAI's largest delta is 0.005 on MANE (0.007 on any transcript) and Pangolin's 0.006, under SM 6's 0.1 line: the violet path, −1.0. SM 6 uses the amino acid path when the splice score is negative, so MIS is kept; both are −1.0, so the choice does not change the total. Exon relevance is NA on both paths (negative points).
- The VBC's own classifications.\*\* ClinVar has 21 SCVs for c.107C\>T: 2 Benign, 10 Likely benign and 9 VUS, none from an expert panel. None is cited on the tree.
- LOC ND.\*\* The PVS tab gives no diagnostic yield and no relatives. SM 4 says tumour features such as an MSI-high, BRAF-negative tumour could inform LOC_PHE; none is given.
- Penetrance qualifier.\*\* 0.16 is entered as Typified by low penetrance (HP:4000160), as for DICER1.
- sumed, not stated in the sources: that the proband is heterozygous for the VBC; phase confidence HIGH; that CMMRD's age-matched penetrance is above 80% and the proband is past the age it would show. Looked up: gnomAD v4.1 frequency and coverage (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP and dbNSFP scores (Ensembl 116); ClinGen dosage and gene-disease validity (Lynch syndrome and CMMRD); the InSiGHT VCEP's MSH6 specification (CSpec GN138 v2.0); the VRS Alleles, the codon 36 SCVs and InSiGHT's SCV for c.3202C\>T (ClinVar-GKM 1.2, release 2026-11-22); the HPO term. Left as placeholders: the case report, the gene-disease validity record, the BayesDel publication, the specification document. Not in the sources, so left out: the proband's age and sex, the testing method and extent, how phase was confirmed, tumour MSI or immunohistochemistry, relatives, MSH6's diagnostic yield and any functional data.
