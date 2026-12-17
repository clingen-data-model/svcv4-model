# V12 ADA c.219-2A>G

Likely pathogenic at +7.0: HOD +1.0 (POP 0.0, CLN +1.0, LOC ND) and PFD +6.0 (SPL). There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. This is the second canonical splice page, after ATM, and the first with a splice assay on the VBC. The −2 change is predicted to skip exon 4 in frame, so it takes SM 11's lower orange path; the PVS tab picks the top row (+6.0). The assay agrees with the prediction, so SPL_SPA is scored 0.0. The one proband is homozygous: +1.0 from SM 4's homozygous column. The open questions say where ADA bears on earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| ADA NM_000022.4:c.219-2A\>G | ADA-deficiency SCID (MONDO:0007064), AR | PVS v12 tab; scores worked from SM 3–5, 11, 18, 19 (November 2026 review version) | PVS-V12-ADA |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:186](#r-HGNC-186) or [\#/evidence/svcv4.record:ADA-ADA-SCID.epidemiology](#r-svcv4.record-ADA-ADA-SCID.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +7.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +1.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +1.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +1.0 points |  |
| [CLN_AFF_BIAL_EXCL_HOM](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +1.0 points | affectedCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +6.0 points | variantConsequence |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | +6.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | +6.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | +6.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | +6.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | +6.0 points | proteinConsequencePrediction, criticalRegion, splicePrediction ×2 |
| [PRD_MECH_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | 0.0 points | spliceAssayResult |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | no data |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +1.0 and LOC ND, for +1.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: gnomAD v4.1 has two alleles in different groups, so no FAF, and the highest group frequency, 1.66e−5, is far below 1.5 × the biallelic DAFT of 0.00144. POP_HMZ is not applicable: the PVS tab's penetrance is 0.50, not near 100%, and gnomAD has no homozygotes.

### CLN: Clinical observations {#l-CLN}

Autosomal recessive, so the proband goes to SM 4 Table 2. Homozygous, with a large SCID panel and no other variant of interest: the homozygous column's thorough row, CLN_AFF_BIAL_EXCL_HOM, +1.0.

### LOC: Locus data {#l-LOC}

The PVS tab gives no LOC_PHE points: only the T−B−NK− profile is reported, too little for a yield. LOC_PHE and LOC_SEG are ND, so LOC is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the −2 acceptor change to SM 11, the canonical splice workflow. Its family is SPL, the only candidate, as on ATM. The SPL line is shown in its own section below.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI predicts the exon 4 acceptor lost (0.996). Skipping that 144-nt exon keeps the frame and removes 48 residues, p.(Cys75_Gly122del), so no NMD: the lower orange path. The PVS tab treats the removed region as an entire critical domain: SPL_PRD_INIT +6.0. LoF is established and exon 4 is in every clinically relevant transcript: × 1.0. The RNA data agree with the prediction and show near to complete skipping, so SPL_SPA is 0.0 and SPL_PRD stands. SPL_FXN and SPL_INF are ND. +6.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA252010, is not used as the Allele's id. No other variant is counted, so none is here: c.219-1G\>A is examined in the open questions only.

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
<td><a href="#r-ga4gh-VA.J98ZcCzyy0ohACIA-ANfGFdMKetSvGjk"><span class="cut" title="ga4gh:VA.J98ZcCzyy0ohACIA-ANfGFdMKetSvGjk">ga4gh:VA.J98ZcCzyy0…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V12-ADA.gnomad">svcv4.record:PVS-V12-ADA.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.gnomad">svcv4.record:PVS-V12-ADA.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.gnomad">svcv4.record:PVS-V12-ADA.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.vep">svcv4.record:PVS-V12-ADA.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.spliceai">svcv4.record:PVS-V12-ADA.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.pangolin">svcv4.record:PVS-V12-ADA.pangolin/focus</a><br />
<a href="#r-svcv4.record-ADA.transcripts">svcv4.record:ADA.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.splice-assays">svcv4.record:PVS-V12-ADA.splice-assays/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript. No VCEP record is cited, so no ClinVar condition is needed.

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
<td><a href="#r-HGNC-186">HGNC:186</a></td>
<td><a href="#r-svcv4.record-ADA-ADA-SCID.epidemiology">svcv4.record:ADA-ADA-SCID.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.vep">svcv4.record:PVS-V12-ADA.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-ADA.transcripts">svcv4.record:ADA.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-ADA.exon4-region">svcv4.record:ADA.exon4-region/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0007064">MONDO:0007064</a></td>
<td><a href="#r-svcv4.record-ADA-ADA-SCID.epidemiology">svcv4.record:ADA-ADA-SCID.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-ADA-ADA-SCID.epidemiology">svcv4.record:ADA-ADA-SCID.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000022.4">NM_000022.4</a></td>
<td><a href="#r-svcv4.record-PVS-V12-ADA.vep">svcv4.record:PVS-V12-ADA.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.spliceai">svcv4.record:PVS-V12-ADA.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.pangolin">svcv4.record:PVS-V12-ADA.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-ADA.transcripts">svcv4.record:ADA.transcripts/value/transcripts/2/refseq</a><br />
<a href="#r-svcv4.record-ADA.exon4-region">svcv4.record:ADA.exon4-region/value/transcript</a><br />
<a href="#r-svcv4.record-PVS-V12-ADA.splice-assays">svcv4.record:PVS-V12-ADA.splice-assays/value/transcript</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: SCID with a T−B−NK− lymphocyte subset profile, homozygous for the VBC, tested on a large SCID panel with no other variant of interest. The lymphocyte profile is entered as three HPO terms. reportedIn cites PMID 28266921, inferred from the SCID VCEP's summary of the VBC. The record holds facts only; phenotype specificity and testing extent are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, consanguinity or relatives, and does not say whether a non-genetic cause was excluded.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 result: two alleles in 1,613,984, both in the exomes, one European (non-Finnish) and one in the remaining group. No FAF, no homozygotes. Counts from the gnomAD browser API, 2026-11-27.

The DAFT calculator inputs, a gene–disease record every ADA classification for ADA-SCID can cite. The biallelic DAFT, √(0.0002 × 0.13 ÷ 0.5) × 0.20 = 0.00144, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The SpliceAI deltas behind SPL_PRD_INIT: acceptor loss 0.996, far above SM 11's 0.2 threshold for a likely splice change. The 0.261 acceptor gain is the second product the open questions raise.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing on the acceptor loss; its gain is at a different site from SpliceAI's.

The transcript facts behind transcriptRelevance: ADA's 30 protein-coding transcripts in Ensembl 116. 24 hold MANE exon 4 with its acceptor; 2 are partial models and 4 are full-length models that skip exon 4 along with other exons.

The region behind SPL_PRD_INIT's +6.0, as the PVS tab gives it: residues 74 to 121, which exon 4 encodes, called critical to protein function.

The RNA evidence behind SPL_SPA, as the PVS tab reads it: exon 4 skipping, concordant with the prediction, near to complete. The description says which cells the cited papers used.

ClinGen's gene-disease validity of ADA for severe combined immunodeficiency, autosomal recessive, T cell-negative, B cell-negative, NK cell-negative, due to adenosine deaminase deficiency: Definitive, autosomal recessive (SCID-CID GCEP, 2020-11-19). SVCV4 reads its classification to limit the class (manuscript Table 2); Definitive limits nothing.

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Pathogenic (illustrative), +8.0, which is in the LP range | Likely pathogenic, +7.0 |
| [CLN_AFF](#l-CLN) | +2.0 for one homozygous proband, SPECIFIC | +1.0: CLN_AFF_BIAL_EXCL_HOM (SM 4 Table 2, homozygous column), CONSISTENT |
| [SPL](#l-SPL) | +6.0, all of it on SPL_SPA | +6.0: SPL_PRD +6.0 (lower orange path, top row, × 1.0) and SPL_SPA 0.0 (concordant, near to complete); SPL_FXN and SPL_INF ND |
| [POP](#l-POP) | POP_FRQ 0, biallelic threshold, no DAFT value | POP_FRQ 0.0: two alleles in gnomAD v4.1, no FAF; biallelic DAFT 0.00144. POP_HMZ NA |
| [LOC_PHE](#l-LOC) | Noted in the CLN_AFF description, not scored | ND, as the PVS tab says |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones to check: SPL_PRD_INIT +6.0 (SM 11 Figure 10, top row), SPL_SPA 0.0 (SM 11 Figure 7), CLN_AFF_BIAL_EXCL_HOM +1.0 (SM 4 Table 2), POP_FRQ 0.0 (SM 3), POP_HMZ NA (SM 3 Table 7) and LOC_PHE ND (SM 5).
- Which Figure 10 row (affects ATM).\*\* The PVS tab picks the top row: more than 50% of the protein, or the entire critical functional domain experimentally implicated. Exon 4 is 48 of 363 residues (13.2%), so only the domain wording gives +6.0; the PVS tab treats the deleted region itself as the critical domain, citing PMID 3182793. That abstract reports no enzyme activity from mutant ADA coding sequences, but does not say the exon 4 deletion was tested. If the region is only part of a critical domain, the row is +4.0 (total +5.0, VUS-high). On size alone, more than 10%, it is +2.0 (total +3.0, VUS-mid). ATM took +4.0 for part of a domain. The data item records criticalDomainImpact "entire", which tells the two rows apart; ATM's is "portion".
- SPL_SPA is scored, not ND.\*\* SM 11 sends the lower orange path's assay step to the upper orange one (Figure 7): data present, SPL_PRD positive, assay concordant, near to complete aberrant product, so 0% of SPL_PRD, SPL_SPA 0.0. The PVS tab says the same. Had the assay shown only a substantial aberrant product, SPL_SPA would be −1.5 (total +5.5, VUS-high); incomplete, −6.0 (total +1.0, VUS-low). spliceAssayResult gains concordantWithPrediction, the fact Figure 7 reads first; LDLR asked for it (affects LDLR).
- Whose RNA.\*\* The PVS tab says RT-PCR in the proband. The RNA work it rests on (PMIDs 3475710 and 3182793, 1987 and 1988) used cell line GM2825A, from a compound heterozygous patient (the other allele p.Ala329Val), by cDNA cloning and S1 nuclease mapping. Full-length and exon 4-skipped mRNA were equal, which this page reads as near to complete skipping of the VBC allele. The homozygous proband is a different, later patient. The page records the PVS tab's reading. Either way the RNA came from a patient, so the item's sampleSource is patient; which patient is left to the record. Is near to complete right for this evidence?
- Two predicted products (affects ATM).\*\* SpliceAI and Pangolin both call the acceptor lost (0.996, −0.854). Each also gains a cryptic acceptor inside exon 4 at about 0.26: SpliceAI at 13 nt (frameshift, stop at codon 83, NMD: the yellow path, also +6.0 × 1.0, total unchanged); Pangolin at 24 nt (in frame, 8 residues, 2.2%: a lower orange row under 10%, 0.0, total +1.0). The RNA data show exon 4 skipping, so the page follows it, as the PVS tab does.
- Exon relevance.\*\* 24 of ADA's 30 protein-coding models in Ensembl 116 hold MANE exon 4. Two of the other six are partial models; four are full-length models that skip exon 4 with other exons, and one of them (ENST00000695889) is tagged GENCODE Primary. The PVS tab says the exon is in the clinically relevant transcripts, so the tier is All, × 1.0. As Most, × 0.5: SPL_PRD +3.0 (total +4.0, VUS-high). LoF Established is from the PVS tab: ADA has no ClinGen dosage curation, so the source is the gene-disease validity placeholder.
- SPL_FXN ND.\*\* PMID 3182793's expression data are protein-level, which SM 11 would place under SPL_FXN. The PVS tab uses them for the critical region instead, so the page does not count them twice. Scored under SM 20 at +1.0 (supporting), the total would be +8.0, still LP; it would take +3.0 (the held total's +9.0 cap) to reach Pathogenic at +10.0.
- SPL_INF ND.\*\* The other P/LP variant at the acceptor, c.219-1G\>A, is LP from Counsyl with no assertion criteria and is no longer maintained (no stars). The PVS tab says not to count it, and it fails SM 19's three-star bar anyway. Counted as LP, SPL_INF +1.0 (total +8.0, still LP). ClinVar-GKM has c.219-1G\>T with no germline classification. Neither is in the bundle. Should examined but ineligible variants be recorded, as asked on LDLR, PAH and ATM?
- Homozygous column (affects PAH, ATM, LDLR).\*\* SM 4 Table 2's homozygous column gives +1.0 in both thorough rows and +0.5 in the incomplete row, so the registry has two codes, CLN_AFF_BIAL_EXCL_HOM and CLN_AFF_BIAL_OPEN_HOM; the co-occurrence likelihood is not read for a homozygote, and there is no gnomAD co-occurrence record. The item has no secondAllele (the second allele is the VBC itself), so circularity does not arise. Should a homozygous item say so explicitly?
- Thorough testing.\*\* The PVS tab puts the proband under "SPECIFIC ... all relevant genes tested ... no other variant of interest", which is Table 1's wording. Table 2 has only CONSISTENT, so the item carries CONSISTENT, as PAH and ATM did; LDLR's biallelic proband carries SPECIFIC (affects LDLR). The large SCID panel gives THOROUGH. The PVS tab does not say a non-genetic cause is unlikely, so the case leaves it out, as ATM's did. If that bars the thorough row, CLN_AFF_BIAL_OPEN_HOM +0.5 (total +6.5, still LP).
- Consanguinity and identity by descent.\*\* SM 4 builds the lower homozygous weight in for these, so the page adds nothing. The PVS tab says nothing about consanguinity, and the case model has no field for it. The case is inferred to be from an Iranian SCID cohort (PMID 28266921), where consanguinity is common; that is not stated in the sources.
- Case citation.\*\* reportedIn is PMID 28266921 (Fazlollahi et al. 2017), inferred from the SCID VCEP's PM3 for the VBC, which cites one homozygous SCID patient. The PVS tab cites no case report. This follows PAH.
- POP_FRQ with two singletons.\*\* gnomAD v4.1 has 2 alleles in 1,613,984 (exomes only), one European (non-Finnish) and one in the remaining group, with no FAF and no homozygotes. SM 3 scores AC 1 as 0.0 because there is no FAF; here AC is 2 but there is still no FAF. The page compares the highest group frequency, 1.66e−5 (remaining, which is not a grpmax group), with 1.5 × DAFT (0.00216): 0.0 either way.
- DAFT inputs.\*\* The calculator's biallelic setting, as the PVS tab asks: √(0.0002 × 0.13 ÷ 0.5) × 0.20 = 0.00144. A prevalence of 1 in 5,000 is far above usual estimates for SCID as a whole, and a penetrance of 0.50 is low for ADA-SCID. Neither changes POP_FRQ here, but the penetrance sets POP_HMZ and the penetrance qualifier.
- POP_HMZ NA (affects PAH, ATM).\*\* SM 3 Table 7 counts homozygotes for an AR MDE only when its age-matched penetrance is near 100%. The PVS tab gives 0.50, so the line is NA, as on FOXG1. gnomAD has no homozygotes, so it would score 0.0 anyway, with the same total. PAH and ATM, both AR, do not show the line.
- LOC_PHE ND.\*\* The PVS tab says ADA-SCID can earn LOC_PHE with more phenotype detail (it points to the SCID VCEP's PP4 criteria), but only the T−B−NK− profile is given, so no points. SM 5 allows 0.0 or ND when the yield criteria are not met; the page uses ND, with no yield record. 0.0 gives the same total. With LOC_SEG also ND, LOC is coded ND, as on FOXG1.
- VCEP record left out.\*\* The SCID VCEP classifies the VBC LP (SCV004102820.1: PVS1_Strong, PM3_Supporting, PM2_Supporting). It is the VBC's own classification, so it is not cited, as on HNF4A. The PVS tab's variant impact text repeats its summary.
- Penetrance qualifier.\*\* 0.50 is entered as Typified by moderate penetrance (HP:4000159), as for HNF4A.
- sumed, not stated in the sources: the HPO codes for the lymphocyte profile; that the proband is the homozygote of PMID 28266921; that the SCID panel covers all relevant genes; that four full-length Ensembl models without exon 4 are not clinically relevant; that the S1 mapping means near to complete skipping. Looked up: gnomAD v4.1 counts (gnomAD API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, transcripts and the CDS used to work out p.(Cys75_Gly122del) and the cryptic-acceptor products (Ensembl 116); ClinGen dosage (ADA not curated); the VRS Allele and the ClinVar SCVs for the VBC and c.219-1G\>A (ClinVar-GKM 1.2, release 2026-11-22); PubMed abstracts for PMIDs 3475710, 3182793 and 28266921. Left as placeholders: the specification document. Not in the sources, so left out: sex, age, consanguinity, relatives, whether a non-genetic cause was excluded, the RNA assay's sample and method details.
