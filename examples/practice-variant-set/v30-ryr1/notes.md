# V30 RYR1 c.12383C>T

VUS-Low at −0.5: HOD +0.5 (POP 0.0, CLN +0.5, LOC no data) and PFD −1.0 (MIS). The page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. The variant is absent from gnomAD v4.1 at a covered site, so POP_FRQ is 0.0; the PVS tab's penetrance of 0.01 makes the DAFT large (3.8e−4), but that cannot matter for an absent variant. One proband with an MH episode and a positive IVCT is counted as the PVS tab instructs, CONSISTENT with all relevant genes tested: +0.5. REVEL 0.248 is in a benign band, −1.0, and no splice change is predicted. LoF is not the mechanism, but no line that ran uses it: the missense exon-relevance step is skipped for a score of 0 or below. None of the judgement calls below changes the class.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| RYR1 NM_000540.3:c.12383C\>T (p.Ala4128Val) | malignant hyperthermia, susceptibility to, 1 (MONDO:0007783), AD | PVS v30 tab; scores worked from SM 3–6, 18, 19 (November 2026 review version) | PVS-V30-RYR1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:10483](#r-HGNC-10483) or [\#/evidence/svcv4.record:RYR1-malignant-hyperthermia-susceptibility-1.epidemiology](#r-svcv4.record-RYR1-malignant-hyperthermia-susceptibility-1.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -0.5 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +0.5 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +0.5 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +0.5 points |  |
| [CLN_AFF_MONO_CONS_THOR](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.5 points | affectedCaseObservation |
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

HOD sums its three families: POP 0.0, CLN +0.5 and LOC no data, for +0.5. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the variant is absent from gnomAD v4.1 at a covered site, below the DAFT of 3.8e−4. That keeps the CLN_AFF table open. POP_HMZ is not applicable: the MDE's penetrance is 0.01, not near 100%.

### CLN: Clinical observations {#l-CLN}

The proband had an MH episode and a positive IVCT, with CACNA1S ruled out. The PVS tab says to count the case as CONSISTENT with all relevant genes tested and no other variant of interest, since many MHS cases have no genetic cause in the known genes: +0.5. CLN +0.5.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD_INIT is −1.0 (REVEL 0.248, band 0.184 to 0.291). Exon relevance is skipped for a score of 0 or below, so MIS_PRD_EXON_REL is NA, and the mechanism does not enter. MIS_FXN is ND. MIS_INF is ND: the one other change at codon 4128, p.Ala4128Thr, is a one-star VUS. −1.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.004) and Pangolin (0.003) predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22, ClinVar 1210311): a VRS Allele. Its ClinGen Allele Registry id, CA405668522, is not used as the Allele's id. No other variant is counted, so none is here.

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
<td><a href="#r-ga4gh-VA.0GB7_V6kFKKLBxihxQB8pie4IqecAy8r"><span class="cut" title="ga4gh:VA.0GB7_V6kFKKLBxihxQB8pie4IqecAy8r">ga4gh:VA.0GB7_V6kFK…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V30-RYR1.gnomad">svcv4.record:PVS-V30-RYR1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.gnomad">svcv4.record:PVS-V30-RYR1.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.vep">svcv4.record:PVS-V30-RYR1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.revel">svcv4.record:PVS-V30-RYR1.revel/focus</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.spliceai">svcv4.record:PVS-V30-RYR1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.pangolin">svcv4.record:PVS-V30-RYR1.pangolin/focus</a><br />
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
<td><a href="#r-HGNC-10483">HGNC:10483</a></td>
<td><a href="#r-svcv4.record-PVS-V30-RYR1.proband-1">svcv4.record:PVS-V30-RYR1.proband-1/testing/genesTested/0</a><br />
<a href="#r-svcv4.record-RYR1-malignant-hyperthermia-susceptibility-1.epidemiology">svcv4.record:RYR1-malignant-hyperthermia-susceptibility-1.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.vep">svcv4.record:PVS-V30-RYR1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0007783">MONDO:0007783</a></td>
<td><a href="#r-svcv4.record-RYR1-malignant-hyperthermia-susceptibility-1.epidemiology">svcv4.record:RYR1-malignant-hyperthermia-susceptibility-1.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-RYR1-malignant-hyperthermia-susceptibility-1.epidemiology">svcv4.record:RYR1-malignant-hyperthermia-susceptibility-1.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000540.3">NM_000540.3</a></td>
<td><a href="#r-svcv4.record-PVS-V30-RYR1.vep">svcv4.record:PVS-V30-RYR1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.revel">svcv4.record:PVS-V30-RYR1.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.spliceai">svcv4.record:PVS-V30-RYR1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V30-RYR1.pangolin">svcv4.record:PVS-V30-RYR1.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: a personal history of an MH episode and a positive in vitro contracture test, with CACNA1S ruled out. RYR1 and CACNA1S are under genesTested, a field the case model does not have. reportedIn is the study the MHS VCEP cites for this observation. The record holds facts only; phenotype specificity and testing extent are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relatives, and does not say whether a non-genetic cause was excluded.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 query from the PVS v30 tab: the variant is absent. The site's coverage is from the gnomAD browser API, 2026-11-27. The exome and joint allele numbers are the site's, from gnomAD v4.1's all-sites allele number files, 2026-12-09: 1,461,832 in exomes and 152,328 in genomes.

