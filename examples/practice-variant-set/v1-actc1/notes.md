# V1 ACTC1 c.488dup

VUS-Low at +0.5: HOD +0.5 (POP 0.0, CLN +0.5, LOC 0.0) and PFD 0.0 (NUL). Like NF1, this page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. It is the first page where loss of function is not the established mechanism: the frameshift is predicted to cause NMD, which earns +6.0, but SM 18's mechanism matrix zeroes it. It is also the first page with an unaffected carrier, the first with a proband who has another cause, the first with a VUS result, and the first whose VBC is not in ClinVar. The open questions say where ACTC1 bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| ACTC1 NM_005159.5:c.488dup (p.His163GlnfsTer7) | hypertrophic cardiomyopathy (MONDO:0005045), AD | PVS v1 tab; scores worked from SM 3–5, 9, 18, 19 (November 2026 review version) | PVS-V1-ACTC1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:143](#r-HGNC-143) or [\#/evidence/svcv4.record:ACTC1-hypertrophic-cardiomyopathy.epidemiology](#r-svcv4.record-ACTC1-hypertrophic-cardiomyopathy.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +0.5 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +0.5 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +0.5 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +0.5 points |  |
| [CLN_AFF_MONO_CONS_THOR](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.5 points | affectedCaseObservation |
| [CLN_AFF_MONO_ALT](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | 0.0 points | affectedCaseObservation |
| [CLN_UAF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_UAF_LOW](#l-CLN) | [CLN_UAF](#l-CLN) | count_times_points | 0.0 points | unaffectedIndividualObservation |
| [CLN_ALT](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | not applicable | alternativeCauseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | 0.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | 0.0 points | variantConsequence |
| [NUL](#l-NUL) | [PFD](#l-PFD) | sum_with_cap | 0.0 points |  |
| [NUL_PRD_FXN](#l-NUL) | [NUL](#l-NUL) | sum_with_cap | 0.0 points |  |
| [NUL_PRD](#l-NUL) | [NUL_PRD_FXN](#l-NUL) | product | 0.0 points |  |
| [NUL_PRD_INIT](#l-NUL) | [NUL_PRD](#l-NUL) | value_by_path | +6.0 points | proteinConsequencePrediction |
| [NUL_PRD_EXON_REL](#l-NUL) | [NUL_PRD](#l-NUL) | category_multiplier | multiplier 0.0 | transcriptRelevance |
| [NUL_FXN](#l-NUL) | [NUL_PRD_FXN](#l-NUL) | classify_and_combine | no data |  |
| [NUL_INF](#l-NUL) | [NUL](#l-NUL) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +0.5 and LOC 0.0, for +0.5. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: two alleles in gnomAD v4.1, a group maximum FAF of 2.8e−7, far below the DAFT of 3.1e−5. That keeps the CLN_AFF tables open.

### CLN: Clinical observations {#l-CLN}

Proband 1 (HCM, every HCM gene tested) is CONSISTENT with thorough testing: +0.5. Proband 3 has a MYBPC3 LoF variant that explains the HCM, so Table 1 gives 0.0, and CLN_ALT is NA because more than one genetic cause is common in HCM. Proband 2 is unaffected; with penetrance under 80%, CLN_UAF gives 0.0. CLN +0.5.

### LOC: Locus data {#l-LOC}

LOC_PHE 0.0: ACTC1 explains under 3% of HCM, in SM 5's \<33% band. No segregation data, so LOC_SEG is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the frameshift to NUL rather than CDS: NMD is predicted and no alternative start rescues it; no splicing change is predicted. The NUL line is shown in its own section below.

### NUL: A null VBC: the protein is lost {#l-NUL}

The new frame stops at codon 169, in exon 4 of 7, well before the last exon junction, so NMD is predicted: SM 9's yellow path, NUL_PRD_INIT +6.0. Exon 4 is in every disease-relevant transcript, but LoF is not the mechanism of ACTC1-related HCM, so SM 18's matrix gives × 0.0 and NUL_PRD is 0.0. NUL_FXN and NUL_INF are ND. NUL 0.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC as a VRS Allele. ClinVar has no record of it, so it is computed here rather than taken from ClinVar-GKM: the single T at g.34792536 becomes TT, written as a ReferenceLengthExpression. Its ClinGen Allele Registry id, CA2627662931, is not used as the Allele's id. There are no other variants.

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
<td><a href="#r-ga4gh-VA.KiIggkcIW2JGziPlBexLh8tdXm9_whdt"><span class="cut" title="ga4gh:VA.KiIggkcIW2JGziPlBexLh8tdXm9_whdt">ga4gh:VA.KiIggkcIW2…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V1-ACTC1.gnomad">svcv4.record:PVS-V1-ACTC1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V1-ACTC1.gnomad">svcv4.record:PVS-V1-ACTC1.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V1-ACTC1.vep">svcv4.record:PVS-V1-ACTC1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V1-ACTC1.spliceai">svcv4.record:PVS-V1-ACTC1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V1-ACTC1.pangolin">svcv4.record:PVS-V1-ACTC1.pangolin/focus</a><br />
<a href="#r-svcv4.record-ACTC1.transcripts">svcv4.record:ACTC1.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript. Proband 3's MYBPC3 gene is written inline on the records that name it.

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
<td><a href="#r-HGNC-143">HGNC:143</a></td>
<td><a href="#r-svcv4.record-ACTC1-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:ACTC1-hypertrophic-cardiomyopathy.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-ACTC1-hypertrophic-cardiomyopathy.diagnostic-yield">svcv4.record:ACTC1-hypertrophic-cardiomyopathy.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V1-ACTC1.vep">svcv4.record:PVS-V1-ACTC1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-ACTC1.transcripts">svcv4.record:ACTC1.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-ACTC1.exon-expression">svcv4.record:ACTC1.exon-expression/value/gene</a><br />
<a href="#r-svcv4.record-ACTC1.clingen-dosage">svcv4.record:ACTC1.clingen-dosage/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0005045">MONDO:0005045</a></td>
<td><a href="#r-svcv4.record-PVS-V1-ACTC1.proband-1">svcv4.record:PVS-V1-ACTC1.proband-1/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V1-ACTC1.proband-3">svcv4.record:PVS-V1-ACTC1.proband-3/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-ACTC1-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:ACTC1-hypertrophic-cardiomyopathy.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-ACTC1-hypertrophic-cardiomyopathy.diagnostic-yield">svcv4.record:ACTC1-hypertrophic-cardiomyopathy.diagnostic-yield/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-ACTC1-hypertrophic-cardiomyopathy.epidemiology">svcv4.record:ACTC1-hypertrophic-cardiomyopathy.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_005159.5">NM_005159.5</a></td>
<td><a href="#r-svcv4.record-PVS-V1-ACTC1.vep">svcv4.record:PVS-V1-ACTC1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V1-ACTC1.spliceai">svcv4.record:PVS-V1-ACTC1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V1-ACTC1.pangolin">svcv4.record:PVS-V1-ACTC1.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-ACTC1.transcripts">svcv4.record:ACTC1.transcripts/value/transcripts/8/refseq</a><br />
<a href="#r-svcv4.record-ACTC1.exon-expression">svcv4.record:ACTC1.exon-expression/value/exon/transcript</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: a clinical diagnosis of HCM, every HCM gene tested, a non-genetic cause unlikely and no other variant of interest, as the PVS tab places it. The record holds facts only; phenotype specificity, testing extent and penetrance are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age or testing method.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: currently unaffected, with a family history of DCM. The record carries the unaffected status as excludedPhenotypes and the history as familyHistory; the PVS tab gives no relatives, so there are no members. The record holds facts only; phenotype specificity, testing extent and penetrance are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age or testing method.

Proband 3: a clinical diagnosis of HCM and a MYBPC3 LoF variant, which the PVS tab does not name. The record holds facts only; phenotype specificity, testing extent and penetrance are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age or testing method.

The gnomAD v4.1 query from the PVS v1 tab: two alleles, both in exomes, both European (non-Finnish). The group maximum FAF is under ancillaryResults; POP_FRQ compares it with the DAFT.

The DAFT calculator inputs, a gene–disease record every ACTC1 HCM classification can cite. The DAFT, 0.005 × 0.1 × 0.05 ÷ 0.4 × ½ = 3.1e−5, stays on POP_FRQ's daft data item.

The diagnostic yield behind LOC_PHE: the share of HCM that ACTC1 explains. The tab gives only "\<3%", with no study, so the record has no reportedIn.

The annotation behind variantConsequence and proteinConsequencePrediction. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown. VEP gives no NMD call here; the stop codon was placed from the Ensembl CDS.

The SpliceAI deltas behind spliceImpactPredicted false: every delta is 0.002 or less, far under SM 6's 0.2 threshold.

The Pangolin scores, a second predictor agreeing with SpliceAI.

The transcript facts behind transcriptRelevance: ACTC1's 17 protein-coding transcripts in Ensembl 116. 16 hold the VBC, in the exon matching MANE exon 4 (numbered 3 to 5 by model). The other, ENST00000868407.2, skips that exon.

Exon-level expression behind exonRelevanceTier All: gnomAD's pext for exon 4 is 0.99 in heart, so transcripts that skip it carry almost none of the gene's expression there.

ClinGen's dosage curation of ACTC1: haploinsufficiency score 1, little evidence. With the PVS tab's statement, it is behind mechanismClass "Uncertain or Not LOF" and NUL_PRD_EXON_REL's × 0.0. Triplosensitivity (score 0) is not used here and is left out.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[ACTC1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Hypertrophic Cardiomyopathy GCEP, 2021-06-23) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), +1.0 | VUS-Low, +0.5 |
| [CLN_AFF](#l-CLN) | +1.0 for proband 1 | +0.5: proband 1 is CONSISTENT with thorough testing (SM 4 Table 1); proband 3 is entered at 0.0, as the PVS tab instructs |
| [CLN_UAF](#l-CLN) | 0.0, proband 2 | 0.0: CLN_UAF_LOW, penetrance under 80% (SM 4 Table 5) |
| [CLN_ALT](#l-CLN) | Proband 3 noted as an alternate cause, not encoded | NA: SM 4 rules it out where more than one genetic contribution is common |
| [LOC_PHE](#l-LOC) | 0.0 ("~3%") | 0.0 for the \<33% band; LOC_SEG ND |
| [NUL](#l-NUL) | Not scored ("the frameshift does not count") | 0.0: NUL_PRD_INIT +6.0 (SM 9 yellow path) × 0.0 (SM 18: LoF not established); NUL_FXN and NUL_INF ND |
| VBC | Placeholder CAID | A VRS Allele computed here; ClinVar has no record of it |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: NUL_PRD_EXON_REL × 0.0 (SM 18), CLN_AFF_MONO_CONS_THOR +0.5 (SM 4 Table 1), CLN_UAF_LOW 0.0 (SM 4 Table 5), CLN_ALT NA (SM 4) and LOC_PHE 0.0 (SM 5).
- VUS bands in build.py (affects every later VUS page).\*\* build.py's classify() calls 0.0 to +2.0 VUS-Mid. The manuscript (November 2026 review version, Table 1) puts VUS-Low at above −1.0 to below +2.0 and VUS-Mid at +2.0 to below +4.0, as the repo's scoring/classification.py does. This page states VUS-Low, so build.py reports a class mismatch until classify() is fixed (diff in the report). No earlier page is affected: all are Pathogenic.
- Mechanism class name.\*\* The PVS tab says LoF is not a mechanism of ACTC1-related HCM. SM 18 names four levels (Established, Likely, Suspected, Uncertain) and zeroes the initial points for Uncertain, Inconsistent or not assessed; it has no level for a refuted mechanism. This page uses the repo config's label, "Uncertain or Not LOF" (×0.0). The case model's enum has only UNCERTAIN. Which value should transcriptRelevance carry? The evidence behind it: ClinGen haploinsufficiency score 1 (curated for cardiogenetic disease, not the MDE), the PVS tab, and a Definitive gene-disease validity, which is what lets SM 18's framework apply at all. Other readings: Suspected (×0.25) gives NUL +1.5 and a total of +2.0 (VUS-Mid); Likely (×0.5) gives +3.0 and +3.5 (VUS-Mid); Established gives +6.0 and +6.5 (Likely pathogenic).
- Does a non-LoF mechanism leave the PFD at 0.0?\*\* SM 9 has one path for a frameshift predicted to cause NMD, the yellow path, and SM 18 zeroes its initial points. Neither SM 9 nor SM 18 routes the variant elsewhere, and SM 9 notes it has no flow for gain of function. So NUL is 0.0, not NA, and the PFD is 0.0. Should the line carry 0.0 (as here) or NA?
- Mechanism and the CLN codes.\*\* SM 4 Table 1 gates points on POP_FRQ and on exon relevance, not on mechanism, so proband 1 gets +0.5. SM 4 says de novo points apply to variants that are plausible causes of the MDE; Table 1 has no such caveat. Should a frameshift in a gene where LoF is not the mechanism still earn CLN_AFF points? Without them the total is 0.0 (VUS-Low).
- Proband 1's Table 1 row.\*\* The PVS tab places proband 1 as CONSISTENT, all genes tested, non-genetic cause unlikely, no other variant: +0.5. HCM is not specific to ACTC1, so SPECIFIC does not fit. The case record carries nonGeneticEtiologyExcluded TRUE for the tab's "unlikely". If SPECIFIC were used, +1.0 and a total of +1.0.
- Proband 2 and CLN_UAF (new).\*\* SM 4 counts an unaffected person only within the age range of an age-matched penetrance estimate, and gives 0.0 below 80% for a dominant MDE. The PVS tab gives no age, and its only penetrance is the DAFT's 0.4. This page scores CLN_UAF_LOW 0.0 with ageMatchedPenetrance "under 80%" from the epidemiology record. Coding it NA, for the missing age, gives the same total. Proband 2 is not entered under CLN_AFF: SM 4 scores an unaffected person there as 0.0 and moves them to CLN_UAF. The shared mapping names this code CLN_UAF_DOM_LOW; the registry has CLN_UAF_LOW.
- Proband 2's family history.\*\* The family history is of DCM, not HCM, and ACTC1 is also a DCM gene (ClinGen: dilated cardiomyopathy 1R, Moderate, 2026-03-04). For this MDE it says nothing about proband 2's own status, so nothing is scored from it. The case record carries it as familyHistory and the unaffected status as excludedPhenotypes (HCM). Neither is in the case model; Phenopackets models both. Keep them?
- Proband 3 and CLN_ALT (new).\*\* The PVS tab says to give no points for proband 3, either as an affected proband or as an alternative cause, because two disease-causing variants are not uncommon in cardiomyopathy. SM 4 Table 1 gives 0.0 for an affected proband with a P/LP variant in another gene that explains the phenotype, so CLN_AFF_MONO_ALT is 0.0. SM 4 says CLN_ALT is not for an MDE in which affected people can carry more than one genetic contribution, so CLN_ALT is NA, with the case on an alternativeCauseObservation that has a notCountedReason (the pattern proposed for uncounted relatives). Under Table 4 instead, "not more severe than expected" gives −0.5 (CLN_ALTG_ONE, total 0.0); "same severity as expected for two alleles" gives 0.0 (CLN_ALTG_BOTH). The class stays VUS-Low either way. Should an NA line carry the data item that shows why?
- The MYBPC3 variant.\*\* The PVS tab does not name it or give its classification. The case record and the data item hold placeholders; the data item's classification is "\[P or LP\]", since SM 4 needs a P/LP variant for either code. The gene is written inline as a MappableConcept, not in concepts.
- Exon relevance with a skipping model.\*\* One Ensembl 116 protein-coding model, ENST00000868407.2 (a TAGENE long-read model), skips exon 4 in frame. gnomAD pext gives the exon 0.99 in heart, so this page keeps All, with that model in notRelevant. Most would not change NUL (0.0 either way) but would halve proband 1's CLN_AFF points (+0.25, total +0.25). The pext values are a new exonExpressionRecord; should they sit in the transcriptSetRecord instead?
- Locus heterogeneity and LOC_PHE.\*\* The PVS tab enters 0.05 for locus heterogeneity and says ACTC1 accounts for under 3% of HCM. SM 3 asks for the highest reasonable value, so 0.05 is the permissive choice. With 0.03 the DAFT is 1.9e−5, against a group maximum FAF of 2.8e−7: POP_FRQ is 0.0 either way. The same under-3% figure is the diagnostic yield behind LOC_PHE, which puts it in SM 5's \<33% band, 0.0.
- LOC_PHE band, no number (affects NF1).\*\* As on NF1, the LOC_PHE data item carries a band, here "\<33%", while the locus record carries the PVS tab's "\<3%". The data item has no nonSegregationObserved, since SM 5 checks non-segregation only after points are awarded.
- NUL_INF ND.\*\* The Cardiomyopathy VCEP has five ACTC1 classifications in ClinVar, all missense. ClinVar has 30 or so ACTC1 frameshift and nonsense variants; none is P or LP at three stars, so none meets SM 19's bar. In exon 4, where SM 9's yellow path looks, they are VUS (c.493del, c.504T\>A, c.505del, c.523dup, c.556del, c.599_602dup) or a flagged LP (c.524_525insC). SM 19 adds informative points after the matrix, so an eligible P variant would have counted even here; and SM 18 says that, if one existed, the mechanism call should be revisited.
- VBC not in ClinVar (new).\*\* ClinVar-GKM has no record of c.488dup, so the VRS Allele is computed on this page (VRS 2.0 digest, fully justified: a ReferenceLengthExpression of length 2 over the single T at g.34792536). The method reproduces ClinVar-GKM's ids for two other ACTC1 alleles, c.523dup and c.493del. The ClinGen Allele Registry id, CA2627662931, is not used as the Allele's id, and the Registry declines to give a VRS form for shiftable indels. Is a locally computed Allele acceptable, or should it come from a VRS service?
- Statement direction for a VUS.\*\* The Statement has direction neutral, as ClinVar-GKM gives its VUS Statements, though the score is +0.5. The classification carries vus_low with a broadMatch to variant_of_uncertain_significance, as the code decision says. Is "VUS-Low", the manuscript's wording, the right name?
- Penetrance qualifier.\*\* 0.4 is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%.
- sumed, not stated in the sources: the HPO codes; that every proband is heterozygous; that proband 3's MYBPC3 variant is P or LP. Looked up: gnomAD v4.1 frequency and pext (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, transcripts and the CDS that places the stop codon (Ensembl 116); ClinGen dosage and gene-disease validity; the ClinVar ACTC1 submissions (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case reports, the MYBPC3 variant and its classification, the gene-disease validity record. Not in the sources, so left out: sex, ages, testing methods, proband 3's testing extent, the DCM relatives' number and genotypes, and any alternative start codon.
