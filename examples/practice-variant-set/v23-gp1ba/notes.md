# V23 GP1BA c.334G>A

Likely benign at −1.0: HOD −1.0 (POP −1.0; CLN and LOC no data) and PFD 0.0 (MIS). The page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. The class rests on one line. The grpmax FAF in gnomAD v4.1, 6.2e−4 (African/African American), is 2.5 times the biallelic DAFT built from the PVS tab's inputs, which gives POP_FRQ −1.0, and −1.0 is the top of the Likely benign range. Any reading that keeps the FAF under 1.5 times the DAFT, such as SM 3's binning table, gives 0.0 and VUS-Low. gnomAD has no homozygotes, so POP_HMZ is 0.0. REVEL 0.322 is in the 0.0 band, and no splice effect is predicted.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| GP1BA NM_000173.7:c.334G\>A (p.Gly112Arg) | Bernard-Soulier syndrome (MONDO:0009276), AR | PVS v23 tab; scores worked from SM 3–6, 19 (November 2026 review version) | PVS-V23-GP1BA |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:4439](#r-HGNC-4439) or [\#/evidence/svcv4.record:GP1BA-bernard-soulier-syndrome.epidemiology](#r-svcv4.record-GP1BA-bernard-soulier-syndrome.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -1.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | -1.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | -1.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | -1.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | 0.0 points | homozygoteTally |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | no data |  |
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

HOD is POP's −1.0 alone: CLN and LOC have no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores −1.0: the grpmax FAF in gnomAD v4.1, 6.2e−4 (African/African American), is 2.47 times the biallelic DAFT of 2.53e−4 built from the PVS tab's inputs, between the 1.5- and 5-times lines. POP_HMZ scores 0.0: SM 3 Table 7 applies to this AR MDE at penetrance 1.00, and gnomAD has no homozygotes. POP has no cap: −1.0.

### CLN: Clinical observations {#l-CLN}

The PVS tab says the VBC has not been seen in cases with the phenotype, so CLN is ND, with no sub-line run. POP_FRQ −1.0 leaves the frequency gate open.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD_INIT is 0.0 (REVEL 0.322, band 0.291 to 0.644). Exon relevance is skipped for a score of 0 or below, so MIS_PRD_EXON_REL is NA. MIS_FXN is ND. MIS_INF is ND: the one other change at codon 112, c.334G\>C, is a VUS. 0.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.007) and Pangolin predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA8314744, is not used as the Allele's id. No other variant is counted, so none is here.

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
<td><a href="#r-ga4gh-VA.pQwEu4MKTyDrinzyBkglXB282p2g6_DV"><span class="cut" title="ga4gh:VA.pQwEu4MKTyDrinzyBkglXB282p2g6_DV">ga4gh:VA.pQwEu4MKTy…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V23-GP1BA.gnomad">svcv4.record:PVS-V23-GP1BA.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.gnomad">svcv4.record:PVS-V23-GP1BA.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.gnomad">svcv4.record:PVS-V23-GP1BA.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.gnomad">svcv4.record:PVS-V23-GP1BA.gnomad/subCohortFrequency/2/focus</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.vep">svcv4.record:PVS-V23-GP1BA.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.revel">svcv4.record:PVS-V23-GP1BA.revel/focus</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.spliceai">svcv4.record:PVS-V23-GP1BA.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.pangolin">svcv4.record:PVS-V23-GP1BA.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript. No VCEP or other submitter record is cited, so there is no ClinVar condition concept.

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
<td><a href="#r-HGNC-4439">HGNC:4439</a></td>
<td><a href="#r-svcv4.record-GP1BA-bernard-soulier-syndrome.epidemiology">svcv4.record:GP1BA-bernard-soulier-syndrome.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.vep">svcv4.record:PVS-V23-GP1BA.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0009276">MONDO:0009276</a></td>
<td><a href="#r-svcv4.record-GP1BA-bernard-soulier-syndrome.epidemiology">svcv4.record:GP1BA-bernard-soulier-syndrome.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-GP1BA-bernard-soulier-syndrome.epidemiology">svcv4.record:GP1BA-bernard-soulier-syndrome.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000173.7">NM_000173.7</a></td>
<td><a href="#r-svcv4.record-PVS-V23-GP1BA.vep">svcv4.record:PVS-V23-GP1BA.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.revel">svcv4.record:PVS-V23-GP1BA.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.spliceai">svcv4.record:PVS-V23-GP1BA.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V23-GP1BA.pangolin">svcv4.record:PVS-V23-GP1BA.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The gnomAD v4.1 result from the PVS v23 tab's link, from the gnomAD browser API, 2026-11-27: 65 alleles in 1,613,966, 59 of them African/African American, and no homozygotes. The genomes carry a higher frequency than the exomes because they hold more African-ancestry samples; neither has a filter or flag. There is no case record: the PVS tab says the VBC has not been seen in cases with the phenotype. An attribute or record left out means the curator did not find or report it.