The DAFT calculator inputs, a gene–disease record every RYR1 MHS classification can cite. The DAFT, 0.0001 × 0.10 × 0.76 ÷ 0.01 × ½ = 3.8e−4 (monoallelic), stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The SpliceAI deltas behind SPL_PRD_INIT: none above 0.004, under SM 6's 0.1 line for an unlikely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[RYR1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant, for malignant hyperthermia susceptibility 1 (ClinGen General GCEP, 2020-11-25) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), +2.0 | VUS-Low, −0.5 |
| [POP_FRQ](#l-POP) | 0 (illustrative) | 0.0: absent from gnomAD v4.1 at a covered site; DAFT 3.8e−4 from the PVS tab's inputs |
| [POP_HMZ](#l-POP) | Not captured | NA: penetrance 0.01 is not near 100% |
| [CLN_AFF](#l-CLN) | +2.0 (illustrative), CONSISTENT | +0.5: CLN_AFF_MONO_CONS_THOR, the PVS tab's Table 1 row (SM 4) |
| [MIS](#l-MIS) | 0 (REVEL 0.248, "low") | −1.0: REVEL 0.248 is in the 0.184 to 0.291 band; exon relevance NA; MIS_FXN and MIS_INF ND; kept |
| [SPL](#l-SPL) | "No splice impact" noted under MIS | −1.0 (violet path), scored and not kept |
| [LOC](#l-LOC) | Not captured | ND: no diagnostic yield and no relatives |
| VBC | Placeholder CAID | ClinVar-GKM's VRS Allele (ClinVar 1210311) |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones to check: POP_FRQ 0.0 (SM 3 Figure 1), CLN_AFF_MONO_CONS_THOR +0.5 (SM 4 Table 1), MIS_PRD_INIT_INSILICO −1.0 (SM 6 Figure 2), SPL_PRD_INIT −1.0 (SM 6 violet path) and the choice of MIS over SPL (SM 6 Table 1).
- The Table 1 row.\*\* The PVS tab says to count the proband as CONSISTENT, all relevant genes tested, no other variant of interest, because many MHS cases have no genetic cause in the known genes: +0.5. Table 1's +0.5 CONSISTENT row also needs a non-genetic cause to be unlikely; the PVS tab does not say so, and the case record leaves nonGeneticEtiologyExcluded out, as on ATXN7L3. Table 1 also lists a high number of unexplained cases as one of the conditions of the lower row, so the PVS tab's own reason points to +0.25, not to a lower phenotype category. Read that way: CONSISTENT at +0.25, total −0.75. Read the other way, an MH episode with a positive IVCT meets the diagnostic standard and is SPECIFIC, and the unexplained-case condition puts it in SPECIFIC's lower row: +0.5, the same as this page. SPECIFIC with a non-genetic cause unlikely gives +1.0, total 0.0. All are VUS-Low. The page records what the PVS tab instructs (affects ATXN7L3, ACTC1).
- All relevant genes.\*\* The PVS tab names only CACNA1S as ruled out. The case record lists RYR1 and CACNA1S under genesTested, a field the case model does not have, and carries coversAllGenesRelevantToMde TRUE because the PVS tab says to count the case that way. Is RYR1 plus CACNA1S enough for MHS? If not, the lower row applies: +0.25, total −0.75.
- Table 1's conditions on the VBC.\*\* Table 1 gives points only when POP_FRQ is 0.0 or −1.0 and the VBC's exon is in all clinically relevant transcripts. POP_FRQ is 0.0, and all five full-length protein-coding models in Ensembl 116 hold the exon, so the points stand.
- The DAFT and the low penetrance.\*\* 0.0001 × 0.10 × 0.76 ÷ 0.01 × ½ = 3.8e−4. At full penetrance the same inputs give 3.8e−6, so the PVS tab's 0.01 makes the DAFT 100 times larger. SM 3 asks for the lowest reasonable penetrance, which this follows. For POP_FRQ to reach −1.0, the FAF would need to pass 1.5 times the DAFT, 5.7e−4. The VBC is absent, so no input changes POP_FRQ. The 0.01 looks like the chance that a carrier has an MH reaction, not the penetrance of susceptibility (a positive IVCT), which is the MDE. That will matter on an MHS variant that is in gnomAD.
- RYR1's other MDEs.\*\* ClinGen also curates RYR1-related myopathy, AD and AR, as Definitive. SM 3 says to use the higher DAFT when a gene's MDEs have different inheritance and the split is unclear; with the VBC absent, this does not change POP_FRQ.
- gnomAD absent, with an allele number (affects NF1, HNF4A, ATXN7L3).\*\* gnomAD v4.1 has no call at 19-38561213-C-T, and the site is covered (mean depth 41.4 in exomes, 31.0 in genomes; 100% and 98% of samples over 20x). gnomAD v4.1's all-sites files give the site an allele number of 1,461,832 in exomes and 152,328 in genomes; the exome sub-cohort's locusCount is the first, and the joint locusCount is their sum, 1,614,160. A different change at the same position, 19-38561213-C-G, has the same exome and joint allele numbers.
- POP_HMZ NA.\*\* SM 3 Table 7 counts homozygotes for an AD MDE only when the age-matched penetrance is near 100%; the PVS tab gives 0.01. The VBC is absent in any case. The total is the same as ND.
- A benign in silico score when LoF is not the mechanism.\*\* REVEL 0.248 is in the band from 0.184 to below 0.291, −1.0 (config.py, SM 6 Figure 2). SM 6 skips exon relevance when the in silico points are 0 or below, so MIS_PRD_EXON_REL is NA, and it never uses the mechanism in that step, because predictors score damage from gain and loss of function alike. SM 18's matrix acts only on positive initial points. So the PVS tab's note that LoF is not the mechanism does not touch the −1.0, as on TNNI3 and MYH7 (where the score was 0.0). SM 6 does warn that one predictor score serves every MDE of a gene, and RYR1 has a gain-of-function MDE (MHS) and loss-of-function ones (recessive myopathy). Had the score been 0.0, as in the older fixture, the total would be +0.5, still VUS-Low.
- MIS over SPL.\*\* MIS and SPL are both −1.0. SM 6 keeps the amino acid score when the splice score is negative; its Figure 1 caption says to take the more positive of the two, which here is a tie. Either way the PFD is −1.0.
- MIS_INF ND, and the MHS VCEP.\*\* The one other change at codon 4128 in ClinVar-GKM 1.2 is c.12382G\>A p.Ala4128Thr (ClinVar 2291449), a VUS from Ambry Genetics (one star) for inborn genetic diseases; there is none at c.12384. SM 19 asks for an SVCv4 or three- or four-star classification, so MIS_INF is ND. The ClinGen Malignant Hyperthermia Susceptibility VCEP (clinvar.submitter:508072) has 344 SCVs in ClinVar-GKM and none at the codon other than the VBC's own.
- The VBC's own VCEP record.\*\* The MHS VCEP classifies the VBC as VUS (SCV001810111.3, 2025-09-27), from the same case at PS4_Supporting and REVEL 0.248 at BP4. It is not cited, as on HNF4A: counting the VBC's own classification would be circular. The page does use the study it cites for the case (Miller et al. 2018, PMID 30236257) as the case's reportedIn. The VCEP's wording also allows a positive test in a relative when the proband was not tested; the PVS tab says the individual's own history.
- SPL.\*\* SpliceAI's largest delta is 0.004 and Pangolin's 0.003, below SM 6's 0.1 line, so the lower violet path applies: SPL_PRD_INIT −1.0, not kept.
- LOC ND.\*\* The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.
- Penetrance qualifier.\*\* 0.01 is entered as Typified by low penetrance (HP:4000160), which HPO applies below 20%, as on DICER1. If the 0.01 is the chance of a reaction rather than of susceptibility, the qualifier may say too little.
- sumed, not stated in the sources: that the proband is heterozygous; that Miller et al. 2018 is the report of the PVS tab's individual (the MHS VCEP cites it for the same observation); the HPO codes ("positive IVCT" as Reduced in vitro contracture test threshold). Looked up: gnomAD v4.1 coverage (gnomAD browser API) and the site's allele number (gnomAD v4.1 all-sites allele number files); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, REVEL and transcripts (Ensembl 116); RYR1's gene-disease validity and dosage (ClinGen); the VRS Allele and the codon 4128 SCVs (ClinVar-GKM 1.2, release 2026-11-22); HPO and MONDO labels (OLS). Left as placeholders: the gene-disease validity record, the specification document. Not in the sources, so left out: sex, age, relatives, the testing method, whether a non-genetic cause was excluded, RYR1's diagnostic yield, functional data and the REVEL version.
