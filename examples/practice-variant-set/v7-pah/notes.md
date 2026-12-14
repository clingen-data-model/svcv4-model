# V7 PAH c.865G>A

Pathogenic at +12.0: HOD +6.0 (POP 0.0, CLN +2.0, LOC +4.0) and PFD +6.0 (MIS). Like NF1, this page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. It is the first autosomal recessive page: both probands are scored from SM 4's biallelic table, and the DAFT uses the calculator's biallelic setting. It is also the first page whose informative variant meets SM 19's three-star bar, and the first where circularity changes what that variant counts for. The open questions say where PAH bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| PAH NM_000277.3:c.865G\>A (p.Gly289Arg) | phenylketonuria (MONDO:0009861), AR | PVS v7 tab; scores worked from SM 3–6, 18, 19 (November 2026 review version) | PVS-V7-PAH |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the VCEP classified for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:8582](#r-HGNC-8582) or [\#/evidence/svcv4.record:PAH-phenylketonuria.epidemiology](#r-svcv4.record-PAH-phenylketonuria.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +12.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +6.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +2.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +2.0 points |  |
| [CLN_AFF_BIAL_OPEN_CTP](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +2.0 points | affectedCaseObservation ×2 |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +4.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | +4.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +6.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | +6.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +4.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | +4.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | +4.0 points | inSilicoPrediction |
| [MIS_PRD_EXON_REL](#l-MIS) | [MIS_PRD](#l-MIS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [MIS_FXN](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | classify_and_combine | no data |  |
| [MIS_INF](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +2.0 points |  |
| [MIS_INF_PLP_SAME_AA](#l-MIS) | [MIS_INF](#l-MIS) | count_times_points | +2.0 points | informativeVariant |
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

HOD sums its three families: POP 0.0, CLN +2.0 and LOC +4.0, for +6.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0. gnomAD v4.1 has one allele, which SM 3 scores 0.0; the Admixed American group frequency, 1.67e−5, is far below 1.5 × the biallelic DAFT of 0.0018.

### CLN: Clinical observations {#l-CLN}

Autosomal recessive, so both probands go to SM 4 Table 2. Each is compound heterozygous with a VCEP P/LP variant confirmed in trans: c.814G\>T p.Gly272Ter (P) and c.463C\>T p.Arg155Cys (LP). The PVS tab does not say all relevant genes were tested, so each takes the incomplete-testing row: +1.0. CLN_AFF +2.0. Both co-occurrence likelihoods are 0, which would give +3.0 each with thorough testing.

### LOC: Locus data {#l-LOC}

LOC_PHE +4.0: the PVS tab puts Phe above 120 μmol/l with BH4 deficiency excluded in the \>82% band. No segregation data, so LOC_SEG is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD is initial +4.0 (REVEL 0.98, band from 0.932) × exon multiplier 1.0. MIS_FXN is ND. MIS_INF +2.0 for c.865G\>C, the same p.Gly289Arg, counted as LP: the PAH VCEP's Pathogenic rests partly on PS1 from the VBC. +6.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.080) and Pangolin predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA386294434, is not used as the Allele's id. The informative variant (c.865G\>C) and the two second alleles (c.814G\>T, c.463C\>T) are ClinVar CategoricalVariants, each with its member Allele.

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
<td><a href="#r-ga4gh-VA.9x5EHGi_2RUkORKoYopG5fayvoyLHt1Y"><span class="cut" title="ga4gh:VA.9x5EHGi_2RUkORKoYopG5fayvoyLHt1Y">ga4gh:VA.9x5EHGi_2R…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V7-PAH.gnomad">svcv4.record:PVS-V7-PAH.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.gnomad">svcv4.record:PVS-V7-PAH.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.vep">svcv4.record:PVS-V7-PAH.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.revel">svcv4.record:PVS-V7-PAH.revel/focus</a><br />
<a href="#r-svcv4.record-PAH.transcripts">svcv4.record:PAH.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.spliceai">svcv4.record:PVS-V7-PAH.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.pangolin">svcv4.record:PVS-V7-PAH.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-102882">clinvar:102882</a></td>
<td><a href="#r-clinvar.submission-SCV000886623.2">clinvar.submission:SCV000886623.2/proposition/subject</a><br />
<a href="#l-MIS">MIS_INF_PLP_SAME_AA › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.y4DLKkoQnf4nkO4kZrlu2cuSBY9k8ra5"><span class="cut" title="ga4gh:VA.y4DLKkoQnf4nkO4kZrlu2cuSBY9k8ra5">ga4gh:VA.y4DLKkoQnf…</span></a></td>
<td><a href="#r-clinvar-102882">clinvar:102882/constraints/0/allele</a><br />
<a href="#r-clinvar-102882">clinvar:102882/members/0</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.spliceai-c865GC">svcv4.record:PVS-V7-PAH.spliceai-c865GC/focus</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-596">clinvar:596</a></td>
<td><a href="#r-svcv4.record-PVS-V7-PAH.proband-1">svcv4.record:PVS-V7-PAH.proband-1/compoundHetVariant/variant</a><br />
<a href="#r-clinvar.submission-SCV000852120.4">clinvar.submission:SCV000852120.4/proposition/subject</a><br />
<a href="#l-CLN">CLN_AFF_BIAL_OPEN_CTP › affectedCaseObservation/value/secondAllele/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.DBXk9hqiQEhptC1q9N_afIvDs1yhWYtC"><span class="cut" title="ga4gh:VA.DBXk9hqiQEhptC1q9N_afIvDs1yhWYtC">ga4gh:VA.DBXk9hqiQE…</span></a></td>
<td><a href="#r-clinvar-596">clinvar:596/constraints/0/allele</a><br />
<a href="#r-clinvar-596">clinvar:596/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-554011">clinvar:554011</a></td>
<td><a href="#r-svcv4.record-PVS-V7-PAH.proband-2">svcv4.record:PVS-V7-PAH.proband-2/compoundHetVariant/variant</a><br />
<a href="#r-clinvar.submission-SCV001448615.1">clinvar.submission:SCV001448615.1/proposition/subject</a><br />
<a href="#l-CLN">CLN_AFF_BIAL_OPEN_CTP › affectedCaseObservation/value/secondAllele/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.bPAf_6O7v-8Ih9WYVZt4wskQhUdV415a"><span class="cut" title="ga4gh:VA.bPAf_6O7v-8Ih9WYVZt4wskQhUdV415a">ga4gh:VA.bPAf_6O7v-…</span></a></td>
<td><a href="#r-clinvar-554011">clinvar:554011/constraints/0/allele</a><br />
<a href="#r-clinvar-554011">clinvar:554011/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Phenylketonuria (clinvar.trait:3795, MedGen C0031485), the condition the PAH VCEP classified for. ClinVar relates it to the MDE, MONDO:0009861, as a relatedMatch. ClinGen's dosage curation names the MDE itself. For the gene, ClinVar-GKM codes ncbigene:5053, an exactMatch of HGNC:8582, so the VCEP Statements point to the HGNC concept; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-8582">HGNC:8582</a></td>
<td><a href="#r-svcv4.record-PAH-phenylketonuria.epidemiology">svcv4.record:PAH-phenylketonuria.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PAH.gnomad-cooccurrence.plof-strong-missense">svcv4.record:PAH.gnomad-cooccurrence.plof-strong-missense/value/gene</a><br />
<a href="#r-svcv4.record-PAH.gnomad-cooccurrence.strong-missense-strong-missense">svcv4.record:PAH.gnomad-cooccurrence.strong-missense-strong-missense/value/gene</a><br />
<a href="#r-svcv4.record-PAH-hyperphenylalaninemia.diagnostic-yield">svcv4.record:PAH-hyperphenylalaninemia.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.vep">svcv4.record:PVS-V7-PAH.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-PAH.transcripts">svcv4.record:PAH.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-PAH.clingen-dosage">svcv4.record:PAH.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV000886623.2">clinvar.submission:SCV000886623.2/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV000852120.4">clinvar.submission:SCV000852120.4/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV001448615.1">clinvar.submission:SCV001448615.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0009861">MONDO:0009861</a></td>
<td><a href="#r-svcv4.record-PVS-V7-PAH.proband-1">svcv4.record:PVS-V7-PAH.proband-1/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.proband-2">svcv4.record:PVS-V7-PAH.proband-2/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PAH-phenylketonuria.epidemiology">svcv4.record:PAH-phenylketonuria.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-PAH-hyperphenylalaninemia.diagnostic-yield">svcv4.record:PAH-hyperphenylalaninemia.diagnostic-yield/value/condition</a><br />
<a href="#r-svcv4.record-PAH.clingen-dosage">svcv4.record:PAH.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-PAH-phenylketonuria.epidemiology">svcv4.record:PAH-phenylketonuria.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV000886623.2">clinvar.submission:SCV000886623.2/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV000852120.4">clinvar.submission:SCV000852120.4/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV001448615.1">clinvar.submission:SCV001448615.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000277.3">NM_000277.3</a></td>
<td><a href="#r-svcv4.record-PVS-V7-PAH.vep">svcv4.record:PVS-V7-PAH.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.revel">svcv4.record:PVS-V7-PAH.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PAH.transcripts">svcv4.record:PAH.transcripts/value/transcripts/1/refseq</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.spliceai">svcv4.record:PVS-V7-PAH.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.pangolin">svcv4.record:PVS-V7-PAH.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V7-PAH.spliceai-c865GC">svcv4.record:PVS-V7-PAH.spliceai-c865GC/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-3795">clinvar.trait:3795</a></td>
<td><a href="#r-clinvar.submission-SCV000886623.2">clinvar.submission:SCV000886623.2/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV000852120.4">clinvar.submission:SCV000852120.4/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV001448615.1">clinvar.submission:SCV001448615.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: classic PKU (Phe above 120 μmol/l, BH4 deficiency excluded) and c.814G\>T p.Gly272Ter confirmed in trans. The case model has no field for a lab value, so the Phe level is a free-text phenotype; the BH4 exclusion is in excludedDiagnoses, beside clinicalDiagnosis. reportedIn cites PMID 27121329, inferred from the PAH VCEP's summary of the VBC. The record holds facts only; phenotype specificity, testing extent and the second allele's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method, gene coverage or relatives, and does not say whether another variant was found.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: as proband 1, with c.463C\>T p.Arg155Cys confirmed in trans. The record holds facts only; phenotype specificity, testing extent and the second allele's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method, gene coverage or relatives, and does not say whether another variant was found.

The gnomAD v4.1 result: one allele in 1,613,916, from the genomes, in the Admixed American group (1 in 59,992). The exomes have no call at the site. Counts from the gnomAD browser API, 2026-11-27.

The DAFT calculator inputs, a gene–disease record every PAH classification can cite. The biallelic DAFT, √(0.0002 × 0.9 ÷ 0.8) × 0.12 = 0.0018, stays on POP_FRQ's daft data item.

The gnomAD v2.1 co-occurrence counts behind both probands' genotype likelihood: two records, one per pair of consequences (pLoF + strong missense or worse, and strong missense or worse twice), each the exact pairing. They are gene records, not case ones, so each secondAllele's item points to the row it used.

The diagnostic yield behind LOC_PHE. The PVS tab gives the band only, with no study behind it, so the record has no reportedIn.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The transcript facts behind transcriptRelevance: PAH's 13 protein-coding transcripts in Ensembl 116. The 10 that span the VBC all hold it, in the exon matching MANE exon 8 (numbered 2 to 9 by model); the other 3 are partial models that stop short of it.

ClinGen's dosage curation of PAH: score 30, a gene for an autosomal recessive phenotype, with the MDE as its disease. Nothing on the tree reads it; it is cited from the Statement for the PVS tab's LoF mechanism.

The SpliceAI deltas behind SPL_PRD_INIT, all below 0.1.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

The PAH VCEP's classification of c.865G\>C, Pathogenic, expert panel (3 stars), as ClinVar-GKM 1.2 has it. MIS_INF counts it as LP: its PS1 is the VBC, so that code is set aside, and PM3, PM2, PP4_Moderate and PP3 remain.

The PAH VCEP's classification of c.814G\>T p.Gly272Ter, proband 1's second allele: Pathogenic from PVS1, PM2 and PP4, none of which uses the VBC.

The PAH VCEP's classification of c.463C\>T p.Arg155Cys, proband 2's second allele: Likely Pathogenic. Its PM3 is the patient with the VBC, from the same paper as proband 2; without it, PM5, PM2, PP4_Moderate and PP3 still give LP.

SpliceAI for c.865G\>C: largest delta 0.048, so it acts through the amino acid change and belongs to MIS_INF, not SPL_INF.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[PAH gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Pathogenic (illustrative), +8.0, which is in the LP range | Pathogenic, +12.0 |
| [CLN_AFF](#l-CLN) | +4.0 for two biallelic probands, CONSISTENT | +2.0: CLN_AFF_BIAL_OPEN_CTP, +1.0 for each proband, because the PVS tab does not say all relevant genes were tested. Thorough testing would give CLN_AFF_BIAL_RARE_CTP, +6.0 |
| LOC_PHE, LOC_SEG | Noted as applicable, not encoded | +4.0 for Phe above 120 μmol/l with BH4 deficiency excluded (\>82%); LOC_SEG ND |
| [MIS](#l-MIS) | +4.0 (REVEL 0.98) | +6.0: MIS_PRD +4.0 (REVEL 0.98, × 1.0) and MIS_INF +2.0 (c.865G\>C, PAH VCEP, counted as LP after its PS1 from the VBC is set aside) |
| [SPL](#l-SPL) | Not scored; "no splicing impact" noted under MIS | −1.0 (SpliceAI 0.080, violet path), scored and not kept |
| [POP_FRQ](#l-POP) | 0, biallelic threshold | 0.0: one allele in gnomAD v4.1 (SM 3 scores AC 1 as 0.0); the biallelic DAFT is 0.0018 |
| Proband 2 | Summarized on the line only | Its own case record |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: CLN_AFF_BIAL_OPEN_CTP +1.0 per proband (SM 4 Table 2), MIS_INF +2.0 (SM 6 Figure 4 and SM 19), LOC_PHE +4.0 for the \>82% band (SM 5), the biallelic DAFT (SM 3) and SPL_PRD_INIT −1.0 (SM 6 violet path).
- Which Table 2 row (affects LDLR).\*\* The top two rows of SM 4 Table 2 need all relevant genes tested, a non-genetic cause unlikely and no other variant of interest. The PVS tab gives none of these: only classic PKU with BH4 deficiency excluded, which rules out the BH4 disorders biochemically but is not gene testing (and DNAJC12 deficiency, for one, has normal pterins). By the omission rule the case records leave those fields out, so this page scores the third row, CLN_AFF_BIAL_OPEN_CTP, +1.0 each (CLN_AFF +2.0, total +12.0). If the BH4 exclusion is meant to stand for a full work-up, the co-occurrence row applies: both likelihoods are 0 (below), so CLN_AFF_BIAL_RARE_CTP, +3.0 each (CLN_AFF +6.0, total +16.0). Pathogenic either way. The source paper (PMID 27121329) characterized PAH in 411 patients, which suggests single-gene testing. LDLR's proband 3 was scored THOROUGH from SM 24; NF1's probands were THOROUGH with no word on non-genetic causes.
- Co-occurrence likelihood.\*\* gnomAD v2.1 (API, dataset gnomad_r2_1) gives, at the \<0.5% cutoff, 0 in trans and 0 unphased for pLoF + strong missense or worse (proband 1) and for strong missense or worse + strong missense or worse (proband 2; c.463C\>T has REVEL 0.952). So both likelihoods are 0, well under 0.0001, despite PAH's high carrier frequency: nearly every two-variant PAH carrier in gnomAD v2 is in cis. Is a likelihood of exactly 0 acceptable, or should it be stated as an upper bound (fewer than 1 in 125,748)? The secondAllele items point to their row inside the co-occurrence record. gnomAD's REVEL cut-offs for "strong missense" are assumed to match the calibrated bands.
- Second allele circularity (affects LDLR).\*\* SM 4 says the second allele's classification must not use evidence from the VBC. c.814G\>T (VCEP P: PVS1, PM2, PP4) does not. c.463C\>T (VCEP LP: PM5, PM3, PM2, PP4_Moderate, PP3) does: its PM3 is the proband with the VBC in PMID 27121329. Without PM3 it still has three moderate codes and one supporting, so LP holds. This page adds circularityChecked true to secondAllele, which the LDLR page asked about and did not add. Keep the field, and add it to LDLR?
- MIS_INF and circularity (new).\*\* c.865G\>C gives the same p.Gly289Arg from the VBC's base. The PAH VCEP classified it Pathogenic (SCV000886623.2, expert panel, 3 stars), so it meets SM 19's review-status bar. But its PS1 is the VBC itself, and the VBC's own VCEP classification (SCV001448292.1) applies PS1 from c.865G\>C: each leans on the other. SM 19 accepts a ClinVar assertion only if circularity is avoided. Without PS1, c.865G\>C has PM3, PM2, PP4_Moderate and PP3, which is LP. This page counts it as LP, +2.0 (SM 6: +2.0 for an LP same-amino-acid variant), with classification LP and the VCEP record as source. The other readings: P at face value, +4.0 (MIS +8.0, total +14.0); or not at all, MIS_INF ND (MIS +4.0, total +10.0, still Pathogenic). Is re-weighing an expert panel's evidence without the VBC the analyst's job under SM 19? informativeVariant has no field to say the classification was re-weighed; should it?
- Other codon 289 variants.\*\* c.866G\>A p.Gly289Glu is P from Labcorp only (one star). Its Grantham distance from Gly (98) is below Arg's (125), so it would count under SM 6's second bullet if it met SM 19's bar; it does not, and its summary also leans on other variants at this residue. c.867A\>T p.Gly289= is LB (one star), a synonymous change, not a missense informative variant. Neither is on the tree. Should examined but ineligible variants be recorded, as asked on LDLR and FBN1?
- Phenotype specificity on biallelic items (affects LDLR).\*\* SM 4 says Table 2 uses one phenotype category, CONSISTENT, so both items carry CONSISTENT. LDLR's biallelic proband carries SPECIFIC. Should LDLR change, or should biallelic items leave the field out?
- testingExtent LIMITED.\*\* The data item enum is THOROUGH or LIMITED. LIMITED here means "not shown to be thorough", not "known to be limited". The code names the row OPEN (another cause still possible), which LIMITED testing leads to. Is LIMITED the right value?
- The probands' phenotype.\*\* The PVS tab says classic PKU with Phe above 120 μmol/l. 120 μmol/l is the threshold for hyperphenylalaninemia; classic PKU is usually above 1,200 μmol/l. The PAH VCEP's summary of c.463C\>T says its proband had mild HPA. This page takes the PVS tab as stipulated: clinicalDiagnosis points to the MDE, with Hyperphenylalaninemia (HP:0004923) and the Phe level as a free-text phenotype.
- BH4 exclusion in the case record.\*\* It is recorded as excludedDiagnoses, holding MONDO:0016543 (hyperphenylalaninemia due to tetrahydrobiopterin deficiency), beside clinicalDiagnosis and suspectedDiagnosis. Ruling BH4 deficiency out is part of meeting the PKU diagnostic criteria, which SM 4 Table 1's "specific" asks for. (Decided 2026-12-12; it was first entered under testing.)
- Case citations.\*\* Both probands' reportedIn is PMID 27121329 (Aldámiz-Echevarría et al. 2016), inferred from the PAH VCEP's PM3 for the VBC, which cites two patients with p.Gly272\* and p.Arg155Cys. The PVS tab cites no case reports. This follows LDLR's proband 3.
- Biallelic DAFT (new).\*\* SM 3 sends AR MDEs to the calculator's biallelic setting: the square root of prevalence × locus heterogeneity ÷ penetrance, times allelic heterogeneity (Whiffin et al. 2017). That gives √(0.0002 × 0.9 ÷ 0.8) × 0.12 = 0.0018, so 1.5 × DAFT is 0.0027. SM 3 Table 2's binned AR value at 1/5,000 and 80% is 0.0158, which matches the formula with both heterogeneities at 1. The daft data item gains an inheritance field; the earlier pages, all monoallelic, have none. Add "monoallelic" to them?
- POP_FRQ at AC 1 (affects LDLR).\*\* gnomAD v4.1 has one allele (genomes, Admixed American, 1 in 59,992), no FAF and no homozygotes. SM 3 says to score AC 1 as 0.0; the group frequency, 1.67e−5, is also far below 1.5 × DAFT. LDLR compared the group frequency with the DAFT for the same case. This page records both and scores 0.0, which keeps the CLN gate open. POP_HMZ is not run: there are no homozygotes.
- LOC_PHE for a compound heterozygote.\*\* SM 5 applies the yield points to each variant of a compound heterozygote, so the VBC gets +4.0. The PVS tab gives only the band, so the data item uses diagnosticYieldBand, as NF1 did. SM 5 writes the top band as \>83% in one place and \>82% elsewhere.
- Exon relevance.\*\* All 10 PAH protein-coding models that span the VBC hold it (exon 8 of 13 in MANE). The 3 that do not are partial models whose 3' ends lie upstream of it. That makes the tier All, so MIS_PRD_EXON_REL is × 1.0 and SM 4 Table 2's 50% reduction does not apply. VEP calls the change stop_gained on one NMD-biotype model (ENST00001071806), which is not used.
- Predictor chosen in advance.\*\* The PVS tab gives REVEL 0.98 and BayesDel 0.58; both are +4.0. The page uses REVEL, as on FBN1 and NF1.
- ClinGen dosage.\*\* PAH's haploinsufficiency score is 30 (autosomal recessive). Nothing on the tree reads a mechanism class, so the record is cited from the Statement only, as on FBN1. The PVS tab's "LoF is an established mechanism" has no other record behind it.
- Penetrance qualifier.\*\* 0.80 is entered as Typified by high penetrance (HP:4000158), as for LDLR and NF1.
- sumed, not stated in the sources: the HPO code; the MONDO code for BH4 deficiency; that the two probands are the two patients the PAH VCEP cites from PMID 27121329; that gnomAD's "strong missense" matches REVEL ≥0.932; phase confidence HIGH for "confirmed in trans". Looked up: gnomAD v4.1 counts (gnomAD API); gnomAD v2.1 co-occurrence counts (gnomAD API, gene query); SpliceAI and Pangolin scores (Broad SpliceAI Lookup); VEP, REVEL for c.463C\>T, and transcripts (Ensembl 116); ClinGen dosage; the VRS Alleles and PAH VCEP SCVs (ClinVar-GKM 1.2, release 2026-11-22); the PMID 27121329 abstract. Left as placeholders: the gene-disease validity record, the specification document. Not in the sources, so left out: sex, ages, testing method, gene coverage, whether a non-genetic cause was excluded, whether any other variant was found, relatives.
