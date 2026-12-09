# V18 TNNI3 c.236G>T

Likely benign at −1.0: HOD −1.0 (POP −1.0, CLN no data, LOC no data) and PFD 0.0 (MIS). The total sits on the Likely benign line, so every call below that moves a point matters. The variant's filtering allele frequency in gnomAD v4.1, set by the South Asian group, is 3.5 times the DAFT, which gives −1.0 and leaves the clinical lines open. But the only individual the PVS tab names comes from two population cohorts, the Framingham and Jackson Heart Studies, with no clinical details, so the PVS tab says to give no CLN_AFF or CLN_UAF points. SM 4 does not use individuals without phenotype data, so CLN is coded no data. The amino acid change earns nothing (REVEL 0.542) and no splice change is predicted. LoF is not the mechanism of TNNI3-related HCM, but no score on this page uses the mechanism. Like MYH7, the page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| TNNI3 NM_000363.5:c.236G\>T (p.Arg79Leu) | hypertrophic cardiomyopathy (MONDO:0005045), AD | PVS v18 tab; scores worked from SM 3–6, 19 (November 2026 review version) | PVS-V18-TNNI3 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:11947](#r-HGNC-11947) or [\#/evidence/svcv4.record:TNNI3-hypertrophic-cardiomyopathy.epidemiology](#r-svcv4.record-TNNI3-hypertrophic-cardiomyopathy.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -1.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | -1.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | -1.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | -1.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data | caseObservation |
| [CLN_UAF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data | caseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | 0.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | 0.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | 0.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | 0.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | 0.0 points | inSilicoPrediction |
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

HOD is POP's −1.0: CLN and LOC have no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores −1.0: the grpmax FAF in gnomAD v4.1, 0.00014505 (South Asian), is 3.5 times the DAFT of 0.0000417, between the 1.5-times and 5-times lines. Below 5 times, SM 3 leaves the clinical lines open. POP_HMZ is not applicable: the MDE's penetrance is 0.3, not near 100%, and gnomAD has no homozygote.

### CLN: Clinical observations {#l-CLN}

The one individual the PVS tab names is from the Framingham and Jackson Heart Study cohorts, with no clinical details, and the PVS tab says no CLN_AFF or CLN_UAF points. SM 4 uses only individuals with phenotype data and codes CLN ND when there are none. Each line keeps the case with the reason it is not counted. CLN no data.

### LOC: Locus data {#l-LOC}

No diagnostic yield is given and no phenotyped proband is counted, so LOC_PHE is ND. No segregation data, so LOC_SEG is ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD_INIT is 0.0 (REVEL 0.542, band 0.291 to 0.644). Exon relevance is skipped for a score of 0 or below, so MIS_PRD_EXON_REL is NA. MIS_FXN is ND. MIS_INF is ND: codon 79's other missense changes, p.Arg79Cys (B/LB) and p.Arg79Ser (VUS), have no classification at three stars or more. 0.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.015) and Pangolin (0.006) predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA021404, is not used as the Allele's id. No other variant is cited.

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
<td><a href="#r-ga4gh-VA.cjftcy66lxgcuYPn2gm_r-K-XSyJ4aYY"><span class="cut" title="ga4gh:VA.cjftcy66lxgcuYPn2gm_r-K-XSyJ4aYY">ga4gh:VA.cjftcy66lx…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V18-TNNI3.gnomad">svcv4.record:PVS-V18-TNNI3.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.gnomad">svcv4.record:PVS-V18-TNNI3.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.gnomad">svcv4.record:PVS-V18-TNNI3.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.gnomad">svcv4.record:PVS-V18-TNNI3.gnomad/subCohortFrequency/2/focus</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.gnomad">svcv4.record:PVS-V18-TNNI3.gnomad/subCohortFrequency/3/focus</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.vep">svcv4.record:PVS-V18-TNNI3.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.revel">svcv4.record:PVS-V18-TNNI3.revel/focus</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.spliceai">svcv4.record:PVS-V18-TNNI3.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.pangolin">svcv4.record:PVS-V18-TNNI3.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript. No VCEP classification is cited, so there is no VCEP condition.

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
<td><a href="#r-HGNC-11947">HGNC:11947</a></td>
<td><a href="#r-svcv4.record-TNNI3-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:TNNI3-hypertrophic-cardiomyopathy.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.vep">svcv4.record:PVS-V18-TNNI3.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0005045">MONDO:0005045</a></td>
<td><a href="#r-svcv4.record-TNNI3-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:TNNI3-hypertrophic-cardiomyopathy.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-TNNI3-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:TNNI3-hypertrophic-cardiomyopathy.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000363.5">NM_000363.5</a></td>
<td><a href="#r-svcv4.record-PVS-V18-TNNI3.vep">svcv4.record:PVS-V18-TNNI3.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.revel">svcv4.record:PVS-V18-TNNI3.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.spliceai">svcv4.record:PVS-V18-TNNI3.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V18-TNNI3.pangolin">svcv4.record:PVS-V18-TNNI3.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1, as the PVS tab calls the individual: the VBC was found in the Framingham and Jackson Heart Study cohorts, with no clinical details. CLN_AFF and CLN_UAF point to it, each with the reason it is not counted. The cohorts are a StudyGroup under cohort, a field the case model does not have. The record holds facts only. An attribute left out means the curator did not find or report it: the PVS tab gives no phenotype, zygosity, sex, age, testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 result from the PVS v18 tab's link, from the gnomAD browser API, 2026-11-27: 22 alleles in 1,612,416, all in exomes, 20 of them in the South Asian group, which sets the grpmax FAF. The exome FAF is given because it falls in the same band.

The DAFT calculator inputs, a gene–disease record every TNNI3 HCM classification can cite. The DAFT, 0.005 × 0.10 × 0.05 ÷ 0.3 × ½ = 4.17e−5 (monoallelic), stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The SpliceAI deltas behind SPL_PRD_INIT: none above 0.015, under SM 6's 0.1 line for an unlikely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[TNNI3 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Hypertrophic Cardiomyopathy GCEP, 2017-09-05) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), 0.0 | Likely benign, −1.0 |
| [POP_FRQ](#l-POP) | 0 (illustrative) | −1.0: grpmax FAF 0.00014505 (sas, 20 of 91,050 alleles) is 3.5 times the DAFT of 0.0000417, in the 1.5 to 5 times band |
| [POP_HMZ](#l-POP) | Not captured | NA: no homozygotes, and penetrance 0.3 is not near 100% |
| CLN_AFF, CLN_UAF | No points, no lines ("none countable") | ND, as SM 4 codes an individual with no phenotype data; the case is kept on each line with the reason it is not counted |
| [LOC](#l-LOC) | Not captured | ND: no diagnostic yield, no phenotyped proband and no relatives |
| [MIS](#l-MIS) | REVEL captured, MIS_PRD 0 | 0.0 (REVEL 0.542), kept; MIS_INF ND (codon 79's other missense changes are one-star B/LB or VUS) |
| [SPL](#l-SPL) | "No splicing impact" captured, not scored | −1.0 (violet path), scored and not kept |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: POP_FRQ −1.0 (SM 3 Figure 1), CLN ND (SM 4 Figure 1), MIS_PRD_INIT_INSILICO 0.0 (SM 6 Figure 2), MIS_INF ND (SM 6 and SM 19) and SPL_PRD_INIT −1.0 (SM 6, violet path).
- The total is on the class line.\*\* SVCv4 puts Likely benign at above −4.0 to −1.0 and VUS-Low at above −1.0 (manuscript, November 2026 review version, Table 1). At −1.0 the variant is Likely benign, and the one point that puts it there is POP_FRQ. Any call that takes that point away gives 0.0, VUS-Low, which is what the older fixture had.
- The frequency band.\*\* The DAFT is 0.005 × 0.10 × 0.05 ÷ 0.3 × ½ = 4.17e−5, and the grpmax FAF, 1.45e−4 (South Asian, 20 alleles), is 3.5 times it: the −1.0 band runs from 1.5 to 5 times. The exome FAF alone (1.53e−4, 3.7 times) gives the same band; there is no genome call. An allelic heterogeneity of 0.233 or more, a locus heterogeneity of 0.117 or more, or a penetrance of 0.129 or less would put the FAF under 1.5 times: POP_FRQ 0.0, total 0.0, VUS-Low, a class change. An allelic heterogeneity of 0.069 or less, or a penetrance of 0.431 or more, would reach 5 times: POP_FRQ −3.0, total −3.0, still Likely benign. The PVS tab's penetrance, 0.3, is lower than MYH7's 0.4 (affects MYH7: is HCM penetrance meant to differ by gene?).
- CLN: ND or NA (affects MYH7, ACTC1).\*\* The PVS tab says no CLN_AFF or CLN_UAF points for the cohort individual. SM 4 says its clinical codes are for phenotyped individuals, not for people in population data without phenotype data, and that when no individual with the VBC has phenotype data, all CLN codes are ND. So CLN_AFF, CLN_UAF and CLN are ND here. MYH7 and ACTC1 used NA, but there a rule shut a line that had data (the frequency gate; CLN_ALT for an MDE with more than one genetic cause). Here the data are missing, which is what ND says. NA would give the same total.
- Carrying the uncounted case (affects MYH7, ACTC1, FOXG1).\*\* As on MYH7's CLN_AFF and ACTC1's CLN_ALT, each ND line keeps the case with a notCountedReason. The data item is a new name, caseObservation, because the individual is neither affected nor unaffected as far as the source says, and affectedCaseObservation or unaffectedIndividualObservation would assert one. Keep items on lines that do not score, or move the reason to the case record?
- The case record (new).\*\* The PVS tab gives only the two cohorts. The record carries them as cohort, a StudyGroup, which the case model does not have (new field to ratify), and vbcExists TRUE. There is no phenotype, zygosity, sex or age, so none is entered, not even heterozygous, which earlier pages assumed for probands. The PVS tab does not name the study that reported the individual, so reportedIn is a placeholder. Should a cohort-only individual be a CaseObservation at all, or only a note on POP?
- Is the individual already in POP?\*\* SM 4 sends population-dataset individuals without phenotype data to POP_FRQ. gnomAD v4.1 has no genome call for this variant and no allele in the African/African American group, and the Jackson Heart Study is an African American cohort; whether the individual is among gnomAD's 22 alleles was not looked up. It does not change POP_FRQ, which uses gnomAD's FAF.
- LOC ND.\*\* SM 5 gives LOC_PHE ND when no diagnostic yield or phenotype specificity is available; the PVS tab gives neither, and there is no phenotyped proband to apply it to. LOC_SEG is ND (no relatives). MYH7's LOC_PHE was NA because its PVS tab said so; this tab is silent. The total is the same.
- POP_HMZ.\*\* gnomAD has no homozygote. SM 3 Table 7 counts homozygotes for an AD MDE only when the age-matched penetrance is near 100%, so the line is NA, as on MYH7. ND (no homozygotes) would also fit; the total is the same.
- LoF not the mechanism.\*\* SM 6 does not use mechanism in the missense exon relevance step, and here that step is skipped anyway: REVEL 0.542 is in the 0.291 to 0.644 band, 0.0, so MIS_PRD_EXON_REL is NA. The violet SPL path does not use mechanism either. The one place it bears is MIS_INF: SM 6 says its Grantham rules assume loss of function and may not suit a gain-of-function MDE, which TNNI3 HCM may be. With no informative variant counted it changes nothing. ClinGen's haploinsufficiency score for TNNI3 is 1 (little evidence, 2023-05-25).
- MIS_INF ND.\*\* ClinVar-GKM has two other missense changes at codon 79. c.235C\>T p.Arg79Cys (ClinVar 43367) has 18 SCVs: 5 B, 12 LB and 1 VUS (for DCM 2A), all one star or none, and none from a VCEP. c.235C\>A p.Arg79Ser (ClinVar 923055) is VUS from all three submitters. SM 19 counts an informative variant only if it was classified under SVCv4 or is three- or four-star in ClinVar, so neither counts. Had Arg79Cys qualified as B, its Grantham distance from Arg (180) is above the VBC's (Arg to Leu, 102), so SM 6's third bullet gives −2.0 (−1.0 as LB): MIS −2.0, kept over SPL −1.0, total −3.0 (−2.0 as LB), still Likely benign. No c.237 change (all synonymous) is in ClinVar. Two non-missense changes at the codon, c.235_236insT and c.218_234dup, are VUS and not MIS_INF evidence. Arg79 is not a motif residue of the kind SM 7 and SM 6 name, so no motif points.
- The VCEP and circularity.\*\* The ClinGen Cardiomyopathy VCEP (clinvar.submitter:506161) has five TNNI3 classifications in ClinVar-GKM (release 2026-11-22), at codons 106, 162 and 192. It has not classified the VBC or any other change at codon 79, so there is no VCEP record of the VBC to leave out for circularity, and none to cite. ClinVar's eight SCVs for the VBC are seven VUS and one LB (Color, 2026-02-15), none above one star.
- SPL caps on the violet path.\*\* As on MYH7: SPL_PRD plus SPL_SPA −3.0 to 0, the held total with SPL_FXN −8.0 to 0, SPL_INF −8.0 to 0 and SPL −8.0 to 0 (SM 6). SpliceAI's largest delta is 0.015 and Pangolin's 0.006, both under SM 6's 0.1 line for unlikely.
- Predictor chosen in advance.\*\* The PVS tab gives REVEL only; the page uses it, as on MYH7. VEP's SIFT (0.09, tolerated) and PolyPhen (0.076, benign) are not calibrated under SM 6 and are left out.
- Penetrance qualifier.\*\* 0.3 is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%, as for MYH7 and ACTC1.
- sumed, not stated in the sources: that the PVS tab's one individual is a single person drawn from the pooled Framingham and Jackson Heart Study data. Looked up: gnomAD v4.1 counts, FAF and coverage (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP (Ensembl 116); ClinGen dosage and gene-disease validity; the VBC's VRS Allele and the codon 79 SCVs (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the cohort study report, the gene-disease validity record. Not in the sources, so left out: the individual's phenotype, zygosity, sex, age and relatives, TNNI3's diagnostic yield, functional data and the REVEL version.