The DAFT calculator inputs, a gene–disease record every GP1BA BSS classification can cite. The biallelic DAFT, √(1/1,000,000) × 0.40 × √0.40 ÷ √1.00 = 2.53e−4, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The SpliceAI deltas behind SPL_PRD_INIT, all below 0.1.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[GP1BA gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal recessive, for Bernard-Soulier syndrome (ClinGen Hemostasis/Thrombosis GCEP, 2020-05-27) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), 0.0 | Likely benign, −1.0 |
| [POP_FRQ](#l-POP) | 0 (biallelic threshold) | −1.0: grpmax FAF 6.2e−4 (afr) is 2.5 times the biallelic DAFT of 2.53e−4 from the PVS tab's inputs (SM 3 Figure 1) |
| [POP_HMZ](#l-POP) | Not encoded | 0.0: SM 3 Table 7 applies (AR, penetrance 1.00); gnomAD has no homozygotes |
| [MIS](#l-MIS) | 0 (REVEL 0.322, "low") | 0.0: MIS_PRD_INIT 0.0 (REVEL band 0.291 to 0.644), exon relevance NA, MIS_FXN and MIS_INF ND |
| [SPL](#l-SPL) | Not scored; "splice impact none" noted under MIS | −1.0 (SpliceAI 0.007, violet path), scored and not kept |
| CLN, LOC | Not encoded | ND: not seen in cases; the frequency gate is open |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones to check: POP_FRQ −1.0 (SM 3 Figure 1), POP_HMZ 0.0 (SM 3 Table 7), MIS_PRD_INIT_INSILICO 0.0 (SM 6 Figure 2) and SPL_PRD_INIT −1.0 (SM 6 violet path).
- The class moves from VUS to Likely benign, on one line.\*\* With the PVS tab's inputs the biallelic DAFT is √(1/1,000,000) × 0.40 × √0.40 ÷ √1.00 = 2.53e−4. The joint grpmax FAF, 6.2e−4 (afr), is 2.47 times it, between the 1.5- and 5-times lines: −1.0. The total, −1.0, is the top of the Likely benign range (−4.0 to −1.0), so any change that takes POP_FRQ to 0.0 gives 0.0, VUS-Low. The older fixture scored POP_FRQ 0.
- Which DAFT method.\*\* SM 3's binning table for AR at 1 in 1,000,000, with penetrance rounded down to 80%, gives a DAFT of 0.00112; the FAF is 0.56 times it, POP_FRQ 0.0 and a total of 0.0 (VUS-Low). SM 3 offers binning as a check on the calculator, and as the method when an AR prevalence varies between populations. The VBC's frequency is almost all African (59 of 65 alleles); the PVS tab's prevalence is one global figure. The page follows the PVS tab's calculator inputs. Should binning govern here?
- The PVS tab's heterogeneity inputs.\*\* With allelic heterogeneity 1.0 (SM 3's choice under uncertainty) the DAFT is 6.3e−4, the FAF 0.99 times it: POP_FRQ 0.0, total 0.0 (VUS-Low). With locus heterogeneity 1.0 the DAFT is 4.0e−4, 1.56 times: still −1.0, just over the line. Penetrance 0.80 gives 2.2 times, still −1.0. Exomes alone (grpmax FAF 5.4e−4) and genomes alone (5.8e−4) both give −1.0. Are 0.40 and 0.40 sourced?
- POP_HMZ eligibility.\*\* SM 3 Table 7 counts AR homozygotes when the MDE's age-matched penetrance is near 100% and affected people are not expected in population databases. The tab gives penetrance 1.00. Bernard-Soulier syndrome is a lifelong bleeding disorder, usually diagnosed in childhood, but not lethal, so an affected adult could sit in a biobank; the page takes the condition as met. gnomAD v4.1 has no homozygotes, so the line is 0.0 either way. If it were judged ineligible it would be NA, and the total is the same. The line holds one homozygoteTally item (count 0), the Evidence Data Items name, because a count line normally holds one item per homozygote and there are none; RULES reads the count (affects AIPL1, ADA).
- CLN ND, not NA.\*\* The PVS tab says the VBC has not been seen in cases with the phenotype. At 2.5 times the DAFT the frequency gate is open (SM 3 closes CLN_AFF from 5 times), so CLN is ND, with no sub-line run, as on AIPL1. LOC_PHE and LOC_SEG are ND too: the PVS tab gives no diagnostic yield or relatives.
- MIS.\*\* REVEL 0.322 is in the band from 0.291 to below 0.644, 0.0 points (config.py, SM 6 Figure 2). SM 6 skips exon relevance when the in silico points are 0 or below, so MIS_PRD_EXON_REL is NA, as on NF1. ACVRL1 scored it × 1.0 at REVEL 0.0; the product is the same, but the two pages differ (affects ACVRL1). Both GP1BA protein-coding models in Ensembl 116 hold the VBC in exon 2, so the tier would be All in any case.
- MIS_INF ND, and the Platelet VCEP.\*\* ClinVar-GKM 1.2 has one other change at codon 112, c.334G\>C, which gives the same p.Gly112Arg. Its only SCV (SCV002569333.2, ISTH-SSC Genomics in Thrombosis and Hemostasis, KU Leuven, one star) calls it a VUS for autosomal dominant BSS type A2, a different MDE. SM 6 counts only P/LP or B/LB variants classified for the same MDE, so MIS_INF is ND. The ClinGen Platelet Disorders VCEP covers GP1BA (66 GP1BA SCVs in ClinVar-GKM) but has none at codon 112 and none for the VBC. Were c.334G\>C P for BSS, the first same-amino-acid P variant would give +4.0 and a total of +3.0 (VUS-Mid).
- SPL.\*\* SpliceAI's largest delta is 0.007 and Pangolin's −0.010, so the lower violet path applies: SPL_PRD_INIT −1.0, not kept, since SM 6 keeps the amino acid score when the splice score is negative. Had SPL been kept, the total would be −2.0, still Likely benign.
- The VBC's own ClinVar records.\*\* Three one-star SCVs, all VUS: Ambry Genetics (SCV004878731.1), Labcorp (SCV005076309.1) and GeneDx (SCV005874806.1). None is cited.
- Other GP1BA MDEs.\*\* ClinGen also curates GP1BA as Definitive for autosomal dominant platelet-type von Willebrand disease (a gain of function), and ClinVar has autosomal dominant BSS type A2. SM 3's guidance on genes with MDEs of different inheritance does not change this page, which classifies for AR BSS only. The PVS tab's LoF mechanism is not read by any line that ran, and ClinGen has no dosage curation for GP1BA, so no dosage record is cited.
- Penetrance qualifier.\*\* 1.00 is entered as Typified by complete penetrance (HP:0034950), as on AIPL1.
- sumed, not stated in the sources: that BSS meets SM 3 Table 7's second condition (it does not change the score). Looked up: gnomAD v4.1 counts, FAFs and homozygotes (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, REVEL and transcripts (Ensembl 116); the VRS Allele and the codon-112 SCVs (ClinVar-GKM 1.2, release 2026-11-22); GP1BA's gene-disease validity (ClinGen); the HGNC id and the MONDO and HPO labels. Left as placeholders: the gene-disease validity record, the specification document. Not in the sources, so left out: any proband, relatives, diagnostic yield, functional or splice assays, the source of each DAFT input.
