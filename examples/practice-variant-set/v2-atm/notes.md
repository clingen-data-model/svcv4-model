# V2 ATM c.5005+1G>A

Pathogenic at +12.0: HOD +7.0 (POP 0.0, CLN +3.0, LOC +4.0) and PFD +5.0 (SPL). There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and each one needs checking. This is the first canonical splice page (SM 11) and the second with a biallelic proband, after LDLR. The +1 change is predicted to skip exon 33, which keeps the frame, so it takes SM 11's lower orange path: +4.0 for removing part of a critical domain, with no NMD. The class rests on that critical-domain call; the open questions say how, and where ATM bears on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| ATM NM_000051.4:c.5005+1G\>A | ataxia telangiectasia (MONDO:0008840), AR | PVS v2 tab; scores worked from SM 3–5, 11, 18, 19 (November 2026 review version) | PVS-V2-ATM |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript, and the condition and mode of inheritance the VCEP classified the informative variant for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:795](#r-HGNC-795) or [\#/evidence/svcv4.record:ATM-ataxia-telangiectasia.epidemiology](#r-svcv4.record-ATM-ataxia-telangiectasia.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +12.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +7.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +3.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +3.0 points |  |
| [CLN_AFF_BIAL_RARE_CTP](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +3.0 points | affectedCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +4.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | +4.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +5.0 points | variantConsequence |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | +5.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | +4.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | +4.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | +4.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | +4.0 points | proteinConsequencePrediction, criticalRegion, splicePrediction ×2 |
| [SPL_PRD_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | no data |  |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | no data |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | +1.0 points |  |
| [SPL_INF_PLP](#l-SPL) | [SPL_INF](#l-SPL) | count_times_points | +1.0 points | informativeVariant |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +3.0 and LOC +4.0, for +7.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: gnomAD v4.1 has one allele, and SM 3 scores AC 1 as 0.0 because gnomAD gives no FAF. The biallelic DAFT is 0.000527.

### CLN: Clinical observations {#l-CLN}

Autosomal recessive, so the proband goes to SM 4 Table 2. Compound heterozygous with a LoF variant confirmed in trans, ATM the only A-T gene, and a genotype likelihood of 0.0000080 from gnomAD v2 co-occurrence: +3.0.

### LOC: Locus data {#l-LOC}

LOC_PHE +4.0: the PVS tab gives a yield above 90% for classic A-T, the \>82% band. No segregation data, so LOC_SEG is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the +1 donor change to SM 11, the canonical splice workflow. Its family is SPL, the only candidate: SM 11 codes every path as SPL, and the registry has no CSS code and no splice route to NUL. The SPL line is shown in its own section below.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI predicts the exon 33 donor lost (0.584). Skipping that 96-nt exon keeps the frame and removes 32 residues, p.(Asp1637_Leu1668del), so no NMD: the lower orange path. The PVS tab puts exon 33 in the HEAT repeat region the ATM VCEP calls critical, so SPL_PRD_INIT is +4.0 for removing part of a critical domain. LoF is established and exon 33 is in every full-length transcript: × 1.0. SPL_SPA and SPL_FXN are ND. SPL_INF +1.0 for c.5005+1G\>T, LP from the HBOP VCEP. +5.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA382538604, is not used as the Allele's id. The informative variant, c.5005+1G\>T, is a ClinVar CategoricalVariant, the subject of the VCEP's proposition, whose defining member is a VRS Allele, also here. The second allele in the proband is not named in the PVS tab, so it is not here.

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
<td><a href="#r-ga4gh-VA.Jas07E1vSF8AjDz4BeScevXNoFoGHKge"><span class="cut" title="ga4gh:VA.Jas07E1vSF8AjDz4BeScevXNoFoGHKge">ga4gh:VA.Jas07E1vSF…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V2-ATM.gnomad">svcv4.record:PVS-V2-ATM.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.gnomad">svcv4.record:PVS-V2-ATM.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.vep">svcv4.record:PVS-V2-ATM.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.spliceai">svcv4.record:PVS-V2-ATM.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.pangolin">svcv4.record:PVS-V2-ATM.pangolin/focus</a><br />
<a href="#r-svcv4.record-ATM.transcripts">svcv4.record:ATM.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-371636">clinvar:371636</a></td>
<td><a href="#r-clinvar.submission-SCV005627256.1">clinvar.submission:SCV005627256.1/proposition/subject</a><br />
<a href="#l-SPL">SPL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.6Hif-nfcWi5gnCtoOQB1jrnLzGTw_jC5"><span class="cut" title="ga4gh:VA.6Hif-nfcWi5gnCtoOQB1jrnLzGTw_jC5">ga4gh:VA.6Hif-nfcWi…</span></a></td>
<td><a href="#r-clinvar-371636">clinvar:371636/constraints/0/allele</a><br />
<a href="#r-clinvar-371636">clinvar:371636/members/0</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.spliceai-c5005p1GT">svcv4.record:PVS-V2-ATM.spliceai-c5005p1GT/focus</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus two concepts the VCEP Statement points to: ClinVar's ATM-related cancer predisposition (clinvar.trait:76330, MedGen CN377759), which ClinVar maps to MONDO:0700270 as a relatedMatch, and autosomal dominant inheritance (HP:0000006), the mode the VCEP submitted. For the gene, ClinVar-GKM codes ncbigene:472, an exactMatch of HGNC:795. ClinGen's dosage curation names the MDE itself.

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
<td><a href="#r-HGNC-795">HGNC:795</a></td>
<td><a href="#r-svcv4.record-ATM-ataxia-telangiectasia.epidemiology">svcv4.record:ATM-ataxia-telangiectasia.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-ATM.gnomad-cooccurrence">svcv4.record:ATM.gnomad-cooccurrence/value/gene</a><br />
<a href="#r-svcv4.record-ATM-ataxia-telangiectasia.diagnostic-yield">svcv4.record:ATM-ataxia-telangiectasia.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.vep">svcv4.record:PVS-V2-ATM.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-ATM.transcripts">svcv4.record:ATM.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-ATM.clingen-dosage">svcv4.record:ATM.clingen-dosage/value/gene</a><br />
<a href="#r-svcv4.record-ATM.critical-region">svcv4.record:ATM.critical-region/value/gene</a><br />
<a href="#r-clinvar.submission-SCV005627256.1">clinvar.submission:SCV005627256.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0008840">MONDO:0008840</a></td>
<td><a href="#r-svcv4.record-PVS-V2-ATM.proband-1">svcv4.record:PVS-V2-ATM.proband-1/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-ATM-ataxia-telangiectasia.epidemiology">svcv4.record:ATM-ataxia-telangiectasia.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-ATM-ataxia-telangiectasia.diagnostic-yield">svcv4.record:ATM-ataxia-telangiectasia.diagnostic-yield/value/condition</a><br />
<a href="#r-svcv4.record-ATM.clingen-dosage">svcv4.record:ATM.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-ATM-ataxia-telangiectasia.epidemiology">svcv4.record:ATM-ataxia-telangiectasia.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000051.4">NM_000051.4</a></td>
<td><a href="#r-svcv4.record-PVS-V2-ATM.vep">svcv4.record:PVS-V2-ATM.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.spliceai">svcv4.record:PVS-V2-ATM.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.pangolin">svcv4.record:PVS-V2-ATM.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-ATM.transcripts">svcv4.record:ATM.transcripts/value/transcripts/18/refseq</a><br />
<a href="#r-svcv4.record-ATM.critical-region">svcv4.record:ATM.critical-region/value/transcript</a><br />
<a href="#r-svcv4.record-PVS-V2-ATM.spliceai-c5005p1GT">svcv4.record:PVS-V2-ATM.spliceai-c5005p1GT/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-clinvar.submission-SCV005627256.1">clinvar.submission:SCV005627256.1/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-76330">clinvar.trait:76330</a></td>
<td><a href="#r-clinvar.submission-SCV005627256.1">clinvar.submission:SCV005627256.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: A-T noted on the request form, classic A-T criteria met, and serum AFP raised. A second ATM LoF variant was confirmed in trans; the PVS tab does not name it, so compoundHetVariant holds a placeholder. coversAllGenesRelevantToMde is judged from the PVS tab's locus heterogeneity of 1.00: ATM is the only A-T gene. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 result: one allele in 1,610,400, in a European (non-Finnish) exome (1 in 1,108,728). It is not in the genomes. gnomAD gives no FAF at AC 1. Counts from the gnomAD browser API, 2026-11-27.

The DAFT calculator inputs, a gene–disease record every ATM classification for A-T can cite. The DAFT, √0.000025 × 0.10 × √1.00 ÷ √0.90 = 0.000527 (biallelic), stays on POP_FRQ's daft data item.

The gnomAD co-occurrence counts behind the proband's genotype likelihood. It is a gene record, not a case one, so it is cited from the line's data item.

The diagnostic yield behind LOC_PHE, for classic A-T. The PVS tab gives the figure only, with no study behind it, so the record has no reportedIn.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The SpliceAI deltas behind SPL_PRD_INIT: donor loss 0.584, above SM 11's 0.2 threshold for a likely splice change. The 0.218 donor gain is the second product the open questions raise.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing on the donor loss and not on the intron 33 gain.

The transcript facts behind transcriptRelevance: ATM's 29 protein-coding transcripts in Ensembl 116. The 8 full-length ones all hold MANE exon 33 and its donor (numbered 31 to 34 by model); the other 21 are partial models that end before it.

ClinGen's dosage curation of ATM, the source for SPL_PRD_EXON_REL's Established LoF mechanism. ClinGen names the MDE, MONDO:0008840.

The critical region behind SPL_PRD_INIT's +4.0, as the PVS tab gives it. The VCEP document it comes from is a placeholder: the VCEP's ATM specification does not name the region.

The HBOP VCEP's classification of c.5005+1G\>T, Likely Pathogenic, three stars, as ClinVar-GKM 1.2 has it. ClinVar files it for ATM-related cancer predisposition; the summary calls it LP for A-T as well. It is the classification SPL_INF counts.

SpliceAI for c.5005+1G\>T: the same donor loss as the VBC, 0.584.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[ATM gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +5.0 | Pathogenic, +12.0 |
| [CLN_AFF](#l-CLN) | +2.0, one biallelic proband, CONSISTENT | +3.0: CLN_AFF_BIAL_RARE_CTP (confirmed in trans with a LoF variant, genotype likelihood 0.0000080) |
| LOC_PHE, LOC_SEG | Noted as applicable, not scored | +4.0 for classic A-T (yield above 90%, the \>82% band); LOC_SEG ND |
| [SPL](#l-SPL) | +3.0 as SPL_PRD, with the comparator inside it | +5.0: SPL_PRD +4.0 (lower orange path, part of a critical domain, × 1.0) and SPL_INF +1.0 (c.5005+1G\>T, LP from the HBOP VCEP) |
| [POP_FRQ](#l-POP) | 0, biallelic threshold, no DAFT value | 0.0: one allele in gnomAD v4.1, so no FAF (SM 3); DAFT 0.000527 |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: SPL_PRD_INIT +4.0 (SM 11 Figure 10, second row), SPL_INF +1.0 (SM 11, SM 19), CLN_AFF_BIAL_RARE_CTP +3.0 (SM 4 Table 2), LOC_PHE +4.0 for the \>82% band (SM 5), and POP_FRQ 0.0 for a singleton (SM 3).
- The class rests on the critical domain.\*\* SM 11's lower orange table is read top down. Exon 33 is 32 residues, 1.05% of the protein, so only the domain wording can give +4.0. The tab says the ATM VCEP treats the HEAT repeat region (exons 2 to 38) as critical. The VCEP's ATM specification v1.3.0 does not name it and sets PM1 not applicable; it may be in the VCEP's PVS1 decision tree, which was not read. If the region qualifies only for the next row down (a region with some mechanistic evidence), the row is +2.0 (total +10.0, just Pathogenic). If neither holds, a 1% deletion with no in-frame indel predictor run is 0.0 (total +8.0, Likely pathogenic). Which row applies?
- Which splice product.\*\* SpliceAI predicts the exon 33 skip (donor loss 0.584, acceptor loss 0.409 at the exon's own acceptor). It also gives 0.218 to a donor 82 nt into intron 33, just over SM 11's 0.2 bar; that product shifts the frame and adds a stop, which would be the yellow path (+6.0, total +14.0). Pangolin gives that donor 0.043. The page follows the tab and Pangolin: in frame. SM 11 has no rule for two predicted products.
- No CSS code, and no NUL candidate.\*\* The registry has no CSS family: it routes a splice consequence to SPL only. SM 11 codes all five paths as SPL; its yellow path gives the same +6.0 a null variant gets, but still as SPL_PRD. So SPL is the only candidate under PFD. The leaf-code question from LDLR (SPL_PRD_INIT against the registry's SPL_PRD_INIT_SPLICE and SPL_PRD_INIT_MECH_IMP) applies here too.
- SPL caps by path (affects NF1, LDLR, FBN1).\*\* SM 11's lower orange path caps SPL_PRD at −1.0 to +6.0 and SPL_PRD plus SPL_SPA at −1.0 to +6.0 (Figure 1). The repository's reference scorer sets the SPL_PRD range for that path but leaves the PRD plus SPA cap at −8.0 to +10.0. No score here reaches either bound.
- SPL_INF and the MDE.\*\* c.5005+1G\>T is three stars, but the HBOP VCEP's ClinVar record is for ATM-related cancer predisposition (autosomal dominant), not A-T. SM 19 lets an allelic MDE count when both have a LoF mechanism (its BRCA2 example), and the VCEP's summary calls it LP for A-T as well. So it counts under SM 19 as written; no tab override was needed. Its LP rests on PVS1_Strong, PM3 and PM2_Supporting, so it is not LP on predictive data alone. informativeVariant still has no field for the MDE it was classified for (affects HNF4A).
- SPL_INF circularity.\*\* The VCEP's PM3 counts one A-T patient (PMID 26896183) whose other allele its summary and Evidence Repository entry do not name; it could be the VBC. So circularityChecked is false, as on NF1. Does an item that could not be checked still count?
- One-star variants not counted (affects NF1).\*\* Other P/LP variants predicted to skip exon 33: c.5005+2T\>C (Labcorp LP for A-T; Ambry VUS) and the acceptor changes c.4910-1G\>T, c.4910-1G\>C, c.4910-2A\>G, c.4910-2A\>T and c.4910-2A\>C, each LP from single submitters. SM 19's three-star bar leaves them out, and the PVS tab does not ask to count them. NF1 counted its one-star variants because its tab said to. Counted here, they would add up to +6.0 and SPL would reach its +10.0 cap (still Pathogenic); their SpliceAI strength was not checked.
- Second allele not named.\*\* The PVS tab says only "another LoF variant confirmed in trans". It cannot be looked up in ClinVar-GKM, so its classification and SM 4's circularity check (its classification must not use the VBC) are open; secondAllele.variant and classification are placeholders. +3.0 assumes P or LP. As a VUS confirmed in trans it would be +1.5 (total +10.5, still Pathogenic).
- Genotype likelihood.\*\* gnomAD v2 co-occurrence for ATM, pLoF + pLoF: 0 in trans, 1 unphased (4 in cis), so 1 / 125,748 = 0.0000080, at or below 0.0001. These are real counts from the gnomAD API; every frequency cutoff gives the same row. Is pLoF the right class for a canonical splice VBC that is predicted to skip an exon in frame?
- Testing extent.\*\* The PVS tab names no test. THOROUGH rests on A-T being an ATM-only disorder (the PVS tab's locus heterogeneity 1.00), so testing ATM covers every relevant gene. Table 2's top row also asks that a non-genetic cause be unlikely and no other variant of interest be found; the PVS tab says neither, so the case and item leave both out. Is the top row still right?
- Phenotype record.\*\* The PVS tab gives an A-T diagnosis (on the request form), classic A-T criteria and AFP "\>10 ng/mL, range: 200-1,000 ng/mL", read here as the cutoff and the proband's range. The case carries clinicalDiagnosis (as NF1's does), HP:0006254 and the AFP as free text (as LDLR's LDLc). phenotypeSpecificity is CONSISTENT, the only category Table 2 has; LDLR's biallelic proband 3 carries SPECIFIC, which Table 2 does not use (affects LDLR).
- DAFT, biallelic.\*\* The calculator's biallelic setting: √(1/40,000) × 0.10 × √1.00 ÷ √0.90 = 0.000527. The PVS tab gives the inputs but no DAFT. POP_FRQ is 0.0 by SM 3's rule for AC 1; the European (non-Finnish) frequency, 9.0e−7, is far below the DAFT anyway. The daft item gains inheritance "biallelic", which the AD pages did not need. Keep it?
- LOC_PHE band (affects NF1).\*\* The PVS tab gives "above 90%" with no study, so the item carries diagnosticYieldBand "\>82%" as on NF1. SM 5 applies LOC_PHE to each variant of a compound heterozygote, so the VBC gets the full +4.0.
- New fields.\*\* variantConsequence gains canonicalDinucleotide "GT", the fact SM 11 routes on (a non-GT donor goes to SM 12). informativeVariant uses the Evidence Data Items tab's SPL fields (sameSpliceEvent, spliceScore, exonAndMotif), where NF1 used position and predictedSpliceImpact (affects NF1). proteinConsequencePrediction carries predictedSpliceProduct, as NF1's does. The VCEP Statement points to its own mode of inheritance (autosomal dominant), a second HPO concept.
- Penetrance qualifier.\*\* 0.90 is entered as Typified by high penetrance (HP:4000158), as for LDLR and NF1.
- sumed, not stated in the sources: that the AFP range is the proband's; that ATM testing covers all relevant genes; that the second allele is P or LP. Looked up: gnomAD v4.1 counts and gnomAD v2 co-occurrence (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, transcripts and the CDS used to work out p.(Asp1637_Leu1668del) (Ensembl 116); ClinGen dosage; the VRS Alleles and the VCEP SCV (ClinVar-GKM 1.2, release 2026-11-22); the VCEP's evidence (Evidence Repository) and specification v1.3.0. Left as placeholders: the second allele and its classification, the case report, the source of the critical region. Not in the sources, so left out: sex, age, testing method, relatives, whether a non-genetic cause was excluded.
