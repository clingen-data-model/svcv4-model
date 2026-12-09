# V27 MYOC c.719A>G

Likely benign at −1.0: HOD 0.0 (POP 0.0, CLN no data, LOC no data) and PFD −1.0 (MIS). The total sits on the Likely benign line, and the one point that puts it there is REVEL. REVEL 0.205 is in the calibrated band from 0.184 to 0.291, −1.0 points (SM 6). Exon relevance is skipped for a score of zero or below, so the −1.0 passes through, and no splice change is predicted. The variant is far too rare for POP_FRQ to score: its filtering allele frequency in gnomAD v4.1 is about 0.002 times the DAFT, so POP_FRQ is 0.0 and the clinical lines stay open. The PVS tab says it has not been seen in a glaucoma proband, so CLN and LOC have no data. The Glaucoma VCEP calls the VBC a VUS from the same evidence; the difference is its rarity code, which SVCv4 does not have. Like TNNI3, the page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| MYOC NM_000261.2:c.719A\>G (p.Glu240Gly) | open-angle glaucoma (MONDO:0005338), AD | PVS v27 tab; scores worked from SM 3–6, 18, 19 (November 2026 review version) | PVS-V27-MYOC |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:7610](#r-HGNC-7610) or [\#/evidence/svcv4.record:MYOC-open-angle-glaucoma.epidemiology](#r-svcv4.record-MYOC-open-angle-glaucoma.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -1.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data |  |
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

HOD is 0.0: POP_FRQ scores 0.0, and CLN and LOC have no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the grpmax FAF in gnomAD v4.1, 1.83e−6 (non-Finnish European), is 0.002 times the DAFT of 8.9e−4, under the 1.5-times line. SM 3 leaves the clinical lines open. POP_HMZ is not applicable: the MDE's penetrance is 0.56, not near 100%, and gnomAD has no homozygote.

### CLN: Clinical observations {#l-CLN}

The PVS tab says the VBC has not yet been seen in a proband with juvenile or primary open-angle glaucoma. CLN_AFF is ND, and so is CLN.

### LOC: Locus data {#l-LOC}

No diagnostic yield is given and no proband is counted, so LOC_PHE is ND. No segregation data, so LOC_SEG is ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD_INIT is −1.0 (REVEL 0.205, band 0.184 to 0.291). Exon relevance is skipped for a score of 0 or below, so MIS_PRD_EXON_REL is NA. MIS_FXN is ND. MIS_INF is ND: no other variant at codon 240 is in ClinVar. −1.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.009) and Pangolin (0.044) predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA343726916, is not used as the Allele's id. No other variant is cited.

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
<td><a href="#r-ga4gh-VA.ozPALJP3f8mRkJEKmUSSSTQtZ3ICKtBx"><span class="cut" title="ga4gh:VA.ozPALJP3f8mRkJEKmUSSSTQtZ3ICKtBx">ga4gh:VA.ozPALJP3f8…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V27-MYOC.gnomad">svcv4.record:PVS-V27-MYOC.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.gnomad">svcv4.record:PVS-V27-MYOC.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.gnomad">svcv4.record:PVS-V27-MYOC.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.vep">svcv4.record:PVS-V27-MYOC.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.revel">svcv4.record:PVS-V27-MYOC.revel/focus</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.spliceai">svcv4.record:PVS-V27-MYOC.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.pangolin">svcv4.record:PVS-V27-MYOC.pangolin/focus</a><br />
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
<td><a href="#r-HGNC-7610">HGNC:7610</a></td>
<td><a href="#r-svcv4.record-MYOC-open-angle-glaucoma.epidemiology">svcv4.record:MYOC-open-angle-glaucoma.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.vep">svcv4.record:PVS-V27-MYOC.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0005338">MONDO:0005338</a></td>
<td><a href="#r-svcv4.record-MYOC-open-angle-glaucoma.epidemiology">svcv4.record:MYOC-open-angle-glaucoma.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-MYOC-open-angle-glaucoma.epidemiology">svcv4.record:MYOC-open-angle-glaucoma.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000261.2">NM_000261.2</a></td>
<td><a href="#r-svcv4.record-PVS-V27-MYOC.vep">svcv4.record:PVS-V27-MYOC.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.revel">svcv4.record:PVS-V27-MYOC.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.spliceai">svcv4.record:PVS-V27-MYOC.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V27-MYOC.pangolin">svcv4.record:PVS-V27-MYOC.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The gnomAD v4.1 result from the PVS v27 tab's link, from the gnomAD browser API, 2026-11-27: 6 alleles in 1,614,146, all in exomes and all in the non-Finnish European group, which sets the grpmax FAF. The exome FAF is given because it falls in the same band. There is no case record: the PVS tab says the VBC has not yet been seen in a proband. An attribute or record left out means the curator did not find or report it.

