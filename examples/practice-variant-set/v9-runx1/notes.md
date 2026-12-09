# V9 RUNX1 c.1412_1413dup

Likely pathogenic at +8.5: HOD +4.5 (POP 0.0, CLN +0.5, LOC +4.0) and PFD +4.0 (CDS). There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. This is the first frameshift that escapes NMD and lengthens the protein, and the first page whose LOC_SEG counts relatives. SM 9 codes both paths the PVS tab names, NMD not predicted (violet) and an extension without non-stop decay (lower green), as CDS, not NUL. The two are compared and only the higher is used: violet, +4.0 for altering the VWRPY motif. Seven affected relatives give +7.0, capped at +4.0. The open questions say where RUNX1 bears on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| RUNX1 NM_001754.5:c.1412_1413dup (p.Leu472AlafsTer123) | hereditary thrombocytopenia and hematologic cancer predisposition syndrome (MONDO:0011071), AD | PVS v9 tab; scores worked from SM 3–5, 7, 9, 18, 19 (November 2026 review version) | PVS-V9-RUNX1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the VCEP classified the other variants for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:10471](#r-HGNC-10471) or [\#/evidence/svcv4.record:RUNX1-hereditary-thrombocytopenia-hematologic-cancer.epidemiology](#r-svcv4.record-RUNX1-hereditary-thrombocytopenia-hematologic-cancer.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +8.5 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +4.5 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +0.5 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +0.5 points |  |
| [CLN_AFF_MONO_CONS_THOR](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.5 points | affectedCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +4.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | +4.0 points |  |
| [LOC_SEG_AD_AFF_HET](#l-LOC) | [LOC_SEG](#l-LOC) | count_times_points | +7.0 points | segregationObservation ×7 |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +4.0 points | variantConsequence |
| [CDS](#l-CDS) | [PFD](#l-PFD) | sum_with_cap | +4.0 points |  |
| [CDS_PRD_FXN](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | +4.0 points |  |
| [CDS_PRD](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | product | +4.0 points |  |
| [CDS_PRD_INIT](#l-CDS) | [CDS_PRD](#l-CDS) | value_by_path | +4.0 points | proteinConsequencePrediction, criticalRegion |
| [CDS_PRD_EXON_REL](#l-CDS) | [CDS_PRD](#l-CDS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [CDS_FXN](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | classify_and_combine | no data |  |
| [CDS_INF](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | no data | informativeVariant ×2 |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +0.5 and LOC +4.0, for +4.5. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the variant is absent from gnomAD v4.1 at a covered site, below the DAFT of 0.000147. That keeps the CLN_AFF table open.

### CLN: Clinical observations {#l-CLN}

The proband (thrombocytopenia and AML, every relevant gene tested, no other variant of interest) is CONSISTENT with thorough testing, as the PVS tab places it: +0.5. The affected relatives count under LOC_SEG, not here.

### LOC: Locus data {#l-LOC}

No diagnostic yield is given, so LOC_PHE is ND. Seven affected heterozygous relatives give LOC_SEG_AD_AFF_HET +7.0, which LOC_SEG caps at +4.0. Each segregationObservation points to its relative inside the case record. LOC +4.0.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the frameshift to SM 9; no splicing change is predicted. The VBC is in the last exon, so NMD is not predicted, and the new frame reads past the native stop. SM 9 codes both paths that apply as CDS, so the frameshift reaches CDS rather than NUL. The CDS line is shown in its own section below.

### CDS: A VBC that alters the coding sequence without loss of the transcript {#l-CDS}

Two SM 9 paths apply, and only the higher is used. Violet (NMD not predicted): the VBC alters residues 472 to 480, 1.9% of the protein but the whole VWRPY motif, so the critical-domain row gives +4.0. Lower green (an extension with no non-stop decay): 113 added residues give +2.0. Violet is kept; candidatePaths records both. LoF is established and exon 9 is in every disease-relevant transcript: × 1.0. CDS_FXN is ND. CDS_INF is ND: the two VCEP LP variants nearby rest on predictive evidence alone, so SM 19 leaves them out. CDS +4.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele, the GC repeat at g.34792165-34792171 lengthened from 7 to 9 bases. Its ClinGen Allele Registry id, CA658799413, is a closeMatch of its ClinVar variation, so it is not used as the Allele's id. The two VCEP variants are ClinVar CategoricalVariants, each with its member Allele. c.1412_1413del is a shorter form of the same repeat, so its Allele shares the VBC's location.1417G\>T and its Allele, have the same shape.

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
<td><a href="#r-ga4gh-VA.vZZGDwdTjt8FZQ1YOdsJfb_s_65dwUKl"><span class="cut" title="ga4gh:VA.vZZGDwdTjt8FZQ1YOdsJfb_s_65dwUKl">ga4gh:VA.vZZGDwdTjt…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V9-RUNX1.gnomad">svcv4.record:PVS-V9-RUNX1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.vep">svcv4.record:PVS-V9-RUNX1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.spliceai">svcv4.record:PVS-V9-RUNX1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.pangolin">svcv4.record:PVS-V9-RUNX1.pangolin/focus</a><br />
<a href="#r-svcv4.record-RUNX1.transcripts">svcv4.record:RUNX1.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-1349747">clinvar:1349747</a></td>
<td><a href="#r-clinvar.submission-SCV004176269.2">clinvar.submission:SCV004176269.2/proposition/subject</a><br />
<a href="#l-CDS">CDS_INF › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.oMwABkGJN6ruUreE8v87KXgQNWBFQCTI"><span class="cut" title="ga4gh:VA.oMwABkGJN6ruUreE8v87KXgQNWBFQCTI">ga4gh:VA.oMwABkGJN6…</span></a></td>
<td><a href="#r-clinvar-1349747">clinvar:1349747/constraints/0/allele</a><br />
<a href="#r-clinvar-1349747">clinvar:1349747/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-2028205">clinvar:2028205</a></td>
<td><a href="#r-clinvar.submission-SCV005205688.2">clinvar.submission:SCV005205688.2/proposition/subject</a><br />
<a href="#l-CDS">CDS_INF › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.sM3Pisntr7VWyKNC9oQzbzusAJ984cNj"><span class="cut" title="ga4gh:VA.sM3Pisntr7VWyKNC9oQzbzusAJ984cNj">ga4gh:VA.sM3Pisntr7…</span></a></td>
<td><a href="#r-clinvar-2028205">clinvar:2028205/constraints/0/allele</a><br />
<a href="#r-clinvar-2028205">clinvar:2028205/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Hereditary thrombocytopenia and hematologic cancer predisposition syndrome (clinvar.trait:53344, MedGen CN281654), the condition the VCEP classified for. ClinVar maps it to the MDE, MONDO:0011071, only as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:861, an exactMatch of HGNC:10471; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-10471">HGNC:10471</a></td>
<td><a href="#r-svcv4.record-RUNX1-hereditary-thrombocytopenia-hematologic-cancer.epidemiology">svcv4.record:RUNX1-hereditary-thrombocytopenia-hematologic-cancer.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.vep">svcv4.record:PVS-V9-RUNX1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-RUNX1.transcripts">svcv4.record:RUNX1.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-RUNX1.clingen-dosage">svcv4.record:RUNX1.clingen-dosage/value/gene</a><br />
<a href="#r-svcv4.record-RUNX1.vwrpy-motif">svcv4.record:RUNX1.vwrpy-motif/value/gene</a><br />
<a href="#r-clinvar.submission-SCV004176269.2">clinvar.submission:SCV004176269.2/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV005205688.2">clinvar.submission:SCV005205688.2/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0011071">MONDO:0011071</a></td>
<td><a href="#r-svcv4.record-PVS-V9-RUNX1.proband-1">svcv4.record:PVS-V9-RUNX1.proband-1/members/0/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.proband-1">svcv4.record:PVS-V9-RUNX1.proband-1/members/1/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.proband-1">svcv4.record:PVS-V9-RUNX1.proband-1/members/2/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.proband-1">svcv4.record:PVS-V9-RUNX1.proband-1/members/3/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.proband-1">svcv4.record:PVS-V9-RUNX1.proband-1/members/4/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.proband-1">svcv4.record:PVS-V9-RUNX1.proband-1/members/5/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.proband-1">svcv4.record:PVS-V9-RUNX1.proband-1/members/6/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-RUNX1-hereditary-thrombocytopenia-hematologic-cancer.epidemiology">svcv4.record:RUNX1-hereditary-thrombocytopenia-hematologic-cancer.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-RUNX1-hereditary-thrombocytopenia-hematologic-cancer.epidemiology">svcv4.record:RUNX1-hereditary-thrombocytopenia-hematologic-cancer.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV004176269.2">clinvar.submission:SCV004176269.2/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV005205688.2">clinvar.submission:SCV005205688.2/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_001754.5">NM_001754.5</a></td>
<td><a href="#r-svcv4.record-PVS-V9-RUNX1.vep">svcv4.record:PVS-V9-RUNX1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.spliceai">svcv4.record:PVS-V9-RUNX1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V9-RUNX1.pangolin">svcv4.record:PVS-V9-RUNX1.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-RUNX1.transcripts">svcv4.record:RUNX1.transcripts/value/transcripts/3/refseq</a><br />
<a href="#r-svcv4.record-RUNX1.vwrpy-motif">svcv4.record:RUNX1.vwrpy-motif/value/transcript</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-53344">clinvar.trait:53344</a></td>
<td><a href="#r-clinvar.submission-SCV004176269.2">clinvar.submission:SCV004176269.2/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV005205688.2">clinvar.submission:SCV005205688.2/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The proband, with thrombocytopenia and AML, every relevant gene tested and no other variant of interest, and the seven affected relatives the variant segregates with. affectedCaseObservation points to the record; each segregationObservation points to one member. Each member carries the MDE as clinicalDiagnosis, for the tab's "FPD/AML phenotype". The record holds facts only; phenotype specificity, testing extent and whether a relative counts are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relationships.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 query from the PVS v9 tab: the variant is absent. The site's coverage is from the gnomAD browser API, 2026-11-27; locusCount is the site's allele number from gnomAD v4.1's all-sites allele number files, 2026-12-09: 1,365,876 in exomes and 151,890 in genomes.

The DAFT calculator inputs, a gene–disease record every RUNX1 classification for this MDE can cite. The DAFT, 0.025 × 0.10 × 0.10 ÷ 0.85 × ½ = 0.000147, stays on POP_FRQ's daft data item. The prevalence is the PVS tab's and is questioned below.

The annotation behind variantConsequence and proteinConsequencePrediction. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown. VEP gives no NMD or non-stop decay call; both were worked from the Ensembl cDNA.

The SpliceAI deltas behind spliceImpactPredicted false: every delta is 0.002 or less.

The Pangolin scores, a second predictor agreeing with SpliceAI.

The transcript facts behind transcriptRelevance: RUNX1's 13 protein-coding transcripts in Ensembl 116. Six hold the VBC, in the exon matching MANE exon 9 (numbered 5 to 9 by model), among them RUNX1b. The other seven end before it: three RUNX1a-like models with another last exon, and four short partial models.

ClinGen's dosage curation of RUNX1, the source for CDS_PRD_EXON_REL's Established LoF mechanism. ClinGen names MONDO:0100083, the RUNX1-specific child of the MDE's term, so the record has no condition. Triplosensitivity (score 0) is not used here and is left out.

The critical region behind CDS_PRD_INIT's +4.0: the VWRPY motif, with the papers that show its role. The open questions weigh how strongly they tie it to the MDE.

The Myeloid Malignancy VCEP's classification of c.1412_1413del, Likely Pathogenic, three stars, as ClinVar-GKM 1.2 has it. Its summary applies only PVS1_Strong, PM5_Supporting and PM2_Supporting, so CDS_INF does not count it.1417G\>T, has the same shape.

Same shape as clinvar.submission:SCV004176269.2.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[RUNX1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Hereditary Cancer GCEP, 2018-06-04) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +6.0 | Likely pathogenic, +8.5 |
| [CLN_AFF](#l-CLN) | +1.0, one CONSISTENT proband | +0.5: CLN_AFF_MONO_CONS_THOR, CONSISTENT with every relevant gene tested (SM 4 Table 1) |
| [LOC_SEG](#l-LOC) | +3.0 for 7 relatives; the case file has 2 relatives, one a parent | +4.0: 7 affected heterozygous relatives, +1.0 each (SM 5 Figure 2), capped at +4.0; LOC_PHE ND |
| [CDS](#l-CDS) | +2.0, critical-domain alteration | +4.0: CDS_PRD_INIT +4.0 on the violet path (part of a critical domain) × 1.0; the lower green path (+2.0) recorded as the path not taken; CDS_FXN and CDS_INF ND |
| [POP_FRQ](#l-POP) | 0, no DAFT value | 0.0: absent from gnomAD v4.1 at a covered site; DAFT 0.000147 |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: CDS_PRD_INIT +4.0 (SM 9 Figure 9, second row), the violet against lower green choice (SM 9 Figures 12 and 15), LOC_SEG +4.0 (SM 5 Figure 2) and CLN_AFF_MONO_CONS_THOR +0.5 (SM 4 Table 1).
- CDS, not NUL (new).\*\* The PVS tab calls these the frameshift workflow's "NMD not predicted" and "non-stop decay not predicted" paths. SM 9 codes both as CDS (CDS_PRD, CDS_FXN, CDS_INF); only its yellow (NMD) and upper green (non-stop decay) paths are NUL. The new frame stops at codon 594, in the 3' UTR about 4 kb before the transcript's end, so non-stop decay is not predicted and the upper green path does not apply.
- How the path not taken is shown (new; affects later frameshift, stop-lost and duplication pages).\*\* SM 9 says to compare the violet and lower green paths, keep the one that gives more, and never add them. This page keeps one CDS line and records both paths on proteinConsequencePrediction.candidatePaths, with selected true or false. Two candidate CDS lines under PFD, as for MIS and SPL, were not used: PFD's select_one chooses among families, and this choice is inside one workflow, between two paths that share the family, the exon multiplier and (here) the empty FXN and INF steps. Two sibling CDS lines would also give the page two sections with the same code. Is candidatePaths the right place, or should each path be its own line?
- Critical-domain row (the class turns on it).\*\* The PVS tab places the VBC in Figure 9's second row: it alters part of a critical domain experimentally implicated in the mechanism, +4.0. SM 7 asks for experimental evidence of functional disruption consistent with the mechanism. VWRPY's role in TLE-mediated repression is experimental (Aronson 1997; Levanon 1998), and the VCEP's RUNX1 specification treats it as critical. But mice lacking it have near-normal hematopoiesis apart from T cells (Nishimura 2004), which is weak support for a role in thrombocytopenia or leukemia. Other readings: the whole motif is altered, so the first row (an entire critical domain, +6.0) gives PFD +6.0 and +10.5 (Pathogenic); the third row (a region with some evidence, +2.0) ties the green path and gives +6.5 (still Likely pathogenic).
- Lower green initial points.\*\* The extension is 113 residues, over SM 9's 30-residue bar. No source shows that RUNX1's added residues are deleterious, so the green path gives +2.0, not +3.0 or +4.0. Sorrell et al. 2012 report the mutant protein as stably expressed; if that counts as some data on deleteriousness, green is +3.0, still below violet's +4.0.
- CDS_FXN left ND.\*\* The VCEP's own classification of the VBC applies PS3_Moderate from Sorrell et al. 2012 (a stable mutant protein with less wild-type RUNX1). The PVS tab gives no functional data, so CDS_FXN is ND. Scored under SM 20 at moderate strength (+2.0, an assumption), the total is +10.5, Pathogenic. The same paper suggests a dominant-negative effect, which is not the LoF mechanism SM 9's paths assume.
- Exon relevance All.\*\* Six Ensembl 116 protein-coding models hold the VBC's exon, including RUNX1b (NM_001001890.3). Three end in another last exon without the C-terminal region (RUNX1a-like, 250 to 364 residues) and four are short partial models; SM 18 sets aside models that are not functionally equivalent, so the tier is All. With Most (×0.5), PFD is +2.0, CLN_AFF halves to +0.25 under SM 4 Table 1's gate, and the total is +6.25 (still Likely pathogenic). No pext or GTEx check was made.
- c.1412_1413del not counted (affects HNF4A, ATM, FOXG1).\*\* It is Likely Pathogenic from the Myeloid Malignancy VCEP, three stars (SCV004176269.2), on PVS1_Strong, PM5_Supporting and PM2_Supporting: predictive and population evidence only, with no clinical evidence, as the PVS tab says. SM 19 says not to count an LP that rests on predictive data alone, or one whose codes match the VBC's. It also fails the violet path's position rule: its new frame stops at codon 598, past the native stop, so it is an extension like the VBC, not a stop between the VBC and codon 481. Counted as LP it would add +1.0 (total +9.5, still Likely pathogenic).
- Other VCEP variants nearby.\*\* c.1417G\>T (p.Glu473Ter) is the one VCEP variant in the violet window. It is LP on the same three predictive and population codes, so it is not counted either (counted: +1.0, total +9.5). c.1432_1433del is LP on the same codes and extends to codon 598 (lower green only). c.1413_1415delinsG is LP with clinical codes, PP1_Moderate (six meioses) and PS4_Supporting, from the same paper and family the VCEP cites for the VBC (Sorrell et al. 2012, PMID 24353905); it also extends to codon 598. It would count only on the green path, and it looks circular: the same family may be described under both variants. Both CDS_INF items carry predictiveEvidenceOnly and notCountedReason on an ND line, the pattern ACTC1 used for CLN_ALT; the sub-code question does not arise here.
- The VCEP's own classification of the VBC.\*\* The Myeloid Malignancy VCEP classified the VBC Pathogenic (SCV000965642.2, evaluated 2024-03-26), with PVS1_Strong for altering residues 472 to 480 and the VWRPY motif, and PP1_Strong for seven meioses in one family. It is left out of the evidence, as on HNF4A, since citing it would be circular. It looks like the source of the PVS tab's family, so the case report is likely Sorrell et al. 2012; it stays a placeholder because the PVS tab does not name it.
- LOC_SEG heuristic (new).\*\* SM 5 counts +1.0 per affected heterozygous relative for an autosomal dominant MDE, only where the phenocopy rate is very low, and caps LOC_SEG at +4.0; it is not LOD-based, though it allows formal analysis instead. Seven relatives give +7.0, held as LOC_SEG_AD_AFF_HET and capped at LOC_SEG +4.0. SM 5 warns that cancer susceptibility disorders often have phenocopies and reduced penetrance; affected here means the FPD/AML phenotype, mostly thrombocytopenia, where phenocopies within one family are rare. If the heuristic were not used and no formal analysis were done, LOC would be 0.0 and the total +4.5 (VUS-High). RUNX1 is one of several inherited thrombocytopenia genes, so SM 5's single-locus exclusion does not apply.
- Relatives with no stated relationship.\*\* SM 5 counts informative relatives and says nothing on relatives whose relationship is not given. The PVS tab gives none, so the members and segregationObservations have no relationship (omission rule), and all seven are counted. Whether each is an informative meiosis (and not, say, an obligate carrier counted twice) cannot be checked from the PVS tab. The VCEP's summary of the VBC also counts seven meioses. Even four counted relatives reach the cap. The PVS tab says the relatives segregate, read here as heterozygous and affected with the MDE (clinicalDiagnosis on each member).
- Proband's Table 1 row.\*\* The PVS tab places the proband as CONSISTENT, all relevant genes tested, no other variant of interest: +0.5. Table 1's row also asks that a non-genetic cause be unlikely; the PVS tab does not say, so the case and item leave it out, as on ATM. If it counts against the row, +0.25 (total +8.25). With thrombocytopenia, AML and a dominant family history, SPECIFIC could be argued: +1.0 (total +9.0). The class stays Likely pathogenic either way.
- LOC_PHE ND.\*\* The PVS tab gives no diagnostic yield, so LOC_PHE is ND and LOC is LOC_SEG alone.
- Prevalence 1 in 40.\*\* The PVS tab enters 1 in 40, which is far too high for this syndrome (it may be a typo or another quantity). With it, the DAFT is 0.025 × 0.10 × 0.10 ÷ 0.85 × ½ = 0.000147. The variant is absent from gnomAD v4.1 at a covered site, so POP_FRQ is 0.0 with any plausible prevalence.
- gnomAD absent, with coverage (as on NF1).\*\* gnomAD v4.1 has no call at 21-34792164-G-GGC; the site is covered (mean depth 38.3 in exomes, 30.7 in genomes; 91% and 94% of samples over 20x). locusCount is the allele number at 21-34792164 from gnomAD v4.1's all-sites files (1,365,876 in exomes, 151,890 in genomes).
- MDE term.\*\* The PVS tab, ClinGen's validity curation and the VCEP's ClinVar condition use MONDO:0011071. ClinGen's dosage curation uses its RUNX1-specific child, MONDO:0100083, so the dosage record has no condition. Should the MDE be the RUNX1-specific term?
- New fields.\*\* proteinConsequencePrediction gains alteredResidues, newStopCodon, extensionBeyondNativeStop and candidatePaths; informativeVariant gains predictiveEvidenceOnly; the VEP record gains nonStopDecay. CDS_PRD_INIT is the leaf name, as on FOXG1; the registry's nearest is CDS_PRD_INIT_PROT_IMP.
- Penetrance qualifier.\*\* 0.85 is entered as Typified by high penetrance (HP:4000158), as for LDLR, NF1 and ATM.
- sumed, not stated in the sources: the HPO codes; that the proband and the seven relatives are heterozygous; that the relatives are affected with the MDE itself. Looked up: gnomAD v4.1 coverage (gnomAD browser API) and the site's allele number (gnomAD v4.1 all-sites allele number files); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, transcripts and the cDNA used to place the new stop codons (Ensembl 116); ClinGen dosage and gene-disease validity; the VRS Alleles and the VCEP SCVs (ClinVar-GKM 1.2, release 2026-11-22); the VWRPY literature and Sorrell et al. 2012 (Europe PMC). Left as placeholders: the case report, the gene-disease validity record. Not in the sources, so left out: sex, ages, testing method, the relatives' relationships, whether a non-genetic cause was excluded.
