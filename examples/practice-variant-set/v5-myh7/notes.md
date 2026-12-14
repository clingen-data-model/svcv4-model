# V5 MYH7 c.4909G>A

Likely benign at −3.0: HOD −3.0 (POP −3.0, CLN 0.0, LOC no data) and PFD 0.0 (MIS). This is the first Likely benign page, and the first where the frequency gate is closed at −3.0 rather than −6.0. The variant's filtering allele frequency in gnomAD v4.1, set by the African/African American group, is 6.4 times the DAFT, so the PVS tab's reminder takes the affected-proband and de novo lines out, and with them locus specificity. Of the three probands, only the one with dilated cardiomyopathy is still scored, as unaffected for HCM, at 0.0. The amino acid change earns nothing (REVEL 0.577) and no splice change is predicted. Like NF1, the page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. The open questions say where MYH7 bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| MYH7 NM_000257.4:c.4909G\>A (p.Ala1637Thr) | hypertrophic cardiomyopathy (MONDO:0005045), AD | PVS v5 tab; scores worked from SM 3–6, 19 (November 2026 review version) | PVS-V5-MYH7 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:7577](#r-HGNC-7577) or [\#/evidence/svcv4.record:MYH7-hypertrophic-cardiomyopathy.epidemiology](#r-svcv4.record-MYH7-hypertrophic-cardiomyopathy.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -3.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | -3.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | -3.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | -3.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | not applicable | affectedCaseObservation ×2 |
| [CLN_DNV](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | not applicable |  |
| [CLN_UAF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_UAF_DOM_LOW](#l-CLN) | [CLN_UAF](#l-CLN) | count_times_points | 0.0 points | unaffectedIndividualObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | not applicable |  |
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

HOD is POP's −3.0: CLN scores 0.0 and LOC has no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores −3.0: the grpmax FAF in gnomAD v4.1, 0.00080614 (African/African American), is 6.4 times the DAFT of 0.000125, between the 5-times and 15-times lines. POP_HMZ is not applicable: the MDE's penetrance is 0.40, not near 100%, and gnomAD has one homozygote.

### CLN: Clinical observations {#l-CLN}

At POP_FRQ −3.0 the PVS tab says the affected-proband and de novo lines do not apply, so CLN_AFF and CLN_DNV are NA. CLN_AFF still records probands 1 (unspecified cardiomyopathy) and 2 (HCM) as CONSISTENT, with the reason they are not counted. Proband 3's DCM is not consistent with HCM, so the case goes to CLN_UAF; with penetrance under 80% that gives 0.0. CLN 0.0.

### LOC: Locus data {#l-LOC}

No proband is counted under CLN_AFF, so the PVS tab says not to use locus specificity: LOC_PHE is NA. No segregation data, so LOC_SEG is ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD_INIT is 0.0 (REVEL 0.577, band 0.291 to 0.644). Exon relevance is skipped for a score of 0 or below, so MIS_PRD_EXON_REL is NA; SM 6 would not use the mechanism there anyway. MIS_FXN is ND. MIS_INF is ND: the codon's other missense change, p.Ala1637Pro, is VUS. 0.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.002) and Pangolin (−0.012) predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA015454, is not used as the Allele's id. No other variant is cited.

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
<td><a href="#r-ga4gh-VA.OwkETtZjza8vnabt7gf2HR8QAoKZbrvv"><span class="cut" title="ga4gh:VA.OwkETtZjza8vnabt7gf2HR8QAoKZbrvv">ga4gh:VA.OwkETtZjza…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V5-MYH7.gnomad">svcv4.record:PVS-V5-MYH7.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.gnomad">svcv4.record:PVS-V5-MYH7.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.gnomad">svcv4.record:PVS-V5-MYH7.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.gnomad">svcv4.record:PVS-V5-MYH7.gnomad/subCohortFrequency/2/focus</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.gnomad">svcv4.record:PVS-V5-MYH7.gnomad/subCohortFrequency/3/focus</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.vep">svcv4.record:PVS-V5-MYH7.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.revel">svcv4.record:PVS-V5-MYH7.revel/focus</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.spliceai">svcv4.record:PVS-V5-MYH7.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.pangolin">svcv4.record:PVS-V5-MYH7.pangolin/focus</a><br />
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
<td><a href="#r-HGNC-7577">HGNC:7577</a></td>
<td><a href="#r-svcv4.record-MYH7-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:MYH7-hypertrophic-cardiomyopathy.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.vep">svcv4.record:PVS-V5-MYH7.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0005045">MONDO:0005045</a></td>
<td><a href="#r-svcv4.record-MYH7-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:MYH7-hypertrophic-cardiomyopathy.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-MYH7-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:MYH7-hypertrophic-cardiomyopathy.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000257.4">NM_000257.4</a></td>
<td><a href="#r-svcv4.record-PVS-V5-MYH7.vep">svcv4.record:PVS-V5-MYH7.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.revel">svcv4.record:PVS-V5-MYH7.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.spliceai">svcv4.record:PVS-V5-MYH7.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V5-MYH7.pangolin">svcv4.record:PVS-V5-MYH7.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: a cardiomyopathy of unspecified type. No line scores it, because the frequency gate is closed; CLN_AFF records it as CONSISTENT. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: hypertrophic cardiomyopathy. Not scored, for the same reason; CLN_AFF records it as CONSISTENT. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relatives.

Proband 3: dilated cardiomyopathy, which is not consistent with HCM. CLN_UAF_DOM_LOW points to it. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relatives.

The gnomAD v4.1 result from the PVS v5 tab's link, from the gnomAD browser API, 2026-11-27: 128 alleles in 1,614,080, most of them in the African/African American group, which sets the grpmax FAF. The exome and genome FAFs are given because they fall in the same band.

The DAFT calculator inputs, a gene–disease record every MYH7 HCM classification can cite. The DAFT, 0.005 × 0.05 × 0.40 ÷ 0.40 × ½ = 0.000125 (monoallelic), stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The SpliceAI deltas behind SPL_PRD_INIT: none above 0.002, far under SM 6's 0.1 line for an unlikely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[MYH7 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Hereditary Cardiovascular Disease GCEP, 2023-07-12) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), +1.0 | Likely benign, −3.0 |
| [POP_FRQ](#l-POP) | 0 (illustrative) | −3.0: grpmax FAF 0.00080614 (afr, 74 of 74,932 alleles) is 6.4 times the DAFT of 0.000125 |
| [CLN_AFF](#l-CLN) | +1.0 for three probands (SPECIFIC, CONSISTENT, INCONSISTENT) | Not applicable: the frequency gate is closed at POP_FRQ −3.0. The HCM proband is CONSISTENT, not SPECIFIC; the DCM proband is scored under CLN_UAF at 0.0 |
| [LOC_PHE](#l-LOC) | Applicable but not scored | Not applicable, as the PVS tab instructs when no proband is counted; LOC_SEG ND |
| [MIS](#l-MIS) | REVEL and the codon VUS captured, not scored | 0.0 (REVEL 0.577), kept; MIS_INF ND (the codon's other missense is VUS) |
| [SPL](#l-SPL) | "No splicing impact" captured, not scored | −1.0 (violet path), scored and not kept |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: POP_FRQ −3.0 (SM 3 Figure 1), CLN_UAF_DOM_LOW 0.0 for the DCM proband (SM 4 Tables 1 and 5), MIS_PRD_INIT_INSILICO 0.0 (SM 6 Figure 2) and SPL_PRD_INIT −1.0 (SM 6, violet path).
- The frequency band is close to the line.\*\* The DAFT is 0.005 × 0.05 × 0.40 ÷ 0.40 × ½ = 0.000125, and the grpmax FAF, 0.00080614 (afr), is 6.4 times it: the −3.0 band runs from 5 to 15 times. Exomes alone (7.46e−4, 6.0 times) and genomes alone (7.28e−4, 5.8 times) give the same band. An allelic heterogeneity of 0.065 or more would put the FAF under 5 times, POP_FRQ −1.0, and open the gate: with the probands as below the total would be −0.5, VUS-Low, a class change. With −1.0 and no CLN points it would be −1.0, still Likely benign. The Cardiomyopathy VCEP applies BS1 at this frequency (see the circularity question).
- The gate at −3.0 (affects FOXG1).\*\* The PVS tab says the affected-proband and de novo lines do not apply at −3.0 or lower, so CLN_AFF and CLN_DNV are NA. SM 3 says much the same of the −3.0 band. SM 4 is softer: it allows Tables 1 and 2 at −3.0 if used carefully, and its Figure 1 recommends a case-control study instead. This page follows the PVS tab. Read the SM 4 way, probands 1 and 2 would be CLN_AFF_MONO_CONS_OPEN, +0.25 each (testing unknown), CLN_AFF +0.5 and a total of −2.5, still Likely benign.
- Carrying the gated probands.\*\* CLN_AFF is NA but carries an affectedCaseObservation for each of probands 1 and 2, with phenotypeSpecificity and a notCountedReason, so the judgement is not lost. FOXG1's NA line carried none, and ACTC1 asked the same of CLN_ALT. Keep the items on NA lines, or move the reason to the case record?
- Proband 1, unspecified cardiomyopathy.\*\* Judged CONSISTENT: a cardiomyopathy that is not typed does not rule HCM out, and SM 4 treats a phenotype that is not specific for the MDE as consistent. Read as NOT CONSISTENT, it would move to CLN_UAF_DOM_LOW at 0.0; the total is the same either way, and with the gate open it would lower CLN_AFF to +0.25 (−2.75).
- Proband 2, HCM (affects ACTC1).\*\* CONSISTENT, as on ACTC1: HCM is the MDE but is not specific to MYH7. The older fixture had SPECIFIC. With the gate open, SPECIFIC with testing unknown would be +0.5 rather than +0.25 (total −2.25). No change here.
- Proband 3, DCM.\*\* DCM is not consistent with HCM, so SM 4 Table 1 gives 0.0 and points to CLN_UAF. The frequency gate does not close CLN_UAF (SM 3 keeps it for benign evidence), and with penetrance 0.40, under 80%, SM 4 Table 5 gives 0.0: CLN_UAF_DOM_LOW, as on ACTC1. The PVS tab gives no age, so NA would also be defensible; the total is the same. Two cautions: MYH7 is also a Definitive gene for dilated cardiomyopathy 1S (ClinGen, 2026-03-04), which is a separate MDE (SM 21), and end-stage HCM can look dilated. Is an affected person with another phenotype "unaffected" for CLN_UAF, or should the line say so another way?
- LOC_PHE NA, and a family with NA and ND children (new).\*\* The PVS tab says locus specificity is not used if no proband is counted under CLN_AFF; none is, so LOC_PHE is NA. SM 5 itself has no such rule, but would give ND anyway: the PVS tab gives no diagnostic yield (MYH7 explains well under a third of HCM, so \<33%, 0.0, if one were given). LOC_SEG is ND. LOC is coded ND, since one child could be scored with data. FOXG1's LOC had two ND children. NA, ND or 0.0 for a parent with mixed children? The total does not change.
- POP_HMZ.\*\* gnomAD has one homozygote (an XY genome, African/African American). SM 3 Table 7 counts homozygotes for an AD MDE only when the age-matched penetrance is near 100%, and only from the second, so the line is NA, as on FOXG1. Even counted it would be 0.0.
- LoF not the mechanism, and MIS.\*\* SM 6 says the missense exon relevance step does not consider mechanism, because in silico damage can be loss or gain of function. So the PVS tab's LoF statement would not zero MIS. Here it does not arise: REVEL 0.577 is in the 0.291 to 0.644 band, 0.0, and SM 6 skips exon relevance at 0 or below, so MIS_PRD_EXON_REL is NA. The violet SPL path does not use mechanism either. LoF not being the mechanism changes no score on this page. ClinGen's haploinsufficiency score for MYH7 is 0 (no evidence, 2015).
- MIS_INF ND.\*\* The PVS tab names c.4909G\>C p.Ala1637Pro (ClinVar 525029). Both its SCVs are VUS (Labcorp for HCM; Revvity, condition not given), so it is not informative. Had it been P or LP, its Grantham distance from Ala (27) is under the VBC's (Ala to Thr, 58), so it would have counted (+2.0 or +1.0); as B or LB it would not. The codon's other changes are synonymous: c.4911C\>T (B and LB) and c.4911C\>G (LB), all one star. They predict no amino acid change, so the MIS rows do not take them, and they fail SM 19's three-star bar for SPL_INF. No P/LP or B/LB missense is recorded at codon 1637.
- Circularity: the VCEP has classified the VBC.\*\* The ClinGen Cardiomyopathy VCEP classified c.4909G\>A Likely benign for HCM (SCV000564454.7, three stars, 2026-06-06) on BS1 (FAF 0.060% in African chromosomes, gnomAD v2.1.1) and BP4. It is about the VBC itself, so it is left out of the evidence. It agrees with this page's class. ClinVar's other submitters are split between VUS (5) and LB or B (9).
- SPL caps on the violet path (affects FBN1).\*\* SM 6 caps the violet path at 0 on the positive side: SPL_PRD plus SPL_SPA −3.0 to 0, the held total with SPL_FXN −8.0 to 0, SPL_INF −8.0 to 0 and SPL −8.0 to 0, as the repo's missense_splice.py has it. FBN1's page, also violet, lists SPL −8 to +10 and SPL_PRD_SPA_FXN −8 to +9 in its RULES; its score is unaffected.
- Predictor chosen in advance.\*\* The PVS tab gives REVEL only; the page uses it, as on FBN1 and NF1. VEP's SIFT (0.03, deleterious, low confidence) and PolyPhen (0.028, benign) are not calibrated under SM 6 and are left out.
- Penetrance qualifier.\*\* 0.40 is entered as Typified by moderate penetrance (HP:4000159), as for ACTC1.
- sumed, not stated in the sources: the HPO codes ("unspecified cardiomyopathy" is HP:0001638 Cardiomyopathy); that every proband is heterozygous. Looked up: gnomAD v4.1 counts, FAF and coverage (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP (Ensembl 116); ClinGen dosage and gene-disease validity; the VBC's VRS Allele and the codon 1637 SCVs (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case reports, the gene-disease validity record. Not in the sources, so left out: sex, ages, testing method and extent, other variants found, relatives, MYH7's diagnostic yield and the REVEL version.