The DAFT calculator inputs, a gene–disease record every MYOC glaucoma classification can cite. The DAFT, 1/24 × 0.04 × 0.60 ÷ 0.56 × ½ = 8.9e−4 (monoallelic), stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The SpliceAI deltas behind SPL_PRD_INIT: none above 0.009 on the MANE transcript, under SM 6's 0.1 line for an unlikely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[MYOC gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Glaucoma and Neuro-Ophthalmology GCEP, 2022-02-17) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), 0.0 | Likely benign, −1.0 |
| [POP_FRQ](#l-POP) | 0 (illustrative) | 0.0: grpmax FAF 1.83e−6 (nfe, 6 alleles) is 0.002 times the DAFT of 8.9e−4, under the 1.5-times line |
| [POP_HMZ](#l-POP) | Not captured | NA: no homozygotes, and penetrance 0.56 is not near 100% |
| CLN, LOC | No points, no lines ("none countable") | ND: not yet seen in a proband, and no diagnostic yield or relatives |
| [MIS](#l-MIS) | 0 (REVEL 0.205 read as low but neutral) | −1.0 (REVEL band 0.184 to 0.291), kept; exon relevance NA, MIS_FXN and MIS_INF ND |
| [SPL](#l-SPL) | "No splice impact" captured, not scored | −1.0 (violet path), scored and not kept |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: MIS_PRD_INIT_INSILICO −1.0 (SM 6 Figure 2), POP_FRQ 0.0 (SM 3 Figure 1), MIS_INF ND (SM 6 and SM 19), SPL_PRD_INIT −1.0 (SM 6 Figure 19) and CLN and LOC ND (SM 4, SM 5).
- The total is on the class line.\*\* SVCv4 puts Likely benign at above −4.0 to −1.0 and VUS-Low at above −1.0 (manuscript, November 2026 review version, Table 1). The one point that makes the variant Likely benign is REVEL's. The older fixture read REVEL 0.205 as low but neutral: MIS 0.0, total 0.0, VUS-Low, a class change. The calibrated band (repo config.py, from SM 6 Figure 2) gives −1.0 from 0.184 up to 0.291; a REVEL under 0.184 would give −2.0, total −2.0, still Likely benign.
- The VBC's own VCEP classification differs (affects ACVRL1, PAH).\*\* The Glaucoma VCEP calls the VBC a VUS (SCV003836518.2, three stars, evaluated 2025-11-12) from BP4 (REVEL 0.205, its 0.184 to 0.290 band) and PM2_Supporting (rare in gnomAD), summing to 0. The PVS tab's text follows that summary. SVCv4 gives no points for rarity (SM 3), so the PM2 point drops out and BP4's reading alone is left: −1.0, Likely benign. The record is left out of the tree and the bundle, as on ACVRL1 and PAH. Cite it as a check, or leave it out?
- The frequency band.\*\* The DAFT is 1/24 × 0.04 × 0.60 ÷ 0.56 × ½ = 8.9e−4. The grpmax FAF, 1.83e−6 (non-Finnish European, 6 alleles, all exomes), is 0.002 times it, far under the 1.5-times line: POP_FRQ 0.0, and the gate for CLN_AFF and CLN_DNV is open (SM 3). The PVS tab's prevalence, 1 in 24, is high, which raises the DAFT; no plausible input moves the band, since the DAFT would have to fall below 1.2e−6. The exome FAF (1.94e−6) gives the same.
- VCEP thresholds and the calculator (affects ACVRL1).\*\* SM 3 prefers a VCEP threshold where one exists. The Glaucoma VCEP's MYOC specification (CSpec GN019, v2.1) sets BS1 (strong) at 0.1% and BA1 at 1%, with PM2_Supporting at 0.01% or less. The calculator's lines from the PVS tab's inputs are 0.134% (−1.0), 0.446% (−3.0) and 1.34% (−6.0). So the VCEP's BS1 sits below the calculator's first line, and its BA1 below the −6.0 line: a MYOC variant between 0.1% and 0.134% gets strong benign evidence from the VCEP and none from the calculator. The VBC, at 0.0002%, meets no threshold either way, so the score is the same. The VCEP's SCV cites specification v2.0.0; the current one is v2.1.
- POP_HMZ.\*\* gnomAD has no homozygote. SM 3 Table 7 counts homozygotes for an AD MDE only when the age-matched penetrance is near 100%; the PVS tab gives 0.56, so the line is NA, as on TNNI3. ND would give the same total.
- CLN and LOC ND.\*\* The PVS tab says the VBC has not yet been seen in a proband with juvenile or primary open-angle glaucoma, so CLN_AFF is ND and so is CLN; POP_FRQ 0.0 leaves the gate open, so NA does not fit. Only CLN_AFF is listed, since that is what the PVS tab speaks to (AIPL1 lists no CLN sub-line; TNNI3 lists CLN_AFF and CLN_UAF). LOC_PHE is ND (no diagnostic yield, no proband) and LOC_SEG ND (no relatives). Ensembl lists an HGMD entry at this position (CM1110782), which was not looked up; if it reports an affected proband, CLN_AFF would have data.
- Exon relevance for a negative score.\*\* SM 6 skips the exon relevance step when the initial missense score is zero or below and codes MIS_PRD from −4.0 to 0.0 directly, and SM 18 applies its matrix to positive initial points only. So MIS_PRD_EXON_REL is NA, as on TNNI3, and the −1.0 passes through. Applying the step would change nothing here: every protein-coding MYOC model in Ensembl 116 carries the change as missense.
- LoF not the mechanism.\*\* SM 6 does not use mechanism on the missense amino acid path, because calibrated predictors score damage of any kind, gain or loss of function. So a benign REVEL score counts the same whatever the mechanism, and the page uses it in full. The violet SPL path does not use mechanism either. The one place it bears is MIS_INF, where SM 6 says its Grantham rules assume loss of function; with no informative variant it changes nothing. ClinGen has no dosage curation for MYOC. If a benign score were set aside for a non-LoF MDE: MIS 0.0, total 0.0, VUS-Low.
- MIS_INF ND.\*\* ClinVar-GKM 1.2 (release 2026-11-22) has no variant at c.718 to c.720 other than the VBC, which agrees with the PVS tab. With no informative variant, SM 6 and SM 19 code the line ND.
- MIS over SPL.\*\* Both families score −1.0. SM 6 uses the amino acid path whenever the splice path is negative, so MIS is kept; the total is the same either way. SpliceAI's largest delta is 0.009 and Pangolin's 0.044, both under SM 6's 0.1 line for unlikely. The VBC is 11 bases from the end of exon 2; SpliceAI sees no change at its donor.
- Predictor chosen in advance.\*\* The PVS tab gives REVEL only, and the VCEP's specification names REVEL; the page uses it. VEP's SIFT (0.09, tolerated) and PolyPhen (0.135, benign) are not calibrated under SM 6 and are left out.
- Penetrance qualifier.\*\* 0.56 is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%, as for TNNI3.
- sumed, not stated in the sources: nothing beyond the PVS tab's inputs. Looked up: gnomAD v4.1 counts, FAF and coverage (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP (Ensembl 116); ClinGen gene-disease validity and dosage (none for MYOC); the Glaucoma VCEP's MYOC specification (CSpec GN019); the VBC's VRS Allele, the VCEP's SCV of the VBC and the codon 240 variants (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the gene-disease validity record, the specification document. Not in the sources, so left out: probands, relatives, MYOC's diagnostic yield, functional data, the HGMD entry's content and the REVEL version.
