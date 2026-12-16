# PKP2 c.1379-2006C>A

VUS-Low at 0.0: HOD 0.0 (POP 0.0, CLN no data, LOC no data) and PFD 0.0 (NUL). There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. The point of the variant is its transcript. On MANE Select it is deep in intron 5; on NM_004572.4 it is a nonsense change in exon 6, an exon MANE Select does not have. The PVS tab says to assess it as a nonsense change in a gene where LoF is the established mechanism. That earns +6.0 for NMD, but SM 18 allows only the Few tier for an exon in neither MANE Select nor MANE Plus Clinical, so the points are multiplied by zero. The splice candidate (SpliceAI 0.277) ends the same way. The one individual has suspected ARVC, not a clinical diagnosis, and the PVS tab says not to count the case. The open questions give the total each other reading would give.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| PKP2 NM_001005242.3:c.1379-2006C\>A (NM_004572.4:c.1481C\>A, p.Ser494Ter, on an alternative transcript) | arrhythmogenic right ventricular cardiomyopathy (MONDO:0016587), AD | the PVS tab (pkp2); scores worked from SM 3–5, 8, 12, 18, 19 (November 2026 review version) | PVS-PKP2 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the MANE Select transcript and NM_004572.4, the transcript with the extra exon. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:9024](#r-HGNC-9024) or [\#/evidence/svcv4.record:PKP2-arrhythmogenic-right-ventricular-cardiomyopathy.epidemiology](#r-svcv4.record-PKP2-arrhythmogenic-right-ventricular-cardiomyopathy.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | 0.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data | caseObservation |
| [CLN_UAF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data |  |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data | caseObservation |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | 0.0 points | variantConsequence ×2 |
| [NUL](#l-NUL) | [PFD](#l-PFD) | sum_with_cap | 0.0 points |  |
| [NUL_PRD_FXN](#l-NUL) | [NUL](#l-NUL) | sum_with_cap | 0.0 points |  |
| [NUL_PRD](#l-NUL) | [NUL_PRD_FXN](#l-NUL) | product | 0.0 points |  |
| [NUL_PRD_INIT](#l-NUL) | [NUL_PRD](#l-NUL) | value_by_path | +6.0 points | proteinConsequencePrediction |
| [PRD_MECH_EXON_REL](#l-NUL) | [NUL_PRD](#l-NUL) | category_multiplier | multiplier 0.0 | transcriptRelevance |
| [NUL_FXN](#l-NUL) | [NUL_PRD_FXN](#l-NUL) | classify_and_combine | no data |  |
| [NUL_INF](#l-NUL) | [NUL](#l-NUL) | sum_with_cap | no data |  |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | 0.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | 0.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | 0.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | 0.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | +3.0 points | proteinConsequencePrediction, splicePrediction ×2 |
| [PRD_MECH_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | multiplier 0.0 | transcriptRelevance |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | no data |  |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | no data |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN no data and LOC no data, for 0.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: one allele in gnomAD v4.1, so no FAF; the group frequency, 2.85e−6, is far under the DAFT of 0.001. POP_HMZ is NA: SM 3 counts homozygotes for an AD MDE only at near-100% penetrance, and the PVS tab gives 0.30.

### CLN: Clinical observations {#l-CLN}

The one individual has suspected ARVC, not a clinical diagnosis, and the PVS tab says the case is not counted in CLN_AFF. CLN_AFF keeps the case with that reason and is ND. No unaffected individual is reported, so CLN_UAF is ND. CLN no data.

### LOC: Locus data {#l-LOC}

The PVS tab says the case is not counted in LOC_PHE either, so LOC_PHE keeps it with the reason and is ND. No relatives: LOC_SEG ND. LOC no data.

## PFD: predictive and functional data {#l-PFD}

variantConsequence is given twice, one per transcript: intronic on MANE Select, which makes SPL a candidate, and nonsense on NM_004572.4, which makes NUL one. Both score 0.0; NUL is kept, as the PVS tab directs. Each candidate is shown in its own section below.

### NUL: A null VBC: the protein is lost {#l-NUL}

On NM_004572.4 the stop codon is in exon 6 of 14, 1,094 nt before the last exon junction, so NMD is predicted: SM 8's yellow path, NUL_PRD_INIT +6.0. LoF is the established mechanism, but exon 6 is in neither MANE Select nor MANE Plus Clinical, and SM 18 then allows only Few: × 0.0, so NUL_PRD is 0.0. NUL_FXN is ND. NUL_INF is ND: the exon's LoF variants are one-star calls at most. NUL 0.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

Scored, not kept. On MANE Select the VBC is intronic, and SpliceAI's largest delta, a donor gain of 0.277 3 nt away, is over SM 12's 0.2 line. The new donor would shorten the extra exon by 32 nt, a frameshift with NMD predicted in transcripts that keep it: SM 12's yellow path, +3.0. The exon is the same Few exon, × 0.0, so SPL_PRD is 0.0. SPL_SPA, SPL_FXN and SPL_INF are ND. SPL 0.0.

## The variants section {#s-the-variants-section}

The VBC as a VRS Allele. ClinVar has a different change at this base (G\>A), not this one, so the Allele is computed here rather than taken from ClinVar-GKM: the G at g.32843211 becomes T, written as a LiteralSequenceExpression. It is the same Allele whichever transcript names it. Its ClinGen Allele Registry id, CA384368604, is not used as the Allele's id. There are no other variants: the ClinVar variants in the summary record are named by id only.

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
<td><a href="#r-ga4gh-VA.qw7EkiYEzBMcH6xv0VLvtGw72RT6uzK6"><span class="cut" title="ga4gh:VA.qw7EkiYEzBMcH6xv0VLvtGw72RT6uzK6">ga4gh:VA.qw7EkiYEzB…</span></a></td>
<td><a href="#r-svcv4.record-PVS-PKP2.gnomad">svcv4.record:PVS-PKP2.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-PKP2.gnomad">svcv4.record:PVS-PKP2.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-PKP2.gnomad">svcv4.record:PVS-PKP2.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-PKP2.vep">svcv4.record:PVS-PKP2.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-PKP2.spliceai">svcv4.record:PVS-PKP2.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-PKP2.pangolin">svcv4.record:PVS-PKP2.pangolin/focus</a><br />
<a href="#r-svcv4.record-PKP2.transcripts">svcv4.record:PKP2.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance, the MANE Select transcript (the Statement's transcriptQualifier), and NM_004572.4, the transcript where the VBC is a nonsense change. The NUL and SPL items, the second variantConsequence and the transcript set point to it.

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
<td><a href="#r-HGNC-9024">HGNC:9024</a></td>
<td><a href="#r-svcv4.record-PKP2-arrhythmogenic-right-ventricular-cardiomyopathy.epidemiology">svcv4.record:PKP2-arrhythmogenic-right-ventricular-cardiomyopathy.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-PKP2.vep">svcv4.record:PVS-PKP2.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-PVS-PKP2.vep">svcv4.record:PVS-PKP2.vep/value/transcriptConsequences/1/gene</a><br />
<a href="#r-svcv4.record-PKP2.transcripts">svcv4.record:PKP2.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-PKP2.exon-expression">svcv4.record:PKP2.exon-expression/value/gene</a><br />
<a href="#r-svcv4.record-PKP2.clinvar-alt-exon-variants">svcv4.record:PKP2.clinvar-alt-exon-variants/value/gene</a><br />
<a href="#r-svcv4.record-PKP2.clingen-dosage">svcv4.record:PKP2.clingen-dosage/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0016587">MONDO:0016587</a></td>
<td><a href="#r-svcv4.record-PVS-PKP2.proband-1">svcv4.record:PVS-PKP2.proband-1/suspectedDiagnosis</a><br />
<a href="#r-svcv4.record-PKP2-arrhythmogenic-right-ventricular-cardiomyopathy.epidemiology">svcv4.record:PKP2-arrhythmogenic-right-ventricular-cardiomyopathy.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-PKP2.clingen-dosage">svcv4.record:PKP2.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-PKP2-arrhythmogenic-right-ventricular-cardiomyopathy.epidemiology">svcv4.record:PKP2-arrhythmogenic-right-ventricular-cardiomyopathy.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_001005242.3">NM_001005242.3</a></td>
<td><a href="#r-svcv4.record-PVS-PKP2.vep">svcv4.record:PVS-PKP2.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-PKP2.spliceai">svcv4.record:PVS-PKP2.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-PKP2.pangolin">svcv4.record:PVS-PKP2.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PKP2.transcripts">svcv4.record:PKP2.transcripts/value/transcripts/6/refseq</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a><br />
<a href="#l-NUL">PRD_MECH_EXON_REL › transcriptRelevance/value/diseaseRelevantTranscripts/0/transcript</a><br />
<a href="#l-SPL">PRD_MECH_EXON_REL › transcriptRelevance/value/diseaseRelevantTranscripts/0/transcript</a></td>
</tr>
<tr>
<td><a href="#r-NM_004572.4">NM_004572.4</a></td>
<td><a href="#r-svcv4.record-PVS-PKP2.vep">svcv4.record:PVS-PKP2.vep/value/transcriptConsequences/1/transcript</a><br />
<a href="#r-svcv4.record-PKP2.transcripts">svcv4.record:PKP2.transcripts/value/transcripts/0/refseq</a><br />
<a href="#r-svcv4.record-PKP2.exon-expression">svcv4.record:PKP2.exon-expression/value/exon/transcript</a><br />
<a href="#r-svcv4.record-PKP2.clinvar-alt-exon-variants">svcv4.record:PKP2.clinvar-alt-exon-variants/value/transcript</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a><br />
<a href="#l-NUL">NUL_PRD_INIT › proteinConsequencePrediction/value/transcript</a><br />
<a href="#l-SPL">SPL_PRD_INIT › proteinConsequencePrediction/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The one individual: the VBC found in someone with suspected ARVC. The record carries the suspicion as suspectedDiagnosis, pointing to the MDE, a field the case model does not have. CLN_AFF and LOC_PHE point to it, each with the reason it is not counted. The record holds facts only; why the case is not counted is on the lines' data items. An attribute left out means the curator did not find or report it: the PVS tab gives no zygosity, sex, age, phenotypes, testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 query from the PVS tab: one allele, in an exome, non-Finnish European. gnomAD gives no FAF at AC 1, so POP_FRQ compares the group frequency with the DAFT. qualityMeasures shows the poor exome coverage at this deep intronic site; the genomes cover it and have no allele.

The DAFT calculator inputs, a gene–disease record every PKP2 ARVC classification can cite. The monoallelic DAFT, 1/1,000 × 1.00 × 0.60 ÷ 0.30 × ½ = 0.001, stays on POP_FRQ's daft data item.

The annotation behind both variantConsequence items and NUL's proteinConsequencePrediction. Release 116 from Ensembl's REST service, on RefSeq transcripts; only MANE Select and NM_004572.4 are shown. VEP gives no NMD call; the stop codon was placed from the Ensembl CDS.

The SpliceAI deltas behind SPL's yellow path: a donor gain of 0.277, over SM 12's 0.2 line, and a smaller loss at the extra exon's own donor. The REF and ALT scores show how weak that exon's sites are to begin with.

The Pangolin scores, a second predictor agreeing with SpliceAI on the same two positions.

The transcript facts behind transcriptRelevance: PKP2's 14 protein-coding transcripts in Ensembl 116. 1 holds the VBC: ENST00000070846.12, which matches NM_004572.4, in its exon 6. MANE Select (ENST00000340811.9) and every other model skip that exon.

Exon-level expression behind exonRelevanceTier Few: gnomAD's pext for the extra exon is 0.002 in heart left ventricle, so almost none of PKP2's expression there includes it, against 0.71 for the MANE exons. GTEx puts ENST00000070846 at 0.13 TPM in left ventricle. The exon overlaps an Alu element.

What ClinVar holds for the extra exon, as counts from ClinVar-GKM 1.2: mostly VUS and B/LB calls, all one star at most. lofInVbcExon lists its nonsense and frameshift variants. Six have a P or LP submission, four of them alongside VUS ones. It backs transcriptRelevance and the NUL_INF ND judgement.

ClinGen's dosage curation of PKP2: haploinsufficiency score 3, sufficient evidence, with ARVC as its disease. With the PVS tab and the Definitive gene-disease validity, it is behind mechanismClass Established.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[PKP2 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Arrhythmogenic Right Ventricular Cardiomyopathy GCEP, 2018-03-08) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), 0.0 | VUS-Low, 0.0 |
| [POP_FRQ](#l-POP) | 0, from prevalence and penetrance | 0.0: one allele in gnomAD v4.1 (no FAF), against a DAFT of 0.001; POP_HMZ NA |
| [NUL](#l-NUL) | 0.0, "LoF weight is uncertain" | 0.0: NUL_PRD_INIT +6.0 (SM 8 yellow path, on NM_004572.4) × 0.0 (SM 18: exon not in MANE Select, so Few); NUL_FXN and NUL_INF ND |
| [SPL](#l-SPL) | Not considered | 0.0, scored and not kept: SM 12 yellow path +3.0 × 0.0 (the same exon); SPA, FXN, INF ND |
| CLN, LOC | Not encoded ("no countable case") | ND: the suspected-ARVC case is kept on CLN_AFF and LOC_PHE with the reason it is not counted |
| Open question 1 | Transcript context as NUL, CDS or a separate concept? | Handled inside NUL and SPL, by SM 18's exon-relevance multiplier |
| VBC | Placeholder CAID | A VRS Allele computed here; ClinVar has no record of it |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: PRD_MECH_EXON_REL and PRD_MECH_EXON_REL × 0.0 (SM 18), NUL_INF ND (SM 8 and SM 19), the SPL path and its +3.0 (SM 12), CLN_AFF and LOC_PHE ND (SM 4, SM 5 and the PVS tab), POP_FRQ 0.0 (SM 3) and POP_HMZ NA (SM 3 Table 7). NUL_PRD_INIT +6.0 follows SM 8's yellow path directly, once the variant is read on NM_004572.4.
- Exon relevance: Few, by SM 18's MANE rule (affects TRDN).\*\* SM 18 says an exon in neither MANE Select nor MANE Plus Clinical takes only the Few tier. NM_004572.4 exon 6 is in neither (VEP 116 flags no MANE Plus Clinical transcript for PKP2), so × 0.0, whatever the mechanism. The data agree: in Ensembl 116 only ENST00000070846 of 14 protein-coding models has the exon; gnomAD pext for it is 0.002 in heart left ventricle against 0.71 for the MANE exons; GTEx has ENST00000070846 at 0.13 TPM in left ventricle against 44.3 for MANE Select. The exon is mostly an Alu element. TRDN reached Few by SM 18's named example; this page reaches it by the MANE rule, and sets exonKnownIrrelevant false, since no source names this exon. Other reading: All (× 1.0) gives NUL +6.0 and a total of +6.0 (Likely pathogenic). Most is not open to an exon outside MANE Select.
- NUL_INF ND, and ClinVar's one-star LoF calls in this exon.\*\* SM 8 counts other NMD-predicted variants in the VBC's own exon. ClinVar-GKM 1.2 has 9 nonsense or frameshift variants there (and one deletion across the exon's acceptor). None is classified by a VCEP, and no PKP2 submission is above one star, so none meets SM 19's three-star bar: NUL_INF ND. The Cardiomyopathy VCEP has no PKP2 classifications (it covers sarcomere genes). Six have a P or LP submission: p.Gln499Ter and a 41-nt deletion (P, one lab each, Labcorp) and four with P or LP among VUS submissions (p.Arg466Ter, p.Arg497Ter, the 5-nt deletion c.1379-2047_1379-2043del, the 2-nt duplication). Counting the two uncontested P variants gives NUL_INF +3.0 and a total of +3.0 (VUS-Mid); counting all six gives +7.0 and a total of +7.0 (Likely pathogenic). SM 18 says P/LP variants in an exon scored Few contradict that score, and both should be re-examined. Here the one-star calls look like the error SM 18 warns about: NM_004572 is the LRG_398 transcript, so labs may have read these as ordinary nonsense changes.
- The deep-intronic MANE consequence as an SPL candidate (new).\*\* On MANE Select the VBC is intronic, so SM 12 applies. SpliceAI's largest delta (4,999 bp window, unmasked) is a donor gain of 0.277, 3 nt from the VBC, over SM 12's 0.2 line for a likely change. Pangolin agrees (gain 0.298, loss −0.216). All the deltas sit on the extra exon: the new donor would cut it to 100 nt and the old donor weakens. In a transcript that keeps the exon that is a frameshift with NMD predicted, so this page takes SM 12's yellow path, +3.0, and SM 18's Few tier for the exon it affects, × 0.0: SPL 0.0. Other readings: SM 12's blue path for a likely score with an unclear outcome gives SPL_PRD 0.0 and the same total. Reading it as a new 100-nt pseudoexon in MANE Select (acceptor 0.41, donor 0.28 after the change; out of frame, NMD predicted) with the All tier gives SPL +3.0, which PFD would keep: a total of +3.0 (VUS-Mid). The acceptor gain is only 0.064, so this page does not read it as new inclusion.
- Which candidate PFD keeps.\*\* The manuscript's PFD rule takes the higher of the native (here NUL) and the splice (SPL) score. Both are 0.0. PFD selects NUL (its evidenceOutcome names NUL) because the PVS tab says to assess the variant as a nonsense change; selecting SPL instead gives the same total. Is there a tie rule?
- Two variantConsequence items (new).\*\* The PFD line carries one per transcript: intronic on MANE Select (entry workflow intronic) and nonsense on NM_004572.4 (entry workflow nonsense). Earlier pages carry one. The NUL and SPL proteinConsequencePrediction items name the transcript they were worked on (a new field there). One item with a list of consequences instead?
- Transcript for the Statement.\*\* transcriptQualifier is NM_001005242.3, MANE Select, as the manuscript recommends for reporting; NM_004572.4 is a second transcript concept, cited where the NUL path is worked. The VRS Allele is genomic, so it does not depend on the choice. The VBC is c.1379-2006C\>A on MANE Select and c.1481C\>A p.(Ser494Ter) on NM_004572.4. Using NM_004572.4 as transcriptQualifier changes no score: SM 18 asks about disease relevance, not the reporting transcript.
- Exon count.\*\* The PVS tab says exon 6 of 10. VEP 116 and Ensembl give NM_004572.4 14 exons, with the VBC in exon 6; the 10-exon model with the same c.1481C\>A p.Ser494Ter is NM_001407157.1. This page uses 6/14. Which transcript did the PVS tab mean?
- Mechanism Established.\*\* ClinGen ARVC GCEP Definitive (AD, 2018), haploinsufficiency score 3 for ARVC, and the PVS tab. The tier alone sets the multiplier to 0.0 here, so the mechanism does not change the total.
- CLN_AFF and LOC_PHE ND, with the case kept (affects TNNI3).\*\* The PVS tab says a case with suspected ARVC and no clinical diagnosis is not counted in CLN_AFF, so not in LOC_PHE either. As on TNNI3, each ND line keeps the case with a notCountedReason; CLN_UAF is ND with nothing on it, since the individual is not unaffected. Other reading: counting the individual as CONSISTENT in SM 4 Table 1 (+0.25 or +0.5) still gives 0.0, because Table 1 awards points only when the VBC's exon is in All relevant transcripts. Ignoring that limit, +0.25 gives a total of +0.25 (VUS-Low). LOC_PHE would need a diagnostic yield, which the PVS tab does not give.
- Suspected diagnosis.\*\* The case record carries suspectedDiagnosis, pointing to the MDE, for "suspected ARVC"; NF1, PAH and others use clinicalDiagnosis for a stated diagnosis. Decided 2026-12-12: keep the separate field (ANO5 now uses it too), since SM 4 Table 1 turns on whether the diagnostic criteria are met. The record has no phenotypes, and "consistent" rests on the proband's features.
- POP_FRQ 0.0, and exome coverage.\*\* The DAFT is 1/1,000 × 1.00 × 0.60 ÷ 0.30 × ½ = 0.001, so 1.5 × DAFT is 0.0015. gnomAD v4.1 has one allele (non-Finnish European exome, 2.85e−6 in that group), with no FAF at AC 1: POP_FRQ 0.0, as on LDLR. The site is deep intronic on MANE Select, so exomes cover it poorly (AN 465,916, 23% of samples over 20x); the genomes cover it well and have no allele. No reasonable input reaches −1.0.
- POP_HMZ NA.\*\* As on TNNI3: SM 3 Table 7 counts homozygotes for an AD MDE only at near 100% penetrance, and the PVS tab gives 0.30. gnomAD has none, so ND or 0.0 would give the same total.
- VBC not in ClinVar.\*\* ClinVar-GKM has G\>A at this base (c.1481C\>T p.Ser494Leu on NM_004572.4), not G\>T, so the VRS Allele is computed on this page (VRS 2.0 digest, a LiteralSequenceExpression T at g.32843211). The method reproduces ClinVar-GKM's ids for two other SNVs in the exon. The PVS tab's ClinGen Allele Registry id, CA384368604, maps to g.32843211G\>T on GRCh38 but is not used as the Allele's id.
- New sub-records.\*\* classifiedVariantSummaryRecord (as on TRDN) lists the exon's LoF variants with their ClinVar calls; exonExpressionRecord adds maneExonsPext and repeatOverlap; the SpliceAI and Pangolin records carry positions and REF/ALT scores in ancillaryResults. Are these the right places?
- Statement direction for a VUS.\*\* As on ACTC1 and TRDN: direction neutral, vus_low with a broadMatch to variant_of_uncertain_significance. The score is exactly 0.0.
- Penetrance qualifier.\*\* 0.30 is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%, as on TNNI3.
- sumed, not stated in the sources: that the VBC is assessed for one MDE, ARVC; that "suspected ARVC" means no clinical diagnostic criteria were met. Looked up: gnomAD v4.1 frequency, coverage, pext and GTEx transcript expression (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, transcripts, RefSeq cross-references and the CDS that places the stop codon (Ensembl 116); the ClinGen Allele Registry record; UCSC RepeatMasker; ClinGen dosage and gene-disease validity; the ClinVar variants in the exon (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case report, the gene-disease validity record, the specification document. Not in the sources, so left out: the individual's zygosity, sex, age, phenotypes, testing method and gene coverage, and any relatives.
