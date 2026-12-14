# V19 TP53 c.641A>T

Likely pathogenic at +8.0: HOD 0.0 (POP 0.0, CLN 0.0, LOC ND) and PFD +8.0 (MIS). Like NF1 and SCN2A, this page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. It is the first page scored with BayesDel rather than REVEL, the first with functional assay evidence (MIS_FXN), and the first whose informative variant is a different amino acid at the VBC's codon. The functional score, +4.0, is the PVS tab's, from the TP53 VCEP's rule for combining three assays. The TP53 VCEP has classified the VBC itself as Likely pathogenic; that record is not cited. The open questions say where TP53 bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| TP53 NM_000546.6:c.641A\>T (p.His214Leu) | Li-Fraumeni syndrome (MONDO:0018875), AD | PVS v19 tab; scores worked from SM 3–6, 18–20 (November 2026 review version) | PVS-V19-TP53 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the VCEP classified for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:11998](#r-HGNC-11998) or [\#/evidence/svcv4.record:TP53-Li-Fraumeni-syndrome.epidemiology](#r-svcv4.record-TP53-Li-Fraumeni-syndrome.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +8.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data |  |
| [CLN_UAF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_UAF_DOM_LOW](#l-CLN) | [CLN_UAF](#l-CLN) | count_times_points | 0.0 points | unaffectedIndividualObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +8.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | +8.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +6.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | +2.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | +2.0 points | inSilicoPrediction |
| [MIS_PRD_EXON_REL](#l-MIS) | [MIS_PRD](#l-MIS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [MIS_FXN](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | classify_and_combine | +4.0 points | functionalAssayResult ×3 |
| [MIS_INF](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +2.0 points |  |
| [MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE](#l-MIS) | [MIS_INF](#l-MIS) | count_times_points | +2.0 points | informativeVariant |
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

HOD sums its three families: POP 0.0, CLN 0.0 and LOC ND, for 0.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the variant is absent from gnomAD v4.1 at a well-covered site, below the DAFT of 2.2e−4. That keeps the CLN tables open.

### CLN: Clinical observations {#l-CLN}

The only individual is unaffected, with a family history of breast cancer. For a dominant MDE with penetrance under 80%, SM 4 gives an unaffected person 0.0, so CLN_UAF_DOM_LOW is 0.0. No affected person carries the VBC, so CLN_AFF is ND. CLN 0.0.

### LOC: Locus data {#l-LOC}

No diagnostic yield in the PVS tab and no genotyped relatives: LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

BayesDel 0.32 is in the band from 0.270: MIS_PRD_INIT +2.0, × 1.0 for exon relevance. MIS_FXN +4.0: the three assays show loss of function, and the PVS tab gives +4 from the TP53 VCEP's rule for combining them. The sum, +6.0, is at the MIS_PRD_FXN cap. MIS_INF +2.0 for c.641A\>G p.His214Arg, TP53 VCEP Pathogenic, a smaller Grantham change than the VBC's. +8.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.031) and Pangolin (−0.050) predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA16603036, is not used as the Allele's id. The informative variant c.641A\>G is a ClinVar CategoricalVariant with its member Allele; both alleles share the VBC's SequenceLocation.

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
<td><a href="#r-ga4gh-VA.Qh0c5y_iUkpJDwBZTm8H6FUqWJQLqYUc"><span class="cut" title="ga4gh:VA.Qh0c5y_iUkpJDwBZTm8H6FUqWJQLqYUc">ga4gh:VA.Qh0c5y_iUk…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V19-TP53.gnomad">svcv4.record:PVS-V19-TP53.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.vep">svcv4.record:PVS-V19-TP53.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.bayesdel">svcv4.record:PVS-V19-TP53.bayesdel/focus</a><br />
<a href="#r-svcv4.record-TP53.transcripts">svcv4.record:TP53.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.assay-kato2003">svcv4.record:PVS-V19-TP53.assay-kato2003/focus</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.assay-giacomelli2018">svcv4.record:PVS-V19-TP53.assay-giacomelli2018/focus</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.assay-kotler2018">svcv4.record:PVS-V19-TP53.assay-kotler2018/focus</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.spliceai">svcv4.record:PVS-V19-TP53.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.pangolin">svcv4.record:PVS-V19-TP53.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-376615">clinvar:376615</a></td>
<td><a href="#r-clinvar.submission-SCV001142540.3">clinvar.submission:SCV001142540.3/proposition/subject</a><br />
<a href="#l-MIS">MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.23BJn4BnXJ9dSoIgIDEpXPsdpKsrzOEx"><span class="cut" title="ga4gh:VA.23BJn4BnXJ9dSoIgIDEpXPsdpKsrzOEx">ga4gh:VA.23BJn4BnXJ…</span></a></td>
<td><a href="#r-clinvar-376615">clinvar:376615/constraints/0/allele</a><br />
<a href="#r-clinvar-376615">clinvar:376615/members/0</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.spliceai-c641AG">svcv4.record:PVS-V19-TP53.spliceai-c641AG/focus</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Li-Fraumeni syndrome (clinvar.trait:10539, MedGen C0085390), the condition the TP53 VCEP classified for. ClinVar relates it to the MDE, MONDO:0018875, as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:7157, an exactMatch of HGNC:11998, so the VCEP Statement points to the HGNC concept; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-11998">HGNC:11998</a></td>
<td><a href="#r-svcv4.record-TP53-Li-Fraumeni-syndrome.epidemiology">svcv4.record:TP53-Li-Fraumeni-syndrome.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.vep">svcv4.record:PVS-V19-TP53.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-TP53.transcripts">svcv4.record:TP53.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-TP53-Li-Fraumeni-syndrome.assay-calibration">svcv4.record:TP53-Li-Fraumeni-syndrome.assay-calibration/value/gene</a><br />
<a href="#r-svcv4.record-TP53.clingen-dosage">svcv4.record:TP53.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV001142540.3">clinvar.submission:SCV001142540.3/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0018875">MONDO:0018875</a></td>
<td><a href="#r-svcv4.record-TP53-Li-Fraumeni-syndrome.epidemiology">svcv4.record:TP53-Li-Fraumeni-syndrome.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-TP53-Li-Fraumeni-syndrome.assay-calibration">svcv4.record:TP53-Li-Fraumeni-syndrome.assay-calibration/value/condition</a><br />
<a href="#r-svcv4.record-TP53.clingen-dosage">svcv4.record:TP53.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-TP53-Li-Fraumeni-syndrome.epidemiology">svcv4.record:TP53-Li-Fraumeni-syndrome.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV001142540.3">clinvar.submission:SCV001142540.3/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000546.6">NM_000546.6</a></td>
<td><a href="#r-svcv4.record-PVS-V19-TP53.vep">svcv4.record:PVS-V19-TP53.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.bayesdel">svcv4.record:PVS-V19-TP53.bayesdel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-TP53.transcripts">svcv4.record:TP53.transcripts/value/transcripts/20/refseq</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.spliceai-c641AG">svcv4.record:PVS-V19-TP53.spliceai-c641AG/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.spliceai">svcv4.record:PVS-V19-TP53.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V19-TP53.pangolin">svcv4.record:PVS-V19-TP53.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-10539">clinvar.trait:10539</a></td>
<td><a href="#r-clinvar.submission-SCV001142540.3">clinvar.submission:SCV001142540.3/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: unaffected, with a family history of breast cancer. The record carries the unaffected status as excludedPhenotypes (Neoplasm) and the history as familyHistory (Breast carcinoma). The record holds facts only; zygosity and penetrance are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 query from the PVS v19 tab: the variant is absent. The site's coverage is from the gnomAD browser API, 2026-11-27; locusCount is the site's allele number from gnomAD v4.1's all-sites allele number files, 2026-12-09: 1,461,886 in exomes and 152,256 in genomes.

The DAFT calculator inputs, a gene–disease record every TP53 classification can cite. The DAFT, 1/3,000 × 0.40 × 1.00 ÷ 0.3 × ½ = 2.2e−4, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The BayesDel score behind MIS_PRD_INIT_INSILICO, the page's first predictor other than REVEL. The version is a gap; the TP53 VCEP's record gives the same score to six places.

The transcript facts behind transcriptRelevance: TP53's 34 protein-coding transcripts in Ensembl 116. All hold the VBC, in the exon matching MANE exon 6 (numbered 2 to 7 by model).

The yeast transactivation result behind MIS_FXN's first assay item: non-functional, as the PVS tab and the VCEP's records give it. The per-promoter values are not on the record.

The A549 growth screen behind MIS_FXN's second assay item. The three z-scores are from MaveDB; the PVS tab's loss of growth suppression is the categorical result.

The human-cell fitness screen behind MIS_FXN's third assay item. MaveDB holds four scores for p.His214Leu, one per codon; all are kept.

The TP53 VCEP's rule for combining the three assays, a gene–disease record every TP53 missense classification can cite. The +4 on MIS_FXN is its strong row, as the PVS tab instructs.

ClinGen's dosage curation of TP53: haploinsufficiency score 3, with the MDE as its disease. It backs the LoF mechanism that each assay item says the assays measure.

The TP53 VCEP's classification of c.641A\>G p.His214Arg, Pathogenic, expert panel (3 stars), as ClinVar-GKM 1.2 has it. None of its codes uses the VBC, so MIS_INF takes it at face value.

SpliceAI for c.641A\>G: largest delta 0.068, so it acts through the amino acid change and belongs to MIS_INF, not SPL_INF.

The SpliceAI deltas behind SPL_PRD_INIT, all below 0.1.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[TP53 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Hereditary Cancer GCEP, 2024-03-22) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +5.0 | Likely pathogenic, +8.0 |
| [POP_FRQ](#l-POP) | 0, with a DAFT of 1.25e−5 and a FAF of 4.1e−6 | 0.0: absent from gnomAD v4.1 at a well-covered site; the DAFT from the PVS tab's inputs is 2.2e−4 |
| [CLN](#l-CLN) | No line: the unaffected proband "contributes no clinical points" | 0.0: CLN_UAF_DOM_LOW for the unaffected proband (penetrance under 80%, SM 4 Table 5); CLN_AFF ND |
| [LOC](#l-LOC) | Not encoded | ND: no diagnostic yield and no genotyped relatives |
| [MIS_PRD_FXN](#l-MIS) | +4: MIS_PRD +2 and MIS_FXN +4 "capped, not summed" | +6.0: SM 6 and SM 20 add the two (+2.0 + +4.0) and cap the sum at +6.0 |
| [MIS_INF](#l-MIS) | +1, "PM5-type" | +2.0: c.641A\>G p.His214Arg, TP53 VCEP Pathogenic, Grantham 29 against the VBC's 99 (SM 6 second bullet, first P) |
| [SPL](#l-SPL) | Not scored | −1.0 (SpliceAI 0.031, violet path), scored and not kept |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: MIS_FXN +4.0 (SM 20, from the TP53 VCEP's rule as the PVS tab instructs), MIS_PRD_INIT_INSILICO +2.0 for BayesDel 0.32 (SM 6 Figure 2), MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE +2.0 (SM 6 Figure 4, second bullet, and SM 19), CLN_UAF_DOM_LOW 0.0 (SM 4 Table 5) and SPL_PRD_INIT −1.0 (SM 6 violet path).
- MIS_FXN from the VCEP's combination rule (new).\*\* The PVS tab says the TP53 VCEP's combination of the three assays is worth +4, and the page scores that. The VCEP's specification (CSpec GN009, v2.4) gives PS3 at strong weight for a non-functional Kato result with loss of function in most of the other assays; strong is +4 points. SM 20 asks for each assay's strength from a likelihood ratio or a published calibration, and, where assays measure distinct functions, for the one most relevant to the mechanism to be scored, not a combination. Yeast transactivation and growth in human cells are different readouts. Is a VCEP's combined, calibrated rule acceptable as one MIS_FXN score? The calibration itself is not on this page. Other readings: one assay at moderate weight (+2.0) gives MIS_PRD_FXN +4.0 and a total of +6.0 (still Likely pathogenic); MIS_FXN ND gives +4.0 (VUS-High).
- MIS_PRD and MIS_FXN are added (new).\*\* SM 6 and SM 20 add the two and cap the sum at +6.0: +2.0 and +4.0 reach the cap exactly. The older fixture held them at +4.0 ("capped, not summed"), which gives a total of +6.0 (Likely pathogenic). With MIS_FXN at +4.0, any MIS_PRD of +2.0 or more gives the same +6.0, so the predictor band matters only below +2.0.
- The predictor (new).\*\* SM 6 asks for one calibrated predictor chosen in advance and allows gene-specific choices. The PVS tab gives only BayesDel, and the TP53 VCEP uses BayesDel, so the page uses it: 0.32 is in the 0.270 to 0.410 band, +2.0. The VCEP's own rule pairs BayesDel ≥0.16 with Align-GVGD: C65 gives PP3 at moderate weight, C25 to C55 at supporting. The VBC is C35 (from the VCEP's record), so the VCEP gives PP3 supporting, +1 point. Scoring that instead gives MIS_PRD +1.0, MIS_PRD_FXN +5.0 and a total of +7.0 (still Likely pathogenic). Should a VCEP's gene-specific threshold replace SVCv4's calibrated bands when it is the predictor chosen in advance? REVEL was not consulted.
- MIS_INF: a distinct amino acid (new code on a page).\*\* c.641A\>G gives p.His214Arg, Grantham 29 from His, against 99 for the VBC's Leu. The TP53 VCEP classified it Pathogenic (SCV001142540.3, expert panel, 3 stars, 2024-08-18) from PS4_Supporting, PP4_Moderate, PM2_Supporting, PS3 and PM1; none of these uses the VBC, so circularity is avoided as SM 19 asks. SM 6's second bullet gives +2.0 for the first P. MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE is a MIS_INF case type in the registry, as MIS_INF_PLP_SAME_AA (PAH) is. The repo's five-group MIS_INF model (group b, +1.0 plus a +1.0 bonus for a P) gives the same +2.0. informativeVariant gains vbcGrantham, a new field, so the comparison is on the item. MIS_INF ND would give +6.0 (Likely pathogenic).
- The VCEP classified the VBC (not cited).\*\* The TP53 VCEP classified c.641A\>T Likely pathogenic (SCV006279857.1, 2025-07-28, specification v2.3) from PS3, PP3, PM1_Supporting, PM2_Supporting and PM5, 9 Bayesian points. It is the VCEP's own answer for the VBC, so citing it would be circular; the page leaves it out. It agrees with this page's class. Its evidence overlaps this page's: the same three assays, the same BayesDel, the same c.641A\>G (its PM5).
- c.640C\>T p.His214Tyr.\*\* The VCEP's record of the VBC also names c.640C\>T as Likely pathogenic by the VCEP. ClinVar-GKM 1.2 has the VCEP's record of c.640C\>T as a VUS (SCV006279846.1, the same date, BS3_Supporting among its codes). As a VUS it does not count. If it were LP, its Grantham distance (83) is under the VBC's, so it would add +1.0: MIS_INF +3.0, MIS +9.0 (the cap), total +9.0 (still Likely pathogenic). Which record is right? The other codon 214 changes in ClinVar (p.His214Asn, p.His214Pro, p.His214Gln) are VUS or one-star LB, and none counts.
- Somatic hotspot data (new; not scored).\*\* SM 4 suggests counting cancerhotspots.org occurrences of the same amino acid change towards CLN_AFF: +2.0 for ten or more, +1.0 for two to nine. The VCEP's record of the VBC gives two occurrences of p.His214Leu (its PM1_Supporting). The PVS tab does not mention it, and the count comes from the VCEP's record of the VBC, so the page does not score it. Scored, it is CLN_AFF_MONO_HOT_FEW: CLN +1.0 and a total of +9.0 (still Likely pathogenic). Should SVCv4 pages look up somatic data for cancer genes?
- CLN_UAF and penetrance (affects ACTC1, TRDN).\*\* The proband is unaffected. SM 4 Table 5 gives 0.0 for a dominant MDE with age-matched penetrance under 80%, and the PVS tab's penetrance is 0.3, so CLN_UAF_DOM_LOW 0.0, as on ACTC1. The PVS tab gives no age, and SM 4 also gives no points when the individual's age is outside the penetrance estimate; coding CLN_UAF NA instead gives the same total. CLN_AFF is ND, as on TRDN. But the lifetime cancer risk in Li-Fraumeni syndrome is usually put well above 30%, so the PVS tab's 0.3 looks like a cautious DAFT input, not an age-matched penetrance. If an adult proband were taken as in the 80% to 100% row, CLN_UAF would be −2.0 and the total +6.0 (still Likely pathogenic); the near-100% row gives −4.0 and +4.0 (VUS-High).
- Unaffected status and family history.\*\* The PVS tab says only "unaffected". The case record carries it as excludedPhenotypes, Neoplasm (HP:0002664), an assumed code, and the family history of breast cancer as familyHistory, Breast carcinoma (HP:0003002), as ACTC1 and TRDN carry theirs. Nothing is scored from the family history: the relatives are not genotyped, so LOC_SEG is ND. It most likely explains why the proband was tested.
- LOC ND.\*\* The PVS tab gives no diagnostic yield and there is no affected proband for LOC_PHE to apply to. LOC carries ND as its coded outcome, as on FOXG1 and TRDN.
- POP_FRQ for an absent variant.\*\* gnomAD v4.1 has no call at the site, which is well covered (exome mean depth 67.7, all samples over 20x; genome 32.4, 97% over 20x). The frequency is below the DAFT of 2.2e−4, so 0.0, and the CLN tables stay open. As on NF1 and SCN2A, locusCount is the site's allele number from gnomAD v4.1's all-sites files. The older fixture's DAFT, 1.25e−5, does not follow from the PVS tab's inputs.
- Assay records (new).\*\* The three assays are ExperimentalVariantFunctionalImpactStudyResult records, a VA-Spec 1.1.0 class not used on earlier pages. 1.1.0 gives the class one functionalImpactScore and no categorical result, so the categorical result goes on the functionalAssayResult item and the raw scores under ancillaryResults: three Giacomelli z-scores and four Kotler fitness scores (one per codon), from MaveDB. The Kato per-promoter values were not looked up. The VCEP's rule is a new gene–disease record, assayCalibrationRecord. Is that the right shape, or should the rule sit on the Method?
- Mechanism for MIS_FXN.\*\* SM 20 needs the assay to measure the MDE's mechanism. The PVS tab says LoF is established, and ClinGen gives TP53 haploinsufficiency score 3 for this MDE, so the assay items cite the dosage record. TP53 missense variants can also act dominant-negatively; the Giacomelli wild-type nutlin-3 condition measures that, but the page does not use it separately.
- Exon relevance.\*\* All 34 TP53 protein-coding models in Ensembl 116 hold the VBC, in the exon matching MANE exon 6 of 11, including the N-terminally truncated (Δ40, Δ133, Δ160) and C-terminal (β, γ) isoform models. So All, × 1.0.
- SPL caps on the violet path (affects FBN1, PAH).\*\* As on MYH7 and SCN2A, this page uses SM 6's violet-path caps (SPL_PRD plus SPL_SPA −3.0 to 0, the next held total −8.0 to 0, SPL −8.0 to 0). The scores do not change.
- Penetrance qualifier.\*\* 0.3 is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%. Given the question above, leave the qualifier out?
- sumed, not stated in the sources: the HPO codes ("unaffected" as no Neoplasm, the family history as Breast carcinoma); that the proband is heterozygous; that the categorical result of each assay is the one the PVS tab gives for the three together. Looked up: gnomAD v4.1 coverage (gnomAD browser API) and the site's allele number (gnomAD v4.1 all-sites allele number files); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP and transcripts (Ensembl 116); ClinGen dosage and gene-disease validity; the TP53 VCEP specification (CSpec GN009 v2.4); the Giacomelli and Kotler scores (MaveDB API); the VRS Alleles and the codon 214 SCVs (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case report, the gene-disease validity record. Not in the sources, so left out: sex, age, testing method, relatives, the Kato per-promoter values.
