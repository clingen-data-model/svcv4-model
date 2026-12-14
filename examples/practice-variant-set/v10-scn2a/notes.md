# V10 SCN2A c.1108T>C

Likely pathogenic at +7.5: HOD +3.5 (POP 0.0, CLN +3.5, LOC 0.0) and PFD +4.0 (MIS). Like NF1 and ACTC1, this page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. It is the first page with a de novo case whose parental relationships are not confirmed. SM 4 Table 3 then scores the case by how often SCN2A-related disorder arises de novo, a rate the PVS tab does not give; the literature puts it above 50%, which gives +3.0. The ClinGen Epilepsy Sodium Channel VCEP classified this variant as a VUS in 2024 from the same evidence; the open questions say why the two differ, and where SCN2A bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| SCN2A NM_001040142.2:c.1108T\>C (p.Phe370Leu) | complex neurodevelopmental disorder (MONDO:0100038), AD | PVS v10 tab; scores worked from SM 3–6, 18, 19 (November 2026 review version) | PVS-V10-SCN2A |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:10588](#r-HGNC-10588) or [\#/evidence/svcv4.record:SCN2A-complex-neurodevelopmental-disorder.epidemiology](#r-svcv4.record-SCN2A-complex-neurodevelopmental-disorder.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +7.5 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +3.5 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +3.5 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +0.5 points |  |
| [CLN_AFF_MONO_CONS_EXCL](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.5 points | affectedCaseObservation |
| [CLN_DNV](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +3.0 points |  |
| [CLN_DNV_CONS_UNCONF_HIGH](#l-CLN) | [CLN_DNV](#l-CLN) | count_times_points | +3.0 points | deNovoCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | 0.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +4.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | +4.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +4.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | +4.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | +4.0 points | inSilicoPrediction |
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

HOD sums its three families: POP 0.0, CLN +3.5 and LOC 0.0, for +3.5. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the variant is absent from gnomAD v4.1 at a well-covered site, below the DAFT of 2.0e−5. That keeps the CLN tables open.

### CLN: Clinical observations {#l-CLN}

The proband (early infantile DEE, exome, no other variant) is CONSISTENT with thorough testing: +0.5 under Table 1. The variant is de novo, but parentage was not confirmed, so Table 3 scores it by how often SCN2A-related disorder is de novo. The literature puts that above 50%, which for a CONSISTENT phenotype gives +3.0. CLN +3.5.

### LOC: Locus data {#l-LOC}

LOC_PHE 0.0: SCN2A explains about 1% of epileptic encephalopathy, in SM 5's \<33% band. No segregation data, so LOC_SEG is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 uses the amino acid path when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

REVEL 0.977 is in the top band: MIS_PRD_INIT +4.0. The VBC's exon is in every full-length transcript, so × 1.0. MIS_FXN is ND. MIS_INF is ND: the two other changes at codon 370 are VUS. +4.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI's largest delta is 0.039, under SM 6's 0.1 threshold for an unlikely splice change: the lower violet path, SPL_PRD_INIT −1.0. Exon relevance is skipped for a negative score, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA349020765, is not used as the Allele's id. There are no other variants.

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
<td><a href="#r-ga4gh-VA.teR2F0M6Edoe1jLZOMp3AuqZB_zmrnP5"><span class="cut" title="ga4gh:VA.teR2F0M6Edoe1jLZOMp3AuqZB_zmrnP5">ga4gh:VA.teR2F0M6Ed…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V10-SCN2A.gnomad">svcv4.record:PVS-V10-SCN2A.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V10-SCN2A.vep">svcv4.record:PVS-V10-SCN2A.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V10-SCN2A.revel">svcv4.record:PVS-V10-SCN2A.revel/focus</a><br />
<a href="#r-svcv4.record-SCN2A.transcripts">svcv4.record:SCN2A.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V10-SCN2A.spliceai">svcv4.record:PVS-V10-SCN2A.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V10-SCN2A.pangolin">svcv4.record:PVS-V10-SCN2A.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript.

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
<td><a href="#r-HGNC-10588">HGNC:10588</a></td>
<td><a href="#r-svcv4.record-SCN2A-complex-neurodevelopmental-disorder.epidemiology">svcv4.record:SCN2A-complex-neurodevelopmental-disorder.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-SCN2A-complex-neurodevelopmental-disorder.de-novo-rate">svcv4.record:SCN2A-complex-neurodevelopmental-disorder.de-novo-rate/value/gene</a><br />
<a href="#r-svcv4.record-SCN2A-epileptic-encephalopathy.diagnostic-yield">svcv4.record:SCN2A-epileptic-encephalopathy.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V10-SCN2A.vep">svcv4.record:PVS-V10-SCN2A.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-SCN2A.transcripts">svcv4.record:SCN2A.transcripts/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0100038">MONDO:0100038</a></td>
<td><a href="#r-svcv4.record-SCN2A-complex-neurodevelopmental-disorder.epidemiology">svcv4.record:SCN2A-complex-neurodevelopmental-disorder.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-SCN2A-complex-neurodevelopmental-disorder.de-novo-rate">svcv4.record:SCN2A-complex-neurodevelopmental-disorder.de-novo-rate/value/condition</a><br />
<a href="#r-svcv4.record-SCN2A-epileptic-encephalopathy.diagnostic-yield">svcv4.record:SCN2A-epileptic-encephalopathy.diagnostic-yield/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-SCN2A-complex-neurodevelopmental-disorder.epidemiology">svcv4.record:SCN2A-complex-neurodevelopmental-disorder.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_001040142.2">NM_001040142.2</a></td>
<td><a href="#r-svcv4.record-PVS-V10-SCN2A.vep">svcv4.record:PVS-V10-SCN2A.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V10-SCN2A.revel">svcv4.record:PVS-V10-SCN2A.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-SCN2A.transcripts">svcv4.record:SCN2A.transcripts/value/transcripts/5/refseq</a><br />
<a href="#r-svcv4.record-PVS-V10-SCN2A.spliceai">svcv4.record:PVS-V10-SCN2A.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V10-SCN2A.pangolin">svcv4.record:PVS-V10-SCN2A.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: early infantile developmental and epileptic encephalopathy, an exome with no other variant, and the variant de novo with parental relationships not confirmed. The two members are the parents, neither with the VBC; confirmedParentalRelationship is FALSE because no identity testing was done. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age or age at onset.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 query from the PVS v10 tab: the variant is absent. The site's coverage is from the gnomAD browser API, 2026-11-27; locusCount is the site's allele number from gnomAD v4.1's all-sites allele number files, 2026-12-09: 1,461,438 in exomes and 152,246 in genomes.

The DAFT calculator inputs, a gene–disease record every SCN2A classification can cite. The DAFT, 0.005 × 0.2 × 0.02 ÷ 0.5 × ½ = 2.0e−5, stays on POP_FRQ's daft data item.

The rate of de novo occurrence behind CLN_DNV_CONS_UNCONF_HIGH, a new gene–disease record. It holds the figure from Zeng et al. 2022 (60 of 72, 83%) and names the lower figure from a study of recurrent variants. It is not the PVS tab's 1%, which is the share of epileptic encephalopathy that SCN2A explains.

The diagnostic yield behind LOC_PHE: the share of epileptic encephalopathy that SCN2A explains. The PVS tab gives only "about 1%", with no study, so the record has no reportedIn.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap. The VCEP's record gives the same score.

The transcript facts behind transcriptRelevance: SCN2A's 11 protein-coding transcripts in Ensembl 116. The 9 that span the VBC all hold it, in the exon matching MANE exon 9 (numbered 9 or 10 by model); the other 2 are partial models that end before it.

The SpliceAI deltas behind SPL_PRD_INIT: every delta is 0.039 or less, under SM 6's 0.1 threshold for an unlikely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[SCN2A gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Epilepsy GCEP, 2019-05-07) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +6.0 | Likely pathogenic, +7.5 |
| [CLN](#l-CLN) | CLN_DNV +2.0 only | +3.5: CLN_AFF +0.5 (CONSISTENT, thorough testing, SM 4 Table 1) and CLN_DNV +3.0 (CONSISTENT, parentage not confirmed, de novo rate \>50%, SM 4 Table 3) |
| LOC_PHE, LOC_SEG | Not encoded | 0.0: SCN2A explains about 1% of epileptic encephalopathy, the \<33% band; LOC_SEG ND |
| [MIS](#l-MIS) | +4.0, one line | +4.0: MIS_PRD +4.0 (REVEL 0.977, × 1.0); MIS_FXN and MIS_INF ND |
| [SPL](#l-SPL) | Not scored ("no splice impact") | −1.0 (violet path), scored and not kept |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: CLN_DNV_CONS_UNCONF_HIGH +3.0 (SM 4 Table 3, the \>50% row), CLN_AFF_MONO_CONS_EXCL +0.5 for the same proband (SM 4 Table 1; SM 4 allows both), MIS_PRD_INIT_INSILICO +4.0 (SM 6 Figure 2), SPL_PRD_INIT −1.0 (SM 6 violet path) and LOC_PHE 0.0 (SM 5).
- The rate of de novo (new).\*\* SM 4 Table 3 needs the share of cases of the MDE that are de novo; the PVS tab does not give it. Zeng et al. 2022, the cohort the case comes from, has 60 of 72 children de novo (83%), so the page uses the \>50% row: +3.0. The rate goes on a new gene–disease record, deNovoRateRecord, and the band on the data item as deNovoRateBand. Other readings: Berecki et al. 2022's 42% (179 people with recurrent variants, biased toward inherited benign familial ones) gives the 10% to 49% row, +2.0, total +6.5 (still Likely pathogenic); "unknown" gives 0.0, total +4.5 (VUS-High). Should the rate be for the lumped MDE as a whole, or for the proband's phenotype (early infantile DEE, where nearly all variants are de novo)? Is one cohort of 72 robust enough?
- The PVS tab's 1% is not a de novo rate.\*\* "SCN2A pathogenic variants contribute to about 1% of epileptic encephalopathies" is locus heterogeneity: the share of the phenotype that SCN2A explains. Read as a de novo rate it would give the ≤9% row, 0.0, and a total of +4.5 (VUS-High). The page uses it as LOC_PHE's diagnostic yield instead.
- LOC_PHE 0.0 or ND (affects ACTC1).\*\* As on ACTC1, the PVS tab's share of the phenotype explained by the gene is taken as the diagnostic yield: about 1%, the \<33% band, 0.0. SM 5 also allows ND where there are no yield data. The total is the same either way. The proband's EIDEE is a narrower phenotype than epileptic encephalopathy as a whole, so its yield would be higher, but no figure is given.
- The VCEP's VUS (new).\*\* The ClinGen Epilepsy Sodium Channel VCEP classified c.1108T\>C as a VUS for complex neurodevelopmental disorder (SCV005061654.1, 2024-06-23, three stars) with PM6_Supporting, PM2_Supporting and PP3_Moderate. Its record names the same case (Zeng et al. 2022, patient 11) and the same REVEL score. SVCv4 gets to Likely pathogenic because Table 3 gives +3.0 for an unconfirmed de novo where the VCEP's PM6 is supporting (about +1), and because REVEL 0.977 earns +4.0 where the VCEP's SCN2A specification caps PP3 at moderate. Is that difference intended? The VCEP record is not cited: it classifies the VBC itself.
- Testing modality.\*\* The PVS tab says the proband had an exome with no other variant. The VCEP's record says the testing for this patient was unclear (epilepsy panel or trio exome), which is why it used PM6, not PS2. The page follows the PVS tab. The VCEP's record also gives the proband's sex (male); the PVS tab does not, so the case record leaves it out.
- Non-genetic cause.\*\* SM 4 Table 1's +0.5 row needs all relevant genes tested, a non-genetic cause unlikely and no other variant of interest. The PVS tab points to the "all relevant genes tested, no other variant" row but does not say a non-genetic cause was excluded, so the case record and data item leave that out, as on NF1. The cannot-be-excluded row gives +0.25, total +7.25 (still Likely pathogenic).
- Parents in the case record.\*\* confirmedParentalRelationship is FALSE. The two members are the parents with vbcExists FALSE, which "de novo" implies but the PVS tab does not state. SM 4 also needs both parents clinically unaffected; the case model has no field for a member's affected status, so it is not recorded. Should members carry it?
- Mechanism (affects ACTC1).\*\* The PVS tab says LoF is an established mechanism, and ClinGen gives SCN2A haploinsufficiency score 3 for this MDE. But early infantile DEE in SCN2A is usually gain of function (Wolff et al. 2017; Berecki et al. 2022), and the lumped MDE covers both. SM 6 does not use mechanism for MIS_PRD, so the score is unchanged. It matters for MIS_FXN (an assay must measure the disease mechanism) and for SM 6's Grantham criteria, which assume LoF. SM 6 notes that a gene with a GoF and a LoF MDE needs care; here both sit in one MDE. Should SVCv4 treat a lumped MDE with two mechanisms differently?
- MIS_INF ND.\*\* ClinVar has two other changes at codon 370, both VUS from GeneDx for "not provided": c.1108T\>G p.Phe370Val (Grantham 50 from Phe) and c.1109T\>G p.Phe370Cys (Grantham 205). The VBC's p.Phe370Leu is Grantham 22. Neither is P/LP or B/LB, so neither counts under SM 6 or SM 19. No other change gives p.Phe370Leu (c.1110T\>A and c.1110T\>G are not in ClinVar). The PVS tab's "Other variants in this codon" list was left blank.
- SPL caps on the violet path (affects FBN1, PAH).\*\* SM 6 caps the violet path's SPL_PRD plus SPL_SPA at −3.0 to 0, the next held total at −8.0 to 0 and SPL at −8.0 to 0. This page uses those caps; the FBN1 and PAH pages carry the yellow-path caps (SPL −8 to +10, SPL_PRD_SPA_FXN −8 to +9) on the same path. The scores do not change.
- Predictor chosen in advance.\*\* The PVS tab gives REVEL 0.977 and BayesDel 0.52. The page uses REVEL, as on FBN1, NF1 and PAH. Both give +4.0.
- Exon relevance with alternative exons.\*\* SCN2A has alternatively spliced exons 5N and 5A near the VBC, but the VBC is in MANE exon 9, downstream of them. Every full-length protein-coding model in Ensembl 116 holds it, including the MANE Plus Clinical transcript; the two models without it are partial models that end before it. So All, × 1.0.
- Penetrance qualifier.\*\* 0.50 is entered as Typified by moderate penetrance (HP:4000159), as for HNF4A.
- sumed, not stated in the sources: the HPO codes (the PVS tab's "early infantile developmental and epileptic encephalopathy" as Epileptic encephalopathy HP:0200134 and Global developmental delay HP:0001263); that both parents were tested; that the proband is heterozygous. Looked up: the de novo rate (Zeng et al. 2022 abstract; the Berecki et al. 2022 figure is from a search summary of the full text, not checked against it); gnomAD v4.1 coverage (gnomAD browser API) and the site's allele number (gnomAD v4.1 all-sites allele number files); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP and transcripts (Ensembl 116); ClinGen dosage and gene-disease validity; the VRS Allele and the codon 370 SCVs (ClinVar-GKM 1.2, release 2026-11-22); the VCEP's evidence summary (ClinGen Evidence Repository). Left as placeholders: the case report, the gene-disease validity record. Not in the sources, so left out: sex, ages, age at onset, whether a non-genetic cause was excluded, the parents' affected status.
