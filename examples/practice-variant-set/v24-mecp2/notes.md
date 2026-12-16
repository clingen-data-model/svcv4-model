# V24 MECP2 c.907_1080del

Likely pathogenic at +7.0: HOD +1.0 (POP 0.0, CLN +1.0, LOC ND) and PFD +6.0 (CDS). This is the first X-linked page and the first in-frame deletion outside a repeat. The deletion removes 58 residues (11.6%) from the last exon, including the whole of the short TRD region the VCEP names as critical, so SM 10's top row gives +6.0. The two affected females count under SM 4's monoallelic table, as the PVS tab says for an X-linked dominant MDE: +0.5 each. The two P deletions inside the VBC are classified only by one lab, at one star, so CDS_INF is ND under SM 19; counting them would make the variant Pathogenic at +10.0. There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| MECP2 NM_001110792.2:c.907_1080del (p.Ile305_Ser362del; the PVS tab writes p.Ser303_Glu360del) | Rett syndrome (MONDO:0010726), XLD | PVS v24 tab; scores worked from SM 3–5, 7, 10, 18, 19 (November 2026 review version) | PVS-V24-MECP2 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition Labcorp classified the two contained deletions for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:6990](#r-HGNC-6990) or [\#/evidence/svcv4.record:MECP2-Rett-syndrome.epidemiology](#r-svcv4.record-MECP2-Rett-syndrome.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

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
| [CLN_AFF_MONO_CONS_EXCL](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +1.0 points | affectedCaseObservation ×2 |
| [CLN_DNV](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data |  |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +6.0 points | variantConsequence, splicePrediction ×2 |
| [CDS](#l-CDS) | [PFD](#l-PFD) | sum_with_cap | +6.0 points |  |
| [CDS_PRD_FXN](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | +6.0 points |  |
| [CDS_PRD](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | product | +6.0 points |  |
| [CDS_PRD_INIT](#l-CDS) | [CDS_PRD](#l-CDS) | value_by_path | +6.0 points | proteinConsequencePrediction, criticalRegion |
| [PRD_MECH_EXON_REL](#l-CDS) | [CDS_PRD](#l-CDS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [CDS_FXN](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | classify_and_combine | no data |  |
| [CDS_INF](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | no data | informativeVariant ×2 |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +1.0 and LOC ND, for +1.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the deletion is absent from gnomAD v4.1, and the DAFT from SM 3's X-linked dominant combined table (1 in 10,000, 0.80) is 0.0000833. POP_HMZ is not applicable: the penetrance is 0.80, not near 100%, and gnomAD has no hemizygotes.

### CLN: Clinical observations {#l-CLN}

Rett syndrome is entered as X-linked dominant, so under SM 4 both affected females go to Table 1. The PVS tab puts both in the CONSISTENT row with all relevant genes tested and no other variant of interest: +0.5 each, CLN_AFF +1.0. De novo status is not given, so CLN_DNV is ND.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the in-frame deletion to SM 10, so CDS is the only candidate. SpliceAI and Pangolin predict no splice effect on the MANE transcripts, so there is no SPL candidate; the two predictions sit beside variantConsequence. PFD selects CDS, and its evidenceOutcome names it.

### CDS: An in-frame VBC that alters the coding sequence {#l-CDS}

The deletion is not in a repeat, so SM 10's second branch applies. It removes 58 of 498 residues (11.6%) and the whole of the VCEP's critical TRD region (314–318): Figure 5's top row, CDS_PRD_INIT +6.0. LoF is established and the last exon is in both MANE transcripts: × 1.0. CDS_FXN is ND. The two P deletions inside the VBC are recorded on CDS_INF, but each is a one-star Labcorp record for another MDE, so CDS_INF is ND. +6.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele whose state is a ReferenceLengthExpression, since the 174 deleted bases can shift by six. Its ClinGen Allele Registry id, CA274615, is not used as the Allele's id. The two contained deletions are ClinVar CategoricalVariants, each with its member Allele.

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
<td><a href="#r-ga4gh-VA.rAb1IrhkIM5OQt5d64MsLObTJsUF3hQE"><span class="cut" title="ga4gh:VA.rAb1IrhkIM5OQt5d64MsLObTJsUF3hQE">ga4gh:VA.rAb1IrhkIM…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V24-MECP2.gnomad">svcv4.record:PVS-V24-MECP2.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V24-MECP2.vep">svcv4.record:PVS-V24-MECP2.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V24-MECP2.spliceai">svcv4.record:PVS-V24-MECP2.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V24-MECP2.pangolin">svcv4.record:PVS-V24-MECP2.pangolin/focus</a><br />
<a href="#r-svcv4.record-MECP2.transcripts">svcv4.record:MECP2.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-1076937">clinvar:1076937</a></td>
<td><a href="#r-clinvar.submission-SCV001592909.7">clinvar.submission:SCV001592909.7/proposition/subject</a><br />
<a href="#l-CDS">CDS_INF › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.en3Dq_ROLLiw0bK3ZwKeV60SMljSEnY9"><span class="cut" title="ga4gh:VA.en3Dq_ROLLiw0bK3ZwKeV60SMljSEnY9">ga4gh:VA.en3Dq_ROLL…</span></a></td>
<td><a href="#r-clinvar-1076937">clinvar:1076937/constraints/0/allele</a><br />
<a href="#r-clinvar-1076937">clinvar:1076937/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-1006548">clinvar:1006548</a></td>
<td><a href="#r-clinvar.submission-SCV001492857.6">clinvar.submission:SCV001492857.6/proposition/subject</a><br />
<a href="#l-CDS">CDS_INF › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.JT4pu9TseaYWUX09mVG7OsEGDWwn8Rdc"><span class="cut" title="ga4gh:VA.JT4pu9TseaYWUX09mVG7OsEGDWwn8Rdc">ga4gh:VA.JT4pu9Tsea…</span></a></td>
<td><a href="#r-clinvar-1006548">clinvar:1006548/constraints/0/allele</a><br />
<a href="#r-clinvar-1006548">clinvar:1006548/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's severe neonatal-onset encephalopathy with microcephaly (clinvar.trait:1150), the condition Labcorp classified the two contained deletions for. ClinVar relates it to MONDO:0010397, not to the MDE.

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
<td><a href="#r-HGNC-6990">HGNC:6990</a></td>
<td><a href="#r-svcv4.record-MECP2-Rett-syndrome.epidemiology">svcv4.record:MECP2-Rett-syndrome.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V24-MECP2.vep">svcv4.record:PVS-V24-MECP2.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-PVS-V24-MECP2.vep">svcv4.record:PVS-V24-MECP2.vep/value/transcriptConsequences/1/gene</a><br />
<a href="#r-svcv4.record-MECP2.transcripts">svcv4.record:MECP2.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-MECP2.trd-critical-region">svcv4.record:MECP2.trd-critical-region/value/gene</a><br />
<a href="#r-svcv4.record-MECP2.clingen-dosage">svcv4.record:MECP2.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV001592909.7">clinvar.submission:SCV001592909.7/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV001492857.6">clinvar.submission:SCV001492857.6/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0010726">MONDO:0010726</a></td>
<td><a href="#r-svcv4.record-MECP2-Rett-syndrome.epidemiology">svcv4.record:MECP2-Rett-syndrome.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-MECP2.clingen-dosage">svcv4.record:MECP2.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0001423">HP:0001423</a></td>
<td><a href="#r-svcv4.record-MECP2-Rett-syndrome.epidemiology">svcv4.record:MECP2-Rett-syndrome.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_001110792.2">NM_001110792.2</a></td>
<td><a href="#r-svcv4.record-PVS-V24-MECP2.vep">svcv4.record:PVS-V24-MECP2.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V24-MECP2.spliceai">svcv4.record:PVS-V24-MECP2.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V24-MECP2.pangolin">svcv4.record:PVS-V24-MECP2.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-MECP2.transcripts">svcv4.record:MECP2.transcripts/value/transcripts/1/refseq</a><br />
<a href="#r-svcv4.record-MECP2.trd-critical-region">svcv4.record:MECP2.trd-critical-region/value/transcript</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-1150">clinvar.trait:1150</a></td>
<td><a href="#r-clinvar.submission-SCV001592909.7">clinvar.submission:SCV001592909.7/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV001492857.6">clinvar.submission:SCV001492857.6/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: an affected female with seizures, left hemisphere atrophy on brain MRI, intellectual disability and dysmorphic features, heterozygous for the VBC by exome sequencing. The left-sided atrophy is entered as Cerebral cortical hemiatrophy, without laterality. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no age, de novo status or relatives, and does not say whether a non-genetic cause was excluded.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: an affected female noted to have atypical Rett syndrome, heterozygous for the VBC by exome sequencing. The PVS tab gives no other features, so the diagnosis is entered as clinicalDiagnosis and the record has no phenotypes. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no age, de novo status or relatives, and does not say whether a non-genetic cause was excluded.

The gnomAD v4.1 result: no call of the deletion. locusCount is the allele number at the deletion's first base, from the neighbouring calls; quality measures give the coverage over the 174 bases. From the gnomAD browser API, 2026-11-27.

The DAFT binning inputs, a gene–disease record every MECP2 classification for Rett syndrome can cite. The DAFT, 0.0000833 from SM 3's X-linked dominant combined table, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the two MANE transcripts are shown.

The SpliceAI deltas beside variantConsequence: none above 0.077.

The Pangolin scores beside variantConsequence. Its −0.625 is the loss of an acceptor inside the deleted bases that only a minor model uses.

The transcript facts behind transcriptRelevance: MECP2's nine protein-coding transcripts in Ensembl 116. Four hold the VBC in a coding exon, among them both MANE transcripts.

The region behind CDS_PRD_INIT's +6.0: the five TRD residues the VCEP names as critical, as its MECP2 specification and the PVS tab give them.

The mechanism behind transcriptRelevance's Established: ClinGen's haploinsufficiency score of 3 for MECP2 and Rett syndrome.

Labcorp's classification of c.954_962del (p.Lys319_Arg321del), Pathogenic, one star, as ClinVar-GKM 1.2 has it. CDS_INF records it but does not count it.933_968del, has the same shape.

Same shape as clinvar.submission:SCV001592909.7.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[MECP2 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, X-linked (ClinGen Rett and Angelman-like Disorders GCEP, 2018) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +6.0 | Likely pathogenic, +7.0 |
| [CLN_AFF](#l-CLN) | +2.0 for two affected females, CONSISTENT | +1.0: CLN_AFF_MONO_CONS_EXCL, +0.5 for each of the two (SM 4 Table 1) |
| [CDS](#l-CDS) | +4.0, CDS_PRD only | +6.0: CDS_PRD_INIT +6.0 (SM 10 Figure 5 top row, the whole critical TRD region removed) × 1.0; CDS_FXN ND; CDS_INF ND (the two contained P deletions are one-star records) |
| [POP](#l-POP) | POP_FRQ 0, binning, no DAFT value | POP_FRQ 0.0: absent from gnomAD v4.1; DAFT 0.0000833 (SM 3 X-linked dominant combined table, 1 in 10,000, 0.80). POP_HMZ NA |
| Protein change | p.Ser303_Glu360del | p.Ile305_Ser362del, as VEP and ClinVar give it by the HGVS 3' rule |
| CLN_DNV, LOC | Not encoded | CLN_DNV ND; LOC_PHE and LOC_SEG ND |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones to check: CDS_PRD_INIT +6.0 (SM 10 Figure 5), the exon tier All × 1.0 (SM 18), CLN_AFF_MONO_CONS_EXCL +0.5 each (SM 4 Table 1), POP_FRQ 0.0 (SM 3 Table 6) and CDS_INF ND (SM 10 Figure 7, SM 19).
- Which Figure 5 row (affects ADA, RUNX1, ATM).\*\* SM 10 Figure 5 is read from the top. The deletion removes all of the region the Rett and Angelman-like VCEP names as the critical part of the TRD for PM1 (NM_004992 302–306, PIKKR, holding Arg306; 314–318 here), and the PVS tab says loss of that region can cause Rett syndrome. Read as an entire critical domain experimentally implicated in the mechanism, the top row gives +6.0 (total +7.0, LP). It is five residues, and SM 7 asks for a robust threshold before calling a region a critical domain. Read as part of the TRD (285–313 in the PVS tab, NM_004992 numbering), the second row gives +4.0 (total +5.0, VUS-high). On size alone, more than 10% but not 25%, +2.0 (total +3.0, VUS-mid). No indel predictor was given, so the predictor rows do not arise. ADA took the top row for a region the PVS tab called critical; RUNX1 took the second row for part of a domain. The older fixture had +4.0.
- CDS_INF and SM 19's bar (affects NF1).\*\* The PVS tab names two P deletions wholly inside the VBC, c.954_962del and c.933_968del. Both are smaller and inside the deleted block, so SM 10's rule that a pathogenic informative variant be no more damaging than the VBC holds. But each has a single classification, Labcorp's P at one star (criteria provided, single submitter), and SM 19 counts only SVCv4 classifications or three- or four-star records. Labcorp also classified them for severe neonatal-onset encephalopathy with microcephaly, an allelic MDE with the same LoF mechanism; SM 19 allows that, but SM 10 Figure 7's header says same MDE. So CDS_INF is ND, with the two variants recorded and a notCountedReason. Counted, as NF1's one-star records were, CDS_INF_PLP +3.0 (+2.0, +1.0) and CDS +9.0: total +10.0, Pathogenic. With the second Figure 5 row, +8.0 (LP); with the third, +6.0 (LP). The PVS tab lists the two variants but, unlike NF1's, does not say to count them. Which?
- Labcorp's own evidence.\*\* Labcorp's summaries cite other variants at Arg309 (NM_004992) and the region's importance, observation in affected people, and absence from gnomAD; one notes a de novo case. Neither cites the VBC, so circularity is checked. SM 19 warns against informative variants whose evidence is mostly predictive; these are partly regional. CDS_INF_PLP is a new page-made sub-code, like NUL_INF_PLP, SPL_INF_PLP and CDS_INF_BLB; it appears only in the alternative, not in the tree.
- The VBC's VCEP record.\*\* The VCEP classifies the VBC LP (SCV002769696.1: PM4_Strong for a deletion of more than 10%, PM1 for the TRD, PS4_Supporting for at least two people with Rett or atypical Rett, PMID 22277191 and Invitae data). It is the VBC's own classification, so it is not cited, as on HNF4A. Its two people may be the PVS tab's two probands; the PVS tab does not say.
- X-linked (affects F8).\*\* The PVS tab gives the MOI as X-linked, ClinGen's validity record as XL. The PVS tab's frequency table and its proband-counting note are both for X-linked dominant, so the MOI qualifier is X-linked dominant inheritance (HP:0001423), as the older fixture had. Under SM 4, affected XX and XY probands of an X-linked dominant MDE both go to Table 1; for X-linked recessive, XY go to Table 1 and XX to Table 2. F8 is the first X-linked recessive page; the two should use the same qualifier scheme.
- CLN_AFF row.\*\* The PVS tab puts both probands in Table 1's CONSISTENT row for all relevant genes tested and no other variant of interest, citing partial overlap for proband 1 and few details for proband 2. That row also asks that a non-genetic cause be unlikely, which the PVS tab does not state (as on ATXN7L3). The +0.25 row for both gives CLN_AFF +0.5 and a total of +6.5, still LP. Proband 2's atypical Rett diagnosis could be read as SPECIFIC (+1.0): total +7.5, still LP. Table 1 has no per-proband ceiling beyond its rows, and SM 4 caps CLN only in practice, at +10.0.
- CLN_DNV ND.\*\* The PVS tab does not say whether either variant arose de novo, so CLN_DNV is ND. Most MECP2 Rett variants are de novo; parental testing would add Table 3 points on top.
- POP_FRQ for a 174-base deletion.\*\* gnomAD v4.1 has no call, and coverage is good (exomes mean 48.6, all samples at 20x; genomes mean 24.1, 61% at 20x, as expected on chrX). SM 3 says indels over 50 bases may not be robustly identified, which would make POP_FRQ ND. gnomAD-SV v4 has no matching deletion. The page follows the PVS tab: absent, 0.0. If POP_FRQ were ND, SM 4 Table 1's gate (POP_FRQ 0.0 or −1.0) could be read as closed, leaving CLN_AFF unscored: total +6.0, LP on the line.
- DAFT.\*\* SM 3 Table 6 (X-linked dominant, combined male and female prevalence), 1 in 10,000 at 80%: 0.0000833, as the PVS tab instructs. locusCount on the gnomAD record is the joint allele number of the calls at the deletion's first base, since gnomAD gives none for a site it has no call at. Is that the right number, or should the item carry AC 0 alone?
- POP_HMZ NA.\*\* SM 3 Table 7's X-linked row counts hemizygotes or homozygotes only when age-matched penetrance is near 100%; the PVS tab gives 0.80, so the line is NA, as on FOXG1 and ADA. gnomAD has none anyway, so 0.0 would give the same total.
- Exon relevance.\*\* The VBC is in the last exon of both MANE Select (e1, exon 3/3) and MANE Plus Clinical (e2, exon 4/4), and in two other full-length Ensembl models. Of the other five protein-coding models, three have it in the 3' UTR (172–184 residues), one starts its last exon inside it, and one has only exons 1 and 2. The PVS tab says the region is in both MANE transcripts, so the tier is All, × 1.0 with LoF Established (ClinGen HI 3). As Most, × 0.5: CDS_PRD +3.0, total +4.0 (VUS-high).
- Suspected × Most (affects ACTC1, TRDN and any page using it).\*\* SM 10 Figure 5 carries its own copy of the SM 18 matrix, and that copy shows Suspected × Most as 0% (and Likely × Most as 25%), not the product 0.125 that primitives.py uses. This page uses Established × All, so nothing here changes; worth checking against SM 18 Figure 1.
- Splicing.\*\* SpliceAI's largest delta is 0.077. Pangolin scores a splice loss of −0.625, but at a site inside the deleted bases that only a minor model (ENST00000637917) uses as an acceptor; the deletion is at least 487 bases from the MANE acceptor. SM 10 sends an in-frame indel to SM 6's splice paths only when a splice effect is likely, so there is no SPL candidate; the two predictions sit on PFD beside variantConsequence, as on FOXG1.
- Protein name.\*\* The PVS tab writes p.Ser303_Glu360del. The deleted block can sit anywhere from residue 301 to 362 (the flanking residues repeat), and HGVS shifts it to the last place, so VEP and ClinVar give p.Ile305_Ser362del (p.Ile293_Ser350del on NM_004992). The records use p.Ile305_Ser362del. 58 of 498 residues is 11.6% (11.9% of e2).
- New fields.\*\* proteinConsequencePrediction gains deletedResidues, proteinLength and candidateRows (the Figure 5 rows considered, as RUNX1's candidatePaths); criticalDomainExtent is as on ADA. informativeVariant gains deletedResidues, withinVbc and lessDamagingThanVbc. The daft item's inheritance names the X-linked table used. proteinFeatureRecord gains enclosingDomain for the TRD as the PVS tab gives it. The gnomAD record gains hemizygotes.
- Penetrance qualifier.\*\* 0.80 is entered as Typified by high penetrance (HP:4000158), as for NF1.
- sumed, not stated in the sources: the X-linked dominant MOI qualifier; the HPO codes (left hemisphere atrophy as Cerebral cortical hemiatrophy, dysmorphic features as Abnormal facial shape); MONDO's atypical Rett syndrome for proband 2's diagnosis; that the PVS tab's TRD range is in NM_004992 numbering; that the five non-MANE models are not clinically relevant. Looked up: gnomAD v4.1 calls and coverage, gnomAD-SV v4 (gnomAD API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, transcripts and both MANE protein sequences (Ensembl 116); ClinGen dosage and gene-disease validity; the VCEP's MECP2 specification v6.0 (CSpec GN036); the VRS Alleles, the Labcorp SCVs and the VCEP's SCV for the VBC (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case reports, the gene-disease validity record, the specification document. Not in the sources, so left out: ages, de novo status, whether a non-genetic cause was excluded, relatives, proband 2's phenotype terms, a diagnostic yield.
