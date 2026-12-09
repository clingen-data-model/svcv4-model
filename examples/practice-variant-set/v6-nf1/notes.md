# V6 NF1 c.3496G>C

Pathogenic at +19.5: HOD +13.5 (POP 0.0, CLN +9.5, LOC +4.0) and PFD +6.0 (SPL). This is the first page with no SM 24 worked answer: every score is worked from the SM rules (November 2026 review version), so each one needs checking. It is also the first page where SPL is kept over a scored MIS: the variant is the last base of exon 26, and its predicted skipping of that out-of-frame exon outscores the amino acid change. The open questions say where NF1 bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| NF1 NM_001042492.3:c.3496G\>C (p.Gly1166Arg) | neurofibromatosis type 1 (MONDO:0018975), AD | PVS v6 tab; scores worked from SM 3–6, 18, 19 (November 2026 review version) | PVS-V6-NF1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the informative variants were classified for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:7765](#r-HGNC-7765) or [\#/evidence/svcv4.record:NF1-neurofibromatosis-type-1.epidemiology](#r-svcv4.record-NF1-neurofibromatosis-type-1.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +19.5 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +13.5 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +9.5 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +2.5 points |  |
| [CLN_AFF_MONO_SPEC_THOR](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +2.0 points | affectedCaseObservation ×2 |
| [CLN_AFF_MONO_CONS_THOR](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.5 points | affectedCaseObservation |
| [CLN_DNV](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +7.0 points |  |
| [CLN_DNV_SPEC_CONF](#l-CLN) | [CLN_DNV](#l-CLN) | count_times_points | +7.0 points | deNovoCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +4.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | +4.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +6.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | 0.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | 0.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | 0.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | 0.0 points | inSilicoPrediction |
| [MIS_PRD_EXON_REL](#l-MIS) | [MIS_PRD](#l-MIS) | category_multiplier | not applicable |  |
| [MIS_FXN](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | classify_and_combine | no data |  |
| [MIS_INF](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | no data |  |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | +6.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | +3.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | +3.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | +3.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | +3.0 points | proteinConsequencePrediction, splicePrediction ×2 |
| [SPL_PRD_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | no data |  |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | no data |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | +3.0 points |  |
| [SPL_INF_PLP](#l-SPL) | [SPL_INF](#l-SPL) | count_times_points | +3.0 points | informativeVariant ×2 |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +9.5 and LOC +4.0, for +13.5. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the variant is absent from gnomAD v4.1 at a well-covered site, below the DAFT of 1.44e−5.

### CLN: Clinical observations {#l-CLN}

Probands 1 and 3 are SPECIFIC: +1.0 each. Proband 2 (multiple neurofibromas only) is CONSISTENT: +0.5. All three had every relevant gene tested. CLN_AFF +2.5. Proband 1's variant is de novo with parentage confirmed, which CLN_DNV adds on top: +7.0. CLN +9.5.

### LOC: Locus data {#l-LOC}

LOC_PHE +4.0: the PVS tab puts a clinical NF1 diagnosis (proband 1) in the \>82% yield band. No segregation data, so LOC_SEG is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects SPL, and its evidenceOutcome names it; MIS is not selected, because SM 6 keeps the higher score when the splice score is positive.

### MIS: A missense VBC {#l-MIS}

MIS_PRD_INIT is 0.0 (REVEL 0.51, band 0.291 to 0.643). Exon relevance is skipped for a score of 0 or below, so MIS_PRD_EXON_REL is NA. MIS_FXN and MIS_INF are ND. 0.0, not kept.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI predicts donor loss (0.758) at the last base of exon 26. Skipping that 182-nt exon shifts the frame, with a premature stop in exon 27, so NMD is predicted: the yellow path, SPL_PRD_INIT +3.0. LoF is established and exon 26 is in every full-length transcript: × 1.0. SPL_SPA and SPL_FXN are ND. SPL_INF +3.0 for the other two changes of the same base, both P for NF1. +6.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA398989536, is not used as the Allele's id. The two informative variants are ClinVar CategoricalVariants, each with its member Allele.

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
<td><a href="#r-ga4gh-VA.6XoZpyuJxkxvH1mR0Ht-zzZ413mn9D_Z"><span class="cut" title="ga4gh:VA.6XoZpyuJxkxvH1mR0Ht-zzZ413mn9D_Z">ga4gh:VA.6XoZpyuJxk…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V6-NF1.gnomad">svcv4.record:PVS-V6-NF1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.vep">svcv4.record:PVS-V6-NF1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.revel">svcv4.record:PVS-V6-NF1.revel/focus</a><br />
<a href="#r-svcv4.record-NF1.transcripts">svcv4.record:NF1.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.spliceai">svcv4.record:PVS-V6-NF1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.pangolin">svcv4.record:PVS-V6-NF1.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-651126">clinvar:651126</a></td>
<td><a href="#r-clinvar.submission-SCV000946415.7">clinvar.submission:SCV000946415.7/proposition/subject</a><br />
<a href="#l-SPL">SPL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.QO3CtpffJmDRxeUp4UFMedUK9jXFuYA2"><span class="cut" title="ga4gh:VA.QO3CtpffJmDRxeUp4UFMedUK9jXFuYA2">ga4gh:VA.QO3CtpffJm…</span></a></td>
<td><a href="#r-clinvar-651126">clinvar:651126/constraints/0/allele</a><br />
<a href="#r-clinvar-651126">clinvar:651126/members/0</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.spliceai-c3496GA">svcv4.record:PVS-V6-NF1.spliceai-c3496GA/focus</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-1042357">clinvar:1042357</a></td>
<td><a href="#r-clinvar.submission-SCV001540478.5">clinvar.submission:SCV001540478.5/proposition/subject</a><br />
<a href="#l-SPL">SPL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.AeNU1ZKjUh5ooMLtBaGwiHWhLR5YBBAm"><span class="cut" title="ga4gh:VA.AeNU1ZKjUh5ooMLtBaGwiHWhLR5YBBAm">ga4gh:VA.AeNU1ZKjUh…</span></a></td>
<td><a href="#r-clinvar-1042357">clinvar:1042357/constraints/0/allele</a><br />
<a href="#r-clinvar-1042357">clinvar:1042357/members/0</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.spliceai-c3496GT">svcv4.record:PVS-V6-NF1.spliceai-c3496GT/focus</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Neurofibromatosis, type 1 (clinvar.trait:5630), the condition Labcorp classified the informative variants for. ClinVar relates it to the MDE, MONDO:0018975, as a relatedMatch. ClinGen's dosage curation names the MDE itself.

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
<td><a href="#r-HGNC-7765">HGNC:7765</a></td>
<td><a href="#r-svcv4.record-NF1-neurofibromatosis-type-1.epidemiology">svcv4.record:NF1-neurofibromatosis-type-1.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-NF1-neurofibromatosis-type-1.diagnostic-yield">svcv4.record:NF1-neurofibromatosis-type-1.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.vep">svcv4.record:PVS-V6-NF1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-NF1.transcripts">svcv4.record:NF1.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-NF1.clingen-dosage">svcv4.record:NF1.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV000946415.7">clinvar.submission:SCV000946415.7/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV001540478.5">clinvar.submission:SCV001540478.5/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0018975">MONDO:0018975</a></td>
<td><a href="#r-svcv4.record-PVS-V6-NF1.proband-1">svcv4.record:PVS-V6-NF1.proband-1/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-NF1-neurofibromatosis-type-1.epidemiology">svcv4.record:NF1-neurofibromatosis-type-1.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-NF1-neurofibromatosis-type-1.diagnostic-yield">svcv4.record:NF1-neurofibromatosis-type-1.diagnostic-yield/value/condition</a><br />
<a href="#r-svcv4.record-NF1.clingen-dosage">svcv4.record:NF1.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-NF1-neurofibromatosis-type-1.epidemiology">svcv4.record:NF1-neurofibromatosis-type-1.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_001042492.3">NM_001042492.3</a></td>
<td><a href="#r-svcv4.record-PVS-V6-NF1.vep">svcv4.record:PVS-V6-NF1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.revel">svcv4.record:PVS-V6-NF1.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-NF1.transcripts">svcv4.record:NF1.transcripts/value/transcripts/9/refseq</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.spliceai">svcv4.record:PVS-V6-NF1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.pangolin">svcv4.record:PVS-V6-NF1.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.spliceai-c3496GA">svcv4.record:PVS-V6-NF1.spliceai-c3496GA/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V6-NF1.spliceai-c3496GT">svcv4.record:PVS-V6-NF1.spliceai-c3496GT/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-5630">clinvar.trait:5630</a></td>
<td><a href="#r-clinvar.submission-SCV000946415.7">clinvar.submission:SCV000946415.7/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV001540478.5">clinvar.submission:SCV001540478.5/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: a clinical diagnosis of NF1 (café-au-lait spots, axillary freckling and neurofibromas), all relevant genes tested with no other variant of interest, and the variant de novo with parentage confirmed. The two members are the parents, neither with the VBC. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age or testing method.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: multiple neurofibromas and no other details. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age or testing method.

Proband 3: multiple café-au-lait spots, inguinal freckling and Lisch nodules. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age or testing method.

The gnomAD v4.1 query from the PVS v6 tab: the variant is absent. The site's coverage is from the gnomAD browser API, 2026-11-27; locusCount is the site's allele number from gnomAD v4.1's all-sites allele number files, 2026-12-09: 1,461,806 in exomes and 152,154 in genomes.

The DAFT calculator inputs, a gene–disease record every NF1 classification can cite. The DAFT, 0.000385 × 0.06 × 1.0 ÷ 0.8 × ½ = 1.44e−5, stays on POP_FRQ's daft data item.

The diagnostic yield behind LOC_PHE, for a clinical NF1 diagnosis. The PVS tab gives the band only, with no study behind it, so the record has no reportedIn.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown. VEP adds splice_region_variant to the missense consequence.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The transcript facts behind transcriptRelevance: NF1's 18 protein-coding transcripts in Ensembl 116. The 9 that span the VBC all hold it, in the exon matching MANE exon 26 (numbered 18 to 27 by model); the other 9 are partial models that end before it or start after it.

ClinGen's dosage curation of NF1, the source for SPL_PRD_EXON_REL's Established LoF mechanism.

The SpliceAI deltas behind SPL_PRD_INIT: donor loss 0.758, well above SM 6's 0.2 threshold for a likely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Labcorp's NF1 classification of c.3496G\>A, Pathogenic, one star, as ClinVar-GKM 1.2 has it. It is the classification SPL_INF counts for the first informative variant.

Same shape as clinvar.submission:SCV000946415.7.

SpliceAI for c.3496G\>A: donor loss 0.756, no higher than the VBC's.

Same shape as clinvar.submission:SCV000946415.7.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[NF1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +6.0 | Pathogenic, +19.5 |
| [CLN](#l-CLN) | CLN_AFF +2.0 only | +9.5: CLN_AFF +2.5 (probands 1 and 3 SPECIFIC +1.0 each, proband 2 CONSISTENT +0.5) and CLN_DNV +7.0 (proband 1, parentage confirmed) |
| LOC_PHE, LOC_SEG | Noted, not encoded | +4.0 for a clinical NF1 diagnosis (\>82%); LOC_SEG ND |
| [SPL](#l-SPL) | +4.0, one line | +6.0: SPL_PRD +3.0 (yellow path, × 1.0) and SPL_INF +3.0 (c.3496G\>A and c.3496G\>T, P) |
| [MIS](#l-MIS) | Not scored; REVEL noted under SPL | 0.0 (REVEL 0.51), scored and not kept |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: SPL_PRD_INIT +3.0 (SM 6 yellow path), SPL_INF +3.0, LOC_PHE +4.0 for the \>82% band (SM 5), and CLN_DNV +7.0 on top of CLN_AFF for the same proband (SM 4 allows both).
- SPL_INF against SM 19's review-status bar.\*\* SM 19 counts an informative variant only if it is classified under SVCv4 or is three- or four-star in ClinVar. c.3496G\>A and c.3496G\>T are both one star; NF1 has no VCEP. The PVS tab says to count them, so this page does, with reviewStatus "1 star" on each item. Under SM 19 as written, SPL_INF would be ND and SPL +3.0 (still Pathogenic, +16.5). Which should the page follow? Is this the review-status question raised for FBN1's MIS_INF and LDLR's SPL_INF?
- Which ClinVar classification counts (affects HNF4A).\*\* SM 6 and SM 19 want the informative variant classified for the same MDE. Each variant has several SCVs: c.3496G\>A is P (Labcorp, NF1), P (Ambry, hereditary cancer and cardiovascular) and LP (GeneDx, condition not given); c.3496G\>T is P (Labcorp, NF1) and LP (Juno, five conditions including NF1). Only Labcorp's are for NF1 alone, so both count as P: +2.0 for the first, +1.0 for the second. HNF4A's informative variants each had one VCEP SCV, so this did not come up. informativeVariant still has no field for the condition the variant was classified for.
- Circularity.\*\* Both Labcorp SCVs lean on other variants at the same base or residue from internal data, which may include the VBC. circularityChecked is false on both items: it could not be checked. Should an item that fails the check still count?
- Splice-acting informative variants and MIS_INF.\*\* The only P/LP missense variants at codon 1166 are the two at the VBC's base, which act through splicing; SM 6 sends them to SPL_INF, not MIS_INF. The other codon changes (c.3497G\>C, c.3497G\>T, c.3497_3498delinsAT) are VUS. So MIS_INF is ND. A variant can feed only one of the two families.
- MIS_PRD_EXON_REL NA (affects FBN1).\*\* SM 6 skips exon relevance when the in silico score is 0 or below, so the line is NA, as FBN1's SPL_PRD_EXON_REL was for a negative score. The product takes MIS_PRD_INIT alone.
- SPL_PRD cap (affects FBN1, LDLR).\*\* On the yellow path SM 6 caps SPL_PRD at 0 to +3.0 and SPL_PRD plus SPL_SPA at 0 to +6.0. FBN1's violet path reached −1.0, so the caps differ by path, which the registry's single SPL_PRD range of 0 to +6 does not show. LDLR's synonymous path is SM 12's, whose caps have not been checked against SM 6's.
- RNA evidence on an informative variant.\*\* GeneDx reports RNA studies of c.3496G\>A showing exon 26 skipped (PMID 24789688). That supports the VBC's predicted product but is not an assay of the VBC, so SPL_SPA is ND. SM 6 has no place for it except through SPL_INF.
- LOC_PHE band, no number (affects HNF4A, LDLR, FBN1).\*\* The PVS tab gives only the band, so locusPhenotypeSpecificity carries diagnosticYieldBand "\>82%" where the earlier pages carry diagnosticYield as a number. One attribute or two?
- LOC_PHE across probands.\*\* It is judged on proband 1's clinical NF1 diagnosis. Proband 3 (CALMs, inguinal freckling, Lisch nodules) is SPECIFIC but its yield is not given. The case pointer question from FBN1 applies.
- Clinical diagnosis in the case record.\*\* Proband 1 has a clinical diagnosis of NF1. The record carries it as clinicalDiagnosis, pointing to the MDE, beside the three features. Neither the case model nor the earlier pages has that attribute. Keep it, or record only the features?
- gnomAD absent, with coverage (affects HNF4A).\*\* gnomAD v4.1 has no call at the site, but the site is well covered (mean depth 46.8 in exomes and 30.4 in genomes). locusCount is the site's allele number from gnomAD v4.1's all-sites files (1,461,806 in exomes, 152,154 in genomes). The coverage is under qualityMeasures. POP_FRQ's alleleFrequency item has alleleCount 0 and no faf, where HNF4A's had faf 0.0.
- Exon count.\*\* The PVS tab says exon 26 of 57. NM_001042492.3 has 58 exons; NM_000267.3 has 57. Exon 26 is the same in both.
- Predictor chosen in advance.\*\* The PVS tab gives BayesDel 0.05 and REVEL 0.51. SM 6 asks for one predictor chosen in advance; the page uses REVEL, as on FBN1. Both give 0.0.
- Penetrance qualifier.\*\* 0.80 is entered as Typified by high penetrance (HP:4000158), as for LDLR.
- sumed, not stated in the sources: the HPO codes (proband 2's "multiple neurofibromas" is HP:0001067 Neurofibroma); that both of proband 1's parents were tested; where the exon 26 skip puts the premature stop (exon 27, worked from the Ensembl CDS). Looked up: gnomAD v4.1 coverage (gnomAD browser API) and the site's allele number (gnomAD v4.1 all-sites allele number files); SpliceAI and Pangolin scores (Broad SpliceAI Lookup); VEP and transcripts (Ensembl 116); ClinGen dosage; the VRS Alleles and Labcorp SCVs (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case reports. Not in the sources, so left out: sex, ages, testing method, whether a non-genetic cause was excluded.
