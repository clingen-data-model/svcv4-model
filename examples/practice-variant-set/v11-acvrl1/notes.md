# V11 ACVRL1 c.88C>T

Benign at −7.0: HOD −7.0 (POP −6.0, CLN −1.0, LOC ND) and PFD 0.0 (MIS). Like NF1, this page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. It is the first page built around alternative-cause observations: each proband has another pathogenic LoF variant that explains the HHT, c.191delA in ACVRL1 in trans with the VBC, or one in ENG. SM 4 Table 4 gives each −0.5. The larger part of the total is the frequency: the grpmax FAF is about 49 times the DAFT built from the PVS tab's inputs, which gives POP_FRQ −6.0 and closes the affected-proband lines. The open questions say where ACVRL1 bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| ACVRL1 NM_000020.3:c.88C\>T (p.Pro30Ser) | hereditary hemorrhagic telangiectasia (MONDO:0019180), AD | PVS v11 tab; scores worked from SM 3–6, 18, 19 (November 2026 review version) | PVS-V11-ACVRL1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition Labcorp classified the second allele for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:175](#r-HGNC-175) or [\#/evidence/svcv4.record:ACVRL1-hereditary-hemorrhagic-telangiectasia.epidemiology](#r-svcv4.record-ACVRL1-hereditary-hemorrhagic-telangiectasia.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -7.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | -7.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | -6.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | -6.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | -1.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | not applicable |  |
| [CLN_ALT](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | -1.0 points |  |
| [CLN_ALTV_ONE](#l-CLN) | [CLN_ALT](#l-CLN) | count_times_points | -0.5 points | alternativeCauseObservation |
| [CLN_ALTG_ONE](#l-CLN) | [CLN_ALT](#l-CLN) | count_times_points | -0.5 points | alternativeCauseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | 0.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | 0.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | 0.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | 0.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | 0.0 points | inSilicoPrediction |
| [MIS_PRD_EXON_REL](#l-MIS) | [MIS_PRD](#l-MIS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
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

HOD sums its families: POP −6.0 and CLN −1.0, for −7.0; LOC has no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores −6.0: the grpmax FAF in gnomAD v4.1, 4.6e−4 (amr), is 49 times the DAFT of 9.4e−6, past the 15-times line. The PVS tab says to use it despite the discrepant-frequencies flag. POP_HMZ is not applicable: the MDE's penetrance is 0.80, not near 100%, and gnomAD has no homozygotes.

### CLN: Clinical observations {#l-CLN}

At POP_FRQ −6.0 the affected-proband lines do not apply, so CLN_AFF is NA. SM 3 keeps CLN_ALT open. Both probands have typical HHT and another P LoF variant: case 1 c.191delA in ACVRL1, in trans with the VBC; case 2 one in ENG. A second contributing variant would be expected to give a more severe disease, so each takes SM 4 Table 4's −0.5: CLN_ALTV_ONE and CLN_ALTG_ONE. CLN −1.0.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no segregation, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD is initial 0.0 (REVEL 0.499, band 0.291 to 0.644) × exon multiplier 1.0. MIS_FXN is ND. MIS_INF is ND: no other missense change at codon 30 is known. 0.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.007) and Pangolin predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA211326, is not used as the Allele's id. Case 1's second allele, c.191del (the PVS tab's c.191delA), is a ClinVar CategoricalVariant with its member Allele, a one-base deletion written as a ReferenceLengthExpression. Case 2's ENG variant is not named, so it is not here.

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
<td><a href="#r-ga4gh-VA.iekg0jCyDJWpNxcRskzbNsFg6-0--Gwm"><span class="cut" title="ga4gh:VA.iekg0jCyDJWpNxcRskzbNsFg6-0--Gwm">ga4gh:VA.iekg0jCyDJ…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V11-ACVRL1.gnomad">svcv4.record:PVS-V11-ACVRL1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.gnomad">svcv4.record:PVS-V11-ACVRL1.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.gnomad">svcv4.record:PVS-V11-ACVRL1.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.gnomad">svcv4.record:PVS-V11-ACVRL1.gnomad/subCohortFrequency/2/focus</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.vep">svcv4.record:PVS-V11-ACVRL1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.revel">svcv4.record:PVS-V11-ACVRL1.revel/focus</a><br />
<a href="#r-svcv4.record-ACVRL1.transcripts">svcv4.record:ACVRL1.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.spliceai">svcv4.record:PVS-V11-ACVRL1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.pangolin">svcv4.record:PVS-V11-ACVRL1.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-4709965">clinvar:4709965</a></td>
<td><a href="#r-svcv4.record-PVS-V11-ACVRL1.proband-1">svcv4.record:PVS-V11-ACVRL1.proband-1/additionalVariants/0/variant</a><br />
<a href="#r-clinvar.submission-SCV007374555.1">clinvar.submission:SCV007374555.1/proposition/subject</a><br />
<a href="#l-CLN">CLN_ALTV_ONE › alternativeCauseObservation/value/alternativeVariant/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.Uuej_KqeUdWOdcK2qggYeHZTpdpTcAq5"><span class="cut" title="ga4gh:VA.Uuej_KqeUdWOdcK2qggYeHZTpdpTcAq5">ga4gh:VA.Uuej_KqeUd…</span></a></td>
<td><a href="#r-clinvar-4709965">clinvar:4709965/constraints/0/allele</a><br />
<a href="#r-clinvar-4709965">clinvar:4709965/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Telangiectasia, hereditary hemorrhagic, type 2 (clinvar.trait:3671), the condition Labcorp classified c.191del for. ClinVar relates it to MONDO:0010880, HHT type 2, as a relatedMatch; the MDE is the broader MONDO:0019180. For the gene, ClinVar-GKM codes ncbigene:94, an exactMatch of HGNC:175, so the SCV's Statement points to the HGNC concept. Case 2's ENG gene is written inline on the records that name it.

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
<td><a href="#r-HGNC-175">HGNC:175</a></td>
<td><a href="#r-svcv4.record-PVS-V11-ACVRL1.proband-1">svcv4.record:PVS-V11-ACVRL1.proband-1/additionalVariants/0/gene</a><br />
<a href="#r-svcv4.record-ACVRL1-hereditary-hemorrhagic-telangiectasia.epidemiology">svcv4.record:ACVRL1-hereditary-hemorrhagic-telangiectasia.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.vep">svcv4.record:PVS-V11-ACVRL1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-ACVRL1.transcripts">svcv4.record:ACVRL1.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-ACVRL1.exon-expression">svcv4.record:ACVRL1.exon-expression/value/gene</a><br />
<a href="#r-svcv4.record-ACVRL1.clingen-dosage">svcv4.record:ACVRL1.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV007374555.1">clinvar.submission:SCV007374555.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a><br />
<a href="#l-CLN">CLN_ALTV_ONE › alternativeCauseObservation/value/alternativeVariant/gene</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0019180">MONDO:0019180</a></td>
<td><a href="#r-svcv4.record-PVS-V11-ACVRL1.proband-1">svcv4.record:PVS-V11-ACVRL1.proband-1/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.proband-2">svcv4.record:PVS-V11-ACVRL1.proband-2/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-ACVRL1-hereditary-hemorrhagic-telangiectasia.epidemiology">svcv4.record:ACVRL1-hereditary-hemorrhagic-telangiectasia.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-ACVRL1-hereditary-hemorrhagic-telangiectasia.epidemiology">svcv4.record:ACVRL1-hereditary-hemorrhagic-telangiectasia.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000020.3">NM_000020.3</a></td>
<td><a href="#r-svcv4.record-PVS-V11-ACVRL1.vep">svcv4.record:PVS-V11-ACVRL1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.revel">svcv4.record:PVS-V11-ACVRL1.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-ACVRL1.transcripts">svcv4.record:ACVRL1.transcripts/value/transcripts/15/refseq</a><br />
<a href="#r-svcv4.record-ACVRL1.exon-expression">svcv4.record:ACVRL1.exon-expression/value/exon/transcript</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.spliceai">svcv4.record:PVS-V11-ACVRL1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V11-ACVRL1.pangolin">svcv4.record:PVS-V11-ACVRL1.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-3671">clinvar.trait:3671</a></td>
<td><a href="#r-clinvar.submission-SCV007374555.1">clinvar.submission:SCV007374555.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Case 1: HHT, and ACVRL1 c.191delA, a Pathogenic LoF variant confirmed in trans by family testing. The curation notes call the phenotype typical HHT. reportedIn cites PMID 16752392, inferred from the HHT VCEP's summary of the VBC. The record holds facts only; phenotype severity and the second variant's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method, phenotype detail or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Case 2: HHT, and a Pathogenic LoF variant in ENG, which the PVS tab does not name. reportedIn cites PMID 32573726, inferred from the VCEP's summary. The record holds facts only; phenotype severity and the second variant's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method, phenotype detail or relatives.

The gnomAD v4.1 result from the PVS v11 tab's link, from the gnomAD browser API, 2026-11-27: 287 alleles in 1,606,178, none homozygous, highest in the Admixed American group. Exome and genome counts are shown because the site carries the discrepant-frequencies flag the PVS tab mentions.

The DAFT calculator inputs, a gene–disease record every ACVRL1 HHT classification can cite. The DAFT, 0.00025 × 0.10 × 0.60 ÷ 0.80 × ½ = 9.4e−6 (monoallelic), stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The transcript facts behind transcriptRelevance: ACVRL1's 23 protein-coding transcripts in Ensembl 116. 21 hold the VBC, in the exon matching MANE exon 3 (numbered 2 to 4 by model); ENST00000419526.7 and ENST00000942785.2 skip it.

Exon-level expression behind exonRelevanceTier All: gnomAD's pext for the VBC's exon and its neighbours. The drop across exons 3 to 5 shows the expression of the models that skip them, which the page judges not functionally equivalent.

ClinGen's dosage curation of ACVRL1: haploinsufficiency score 3, sufficient evidence, for HHT type 2. Nothing on the tree reads a mechanism class, so it is cited from the Statement for the PVS tab's LoF mechanism. Triplosensitivity (no evidence) is not used here and is left out.

The SpliceAI deltas behind SPL_PRD_INIT, all below 0.1.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Labcorp's classification of c.191del p.Gln64fs, case 1's second allele, Pathogenic, one star, as ClinVar-GKM 1.2 has it. It rests on the frameshift, absence from gnomAD and HHT patients (PMID 16752392), none of which uses the VBC. There is no VCEP record of this variant.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[ACVRL1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant, for hereditary hemorrhagic telangiectasia type 2 (ClinGen Hemostasis/Thrombosis GCEP, 2022-12-05) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), 0.0 | Benign, −7.0 |
| [POP_FRQ](#l-POP) | 0 (prevalence 1/4000, penetrance 0.80) | −6.0: grpmax FAF 4.6e−4 (amr) is 49 times the DAFT of 9.4e−6 from the PVS tab's inputs (SM 3 Figure 1); POP_HMZ NA |
| CLN_ALT, same gene | −1.0 for case 1 | −0.5: CLN_ALTV_ONE, typical HHT with c.191delA in trans (SM 4 Table 4) |
| CLN_ALT, other gene | −1.0 for case 2 | −0.5: CLN_ALTG_ONE, typical HHT with a P ENG variant (SM 4 Table 4) |
| [CLN_AFF](#l-CLN) | Not encoded | NA: the frequency gate is closed at POP_FRQ −6.0 (SM 3) |
| [MIS](#l-MIS) | 0 (REVEL 0.499) | 0.0: MIS_PRD 0.0 (REVEL band 0.291 to 0.644, × 1.0), MIS_FXN and MIS_INF ND |
| [SPL](#l-SPL) | Not scored; "splice impact none" noted under MIS | −1.0 (SpliceAI 0.007, violet path), scored and not kept |
| [LOC](#l-LOC) | Not encoded | ND: the PVS tab gives no diagnostic yield or segregation |
| Second variants | Placeholder ids | c.191delA as ClinVar's c.191del (variation 4709965), with its Labcorp SCV; the ENG variant stays a placeholder |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: POP_FRQ −6.0 (SM 3 Figure 1), CLN_ALTV_ONE and CLN_ALTG_ONE −0.5 each (SM 4 Table 4), MIS_PRD_INIT_INSILICO 0.0 (SM 6 Figure 2) and SPL_PRD_INIT −1.0 (SM 6 violet path).
- The class moves from VUS to Benign.\*\* The older fixture scored POP_FRQ 0. With the PVS tab's inputs the DAFT is 0.00025 × 0.10 × 0.60 ÷ 0.80 × ½ = 9.4e−6, and the joint grpmax FAF, 4.6e−4 (amr), is 49 times it, past the 15-times line: −6.0. Without POP_FRQ the total is −1.0, Likely benign. The two cases alone do not make the variant Benign.
- The PVS tab's DAFT inputs, and the VCEP's thresholds.\*\* SM 3 prefers a VCEP threshold where one exists. The HHT VCEP's ACVRL1 specification (CSpec v1.1) sets BS1_Supporting above 0.08% grpmax FAF, BS1 above 0.2% and BA1 at 1%; the VBC, at 0.046%, meets none, and the VCEP's own classification uses no frequency code. Read as the 1.5-times line, the VCEP's 0.08% gives POP_FRQ 0.0, opens the CLN_AFF gate (both probands still 0.0 under Table 1) and a total of −1.0, Likely benign. The page follows the PVS tab, which gives calculator inputs. The result also rests on the PVS tab's allelic heterogeneity of 0.10: with 1.0 (SM 3's choice under uncertainty) the DAFT is 9.4e−5, the FAF is 4.9 times it, POP_FRQ −1.0 and the total −2.0 (Likely benign); with both heterogeneities at 1.0 it is 3.0 times, the same −1.0 and −2.0. Which threshold should govern?
- Discrepant frequencies.\*\* gnomAD flags the site because exomes (1.7e−4) and genomes (3.0e−4) differ. The PVS tab says to use the joint grpmax FAF anyway, and the page does. Exomes alone (grpmax FAF 4.5e−4) and genomes alone (3.1e−4) are both above 15 times the DAFT (1.4e−4), so POP_FRQ is −6.0 whichever is used. The API does not return the joint flags, so the flag in qualityMeasures is from the PVS tab.
- SM 3's stop at −6.0 (as on FOXG1).\*\* SM 3 lets a VBC at 15 times the DAFT or more be classified benign without further review, if no reliable source calls it P/LP. None does: ClinVar's eight SCVs are B or LB, the HHT VCEP's among them. SM 3 also says CLN_UAF and CLN_ALT can still be used to add benign evidence, which is what this page does. Stopping at POP_FRQ would give −6.0, still Benign.
- CLN_AFF NA (affects FOXG1).\*\* At POP_FRQ −6.0, SM 3 and SM 4 Table 1 close the affected-proband lines, so CLN_AFF is NA, as on FOXG1. Had the gate been open, both probands would be 0.0 under Table 1, since another P/LP variant explains each phenotype (CLN_AFF_MONO_ALT, as on ACTC1). The total is the same.
- Case 1, which Table 4 row.\*\* The PVS tab says biallelic P variants in ACVRL1 would be expected to give a severe presentation or lethality, and case 1 has typical HHT, so it counts the case as an alternative cause (variant). That is SM 4 Table 4's second row, phenotype not more severe than expected: −0.5. The third row (−1.0, same gene only) is for a VBC carrier unaffected by an established recessive disease with age-matched penetrance above 80%, the semidominant case SM 4 illustrates with BRCA2 and Fanconi anemia. Biallelic ACVRL1 has no established disease entity and the PVS tab's penetrance is 0.80, so the row is not used; with it, CLN −1.5 and a total of −7.5, still Benign. The first row (0.0) would apply if both alleles were thought to contribute: −6.5, still Benign.
- Case 2, and which guidance governs.\*\* The PVS tab quotes the HHT VCEP: P variants in both ENG and ACVRL1 would give a complex or more severe HHT, so a typical phenotype means the ENG variant accounts for it. SM 4 sets the points: Table 4's second row, −0.5 (CLN_ALTG_ONE). SM 4 also bars CLN_ALT for an MDE in which affected people can have several genetic contributions. The VCEP's view puts HHT outside that bar: a second contribution is expected to show as a more severe disease, which is the case Table 4 is written for. So SM 4 governs the score, and the PVS tab, citing the VCEP, supplies the severity expectation SM 4 asks for; they agree. If HHT were treated as a several-contribution MDE, as HCM was on ACTC1, CLN_ALT would be NA and the total −6.0, still Benign (affects ACTC1).
- c.191delA, the second allele.\*\* ClinVar-GKM holds it as c.191del (p.Gln64fs), variation 4709965, with one SCV: Labcorp, Pathogenic, one star (2026-02-15). The HHT VCEP's summary of the VBC says the VCEP classified c.191delA as Pathogenic, but neither ClinVar nor the ClinGen Evidence Repository holds such a record (the VCEP's 25 ACVRL1 records have none at c.191). SM 4 sets no review-status bar for an alternative-cause variant; SM 19's three-star bar is for informative variants. The page cites Labcorp's SCV and records the classification as P, as the PVS tab gives it. Labcorp's P does not use the VBC, so circularityChecked is true. If SM 19's bar applied here, case 1 would not count: CLN_ALT −0.5 and a total of −6.5, still Benign. Should a bar apply? The VCEP's own BP2 asks for a P/LP call under its rules.
- The ENG variant.\*\* The PVS tab does not name it. The case record and the data item hold a placeholder; the classification is P, as the PVS tab says. ENG is Definitive for HHT type 1 (ClinGen Hemostasis/Thrombosis GCEP), which makes it another gene associated with the phenotype, as Table 4 asks. The gene is written inline as a MappableConcept, not in concepts, as MYBPC3 was on ACTC1.
- The VBC's own VCEP classification is circular.\*\* The HHT VCEP calls the VBC Likely benign (SCV004805893.1, three stars, 2024-04-06) from BP2 and BP5 only, and those two codes are these two cases: the in-trans patient from PMID 16752392 and an ENG carrier from PMID 32573726. Its REVEL reading (0.499, neither damaging nor benign) matches this page. The record is not on the tree or in the bundle, as on PAH. Should the VBC's own expert classification be cited as a check, or left out?
- Case citations.\*\* Case 1's reportedIn is PMID 16752392 (Bossler et al. 2006) and case 2's PMID 32573726 (Shovlin et al. 2020), both inferred from the VCEP's summary of the VBC. The tab cites no case reports. This follows PAH and LDLR.
- Sub-code layers.\*\* The page hangs the Table 4 cells (CLN_ALTV_ONE, CLN_ALTG_ONE) straight from CLN_ALT, as the other pages hang CLN_AFF's cells from CLN_AFF. Settled: the cells sit directly under CLN_ALT, and the same-gene or other-gene split is part of the rule, not a code.
- New data item fields (affects ACTC1).\*\* alternativeCauseObservation gains phenotypeSeverity, with the case model's value MONO_EQ_EXPECTED, and expectedIfBothContribute, the PVS tab's severity expectation; its alternativeVariant gains phase, phaseConfidence and circularityChecked. ACTC1's NA item has none of these. The case record's additionalVariants gains phase, phaseConfidence and phaseEvidence ("family testing"). Phase confidence HIGH is read from "confirmed in trans by family testing".
- The MDE and the ClinGen records.\*\* The MDE is MONDO:0019180, HHT of any gene. ACVRL1's gene-disease validity (Definitive), its dosage curation (haploinsufficiency 3) and Labcorp's SCV are all for HHT type 2 (MONDO:0010880). The PVS tab's locus heterogeneity of 0.60, ACVRL1's share of HHT, fits the broader MDE.
- MIS.\*\* REVEL 0.499 is in the band from 0.291 to below 0.644, 0.0 points. MIS_FXN is ND. MIS_INF is ND: ClinVar has, at codon 30, only c.90G\>A p.Pro30= (synonymous) and c.87_94del (a frameshift), neither a missense change, which agrees with the PVS tab. MIS 0.0 is the PFD score.
- Exon relevance.\*\* 21 of ACVRL1's 23 protein-coding models in Ensembl 116 contain the VBC's exon (MANE exon 3 of 10). The other two, ENST00000419526.7 and ENST00000942785.2, skip exons 3 to 5, most of the extracellular domain. gnomAD pext puts exons 3 to 5 near 0.62 and the exons either side near 0.80, so those models carry about a fifth of the expression in artery and lung. The page judges them not functionally equivalent (SM 18 excludes models missing many exons) and keeps All. Most (× 0.5) would change nothing here: MIS_PRD starts at 0.0 and the CLN gate is closed.
- SPL.\*\* SpliceAI's largest delta is 0.007 and Pangolin's −0.011, so the lower violet path applies: SPL_PRD_INIT −1.0, not kept, since SM 6 keeps the amino acid score when the splice score is negative. The violet caps (SPL −8.0 to 0.0) follow the October 2026 SM 6 correction in the repo's scorer; PAH's RULES used −8 to +10 for SPL (affects PAH).
- LOC_PHE ND.\*\* The PVS tab gives no diagnostic yield, so LOC_PHE is ND (SM 5), as on FOXG1. Reading the locus heterogeneity of 0.60 as ACVRL1's yield in HHT would put it in the 50% to 68% band, +2.0 by the repo scorer's inferred bands: −5.0, still Benign. Both cases' HHT is explained by another variant, so the gene match would not count for the VBC in any case.
- POP_HMZ NA.\*\* SM 3 Table 7 counts homozygotes for an AD MDE only near 100% penetrance; the PVS tab gives 0.80, and gnomAD has no homozygotes.
- Penetrance qualifier.\*\* 0.80 is entered as Typified by high penetrance (HP:4000158), as for PAH, LDLR and NF1.
- sumed, not stated in the sources: that both probands are heterozygous for the VBC; phase confidence HIGH; that the two probands are the patients the HHT VCEP cites. Looked up: gnomAD v4.1 frequency and pext (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, REVEL and transcripts (Ensembl 116); ClinGen dosage and gene-disease validity for ACVRL1 and ENG; the VRS Alleles, the VBC's SCVs and Labcorp's SCV for c.191del (ClinVar-GKM 1.2, release 2026-11-22); the HHT VCEP's records (ClinGen Evidence Repository) and its ACVRL1 specification (CSpec v1.1); the two papers' PubMed records. Left as placeholders: the ENG variant, the gene-disease validity record, the specification document. Not in the sources, so left out: sex, ages, testing methods and extent, phenotype detail, relatives and segregation, ACVRL1's diagnostic yield in HHT.
