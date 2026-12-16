# V21 ANO5 c.139-1del

VUS-Mid at +2.0: HOD 0.0 (POP 0.0, CLN 0.0, LOC ND) and PFD +2.0 (SPL). There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. This is the third canonical splice page to take SM 11's lower orange path, after ATM and ADA. The −1 deletion is predicted to skip exon 4, which keeps the frame and removes 14 residues (1.5%). Only the row for a region with some mechanistic evidence gives points (+2.0); the PVS tab picks it, on one Pathogenic missense in the exon. Both probands are heterozygous with no second variant, which SM 4 scores 0.0. The class turns on two calls, the Figure 10 row and the exon relevance tier; either one the other way gives VUS-Low. The open questions give the totals.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| ANO5 NM_213599.3:c.139-1del | autosomal recessive limb-girdle muscular dystrophy (MONDO:0015152), AR | PVS v21 tab; scores worked from SM 3–5, 11, 18, 19 (November 2026 review version) | PVS-V21-ANO5 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript, and the condition the VCEP classified the exon 4 variants for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:27337](#r-HGNC-27337) or [\#/evidence/svcv4.record:ANO5-ar-lgmd.epidemiology](#r-svcv4.record-ANO5-ar-lgmd.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +2.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_AFF_BIAL_OPEN_NON](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | 0.0 points | affectedCaseObservation ×2 |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +2.0 points | variantConsequence |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | +2.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | +2.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | +2.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | +2.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | +2.0 points | proteinConsequencePrediction, criticalRegion, splicePrediction ×2 |
| [PRD_MECH_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | multiplier 1.0 | transcriptRelevance |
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

POP_FRQ scores 0.0: the grpmax FAF, 1.53e−5, is far below 1.5 × the biallelic DAFT of 0.000485. POP_HMZ is not applicable: the PVS tab's penetrance is 0.85, not near 100%, and gnomAD has no homozygotes.

### CLN: Clinical observations {#l-CLN}

Autosomal recessive, so the probands go to SM 4 Table 2. Each is heterozygous with no second ANO5 variant: the last column, +0.0 in every row. CLN_AFF_BIAL_OPEN_NON 0.0.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives. LOC_PHE and LOC_SEG are ND, so LOC is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the −1 acceptor deletion to SM 11, the canonical splice workflow. Its family is SPL, the only candidate, as on ATM and ADA. The SPL line is shown in its own section below.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI predicts the exon 4 acceptor lost (0.211, just over SM 11's 0.2), with no cryptic site. Skipping that 42-nt exon keeps the frame and removes 14 residues, p.(Pro47_Met60del), 1.5% of the protein: the lower orange path. The PVS tab counts exon 4 as a region with some mechanistic evidence, on the Pathogenic missense p.Arg58Trp: SPL_PRD_INIT +2.0. LoF is established and the PVS tab counts exon 4 as in all relevant transcripts: × 1.0. SPL_SPA, SPL_FXN and SPL_INF are ND. +2.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA10605474, is not used as the Allele's id. The two exon 4 variants the LGMD VCEP classifies Pathogenic, c.172C\>T p.Arg58Trp and c.148C\>T p.Arg50Ter, are ClinVar CategoricalVariants, the subjects of the VCEP propositions, each with its member VRS Allele.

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
<td><a href="#r-ga4gh-VA.sRWUOVjgcUMwYBf8C-gVHUyoUii1M8Fu"><span class="cut" title="ga4gh:VA.sRWUOVjgcUMwYBf8C-gVHUyoUii1M8Fu">ga4gh:VA.sRWUOVjgcU…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V21-ANO5.gnomad">svcv4.record:PVS-V21-ANO5.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.gnomad">svcv4.record:PVS-V21-ANO5.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.gnomad">svcv4.record:PVS-V21-ANO5.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.gnomad">svcv4.record:PVS-V21-ANO5.gnomad/subCohortFrequency/2/focus</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.vep">svcv4.record:PVS-V21-ANO5.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.spliceai">svcv4.record:PVS-V21-ANO5.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.pangolin">svcv4.record:PVS-V21-ANO5.pangolin/focus</a><br />
<a href="#r-svcv4.record-ANO5.transcripts">svcv4.record:ANO5.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-197402">clinvar:197402</a></td>
<td><a href="#r-svcv4.record-ANO5.exon4-region">svcv4.record:ANO5.exon4-region/value/pathogenicVariantsInRegion/0</a><br />
<a href="#r-clinvar.submission-SCV005620286.2">clinvar.submission:SCV005620286.2/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.RWYKOYgzgI3QQFM1tQEsUnfH9NW4hrVc"><span class="cut" title="ga4gh:VA.RWYKOYgzgI3QQFM1tQEsUnfH9NW4hrVc">ga4gh:VA.RWYKOYgzgI…</span></a></td>
<td><a href="#r-clinvar-197402">clinvar:197402/constraints/0/allele</a><br />
<a href="#r-clinvar-197402">clinvar:197402/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-468825">clinvar:468825</a></td>
<td><a href="#r-clinvar.submission-SCV005620284.1">clinvar.submission:SCV005620284.1/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.5GCxpFilTnX15Hn2g3kwFQnaj0fRHU1r"><span class="cut" title="ga4gh:VA.5GCxpFilTnX15Hn2g3kwFQnaj0fRHU1r">ga4gh:VA.5GCxpFilTn…</span></a></td>
<td><a href="#r-clinvar-468825">clinvar:468825/constraints/0/allele</a><br />
<a href="#r-clinvar-468825">clinvar:468825/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus the condition the VCEP Statements point to: ClinVar's autosomal recessive limb-girdle muscular dystrophy (clinvar.trait:9521, MedGen C2931907), which ClinVar maps to MONDO:0015152 as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:203859, an exactMatch of HGNC:27337.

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
<td><a href="#r-HGNC-27337">HGNC:27337</a></td>
<td><a href="#r-svcv4.record-ANO5-ar-lgmd.epidemiology">svcv4.record:ANO5-ar-lgmd.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.vep">svcv4.record:PVS-V21-ANO5.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-ANO5.transcripts">svcv4.record:ANO5.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-ANO5.exon-expression">svcv4.record:ANO5.exon-expression/value/gene</a><br />
<a href="#r-svcv4.record-ANO5.exon4-region">svcv4.record:ANO5.exon4-region/value/gene</a><br />
<a href="#r-clinvar.submission-SCV005620286.2">clinvar.submission:SCV005620286.2/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV005620284.1">clinvar.submission:SCV005620284.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0015152">MONDO:0015152</a></td>
<td><a href="#r-svcv4.record-ANO5-ar-lgmd.epidemiology">svcv4.record:ANO5-ar-lgmd.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-ANO5-ar-lgmd.epidemiology">svcv4.record:ANO5-ar-lgmd.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV005620286.2">clinvar.submission:SCV005620286.2/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV005620284.1">clinvar.submission:SCV005620284.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_213599.3">NM_213599.3</a></td>
<td><a href="#r-svcv4.record-PVS-V21-ANO5.vep">svcv4.record:PVS-V21-ANO5.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.spliceai">svcv4.record:PVS-V21-ANO5.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V21-ANO5.pangolin">svcv4.record:PVS-V21-ANO5.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-ANO5.transcripts">svcv4.record:ANO5.transcripts/value/transcripts/16/refseq</a><br />
<a href="#r-svcv4.record-ANO5.exon-expression">svcv4.record:ANO5.exon-expression/value/exon/transcript</a><br />
<a href="#r-svcv4.record-ANO5.exon4-region">svcv4.record:ANO5.exon4-region/value/transcript</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-9521">clinvar.trait:9521</a></td>
<td><a href="#r-clinvar.submission-SCV005620286.2">clinvar.submission:SCV005620286.2/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV005620284.1">clinvar.submission:SCV005620284.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: heterozygous for the VBC, with a clinical suspicion of LGMD and no other ANO5 variant found. The suspicion is entered as suspectedDiagnosis, with the general LGMD term. The record holds facts only; phenotype specificity is judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, phenotype detail, testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: heterozygous for the VBC, with a clinical suspicion of LGMD and no other ANO5 variant found. The suspicion is entered as suspectedDiagnosis, with the general LGMD term. Same shape as proband 1.

The gnomAD v4.1 result: 28 alleles in 1,613,196, 26 of them European (non-Finnish), one African/African American and one in the remaining group. The grpmax FAF is 1.53e−5; no homozygotes. Counts from the gnomAD browser API, 2026-11-27.

The DAFT calculator inputs, a gene–disease record every ANO5 classification for AR LGMD can cite. The biallelic DAFT, √(0.00002 × 0.25 ÷ 0.85) × 0.20 = 0.000485, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The SpliceAI deltas behind SPL_PRD_INIT: acceptor loss 0.211, just over SM 11's 0.2 threshold for a likely splice change. It is the whole reference score of the exon 4 acceptor.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing on the acceptor loss, also just over 0.2, and on the lack of a cryptic site.

The transcript facts behind transcriptRelevance: ANO5's 19 protein-coding transcripts in Ensembl 116. 8 hold the MANE exon 4 acceptor; 8 skip exon 4 (7 of them full-length), and 3 start coding in MANE exon 7.

The expression facts behind transcriptRelevance: exon 4's pext is 0.59 in skeletal muscle, and a transcript without exon 4 is expressed there at about three-fifths of MANE's level. The open questions weigh this against the PVS tab's All.

The region behind SPL_PRD_INIT's +2.0, as the PVS tab reads it: residues 47 to 60, which exon 4 encodes, in the N-terminal cytoplasmic domain, with one Pathogenic missense.

The LGMD VCEP's classification of c.172C\>T p.Arg58Trp (VCV 197402), Pathogenic, three stars, as ClinVar-GKM 1.2 has it. It is the missense the PVS tab cites for the region row; its evidence is clinical (PM3_Very Strong, PP4, PP1). It also backs establishedPathogenicInExon.

The LGMD VCEP's classification of c.148C\>T p.Arg50Ter, Pathogenic, three stars. As the PVS tab says, a nonsense says nothing about whether the exon 4 residues matter, so it is not used for the region row. It backs establishedPathogenicInExon: SM 18 needs no reduction for an exon with expert-classified Pathogenic variants.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[ANO5 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal recessive (ClinGen Muscular Dystrophies and Myopathies GCEP, 2024-11-14) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), +2.0 | VUS-Mid, +2.0 |
| [CLN](#l-CLN) | No case encoded: neither proband is a countable biallelic case | 0.0: CLN_AFF_BIAL_OPEN_NON for both heterozygous probands (SM 4 Table 2, last column) |
| [SPL](#l-SPL) | +2.0 as SPL_PRD, with the same-exon missense inside it | +2.0: SPL_PRD_INIT +2.0 (lower orange path, a region with some evidence) × 1.0; the missense is cited on criticalRegion. SPL_SPA, SPL_FXN and SPL_INF ND |
| [POP](#l-POP) | POP_FRQ 0, biallelic threshold, no DAFT value | POP_FRQ 0.0: FAF 1.53e−5 against a biallelic DAFT of 0.000485. POP_HMZ NA |
| [LOC](#l-LOC) | Not in the fixture | ND: the PVS tab gives no yield and no relatives |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones to check: SPL_PRD_INIT +2.0 (SM 11 Figure 10, fourth row), PRD_MECH_EXON_REL × 1.0 (SM 18), CLN_AFF_BIAL_OPEN_NON 0.0 for each proband (SM 4 Table 2), POP_FRQ 0.0 (SM 3), POP_HMZ NA (SM 3 Table 7) and LOC ND (SM 5).
- Which Figure 10 row (class-changing; affects ATM, ADA).\*\* Figure 10 is read top down: an alternative start (−1.0); more than 50% or an entire critical domain (+6.0); more than 25% or part of a critical domain (+4.0); more than 10% or a region with some mechanistic evidence (+2.0); then three rows for 10% or less, set by an in-frame deletion predictor. Exon 4 is 14 of 913 residues (1.5%), so only the region wording gives points. The PVS tab picks that row on one Pathogenic missense in the exon, p.Arg58Trp (VCV 197402; LGMD VCEP, three stars). SM 11 suggests that several P/LP variants in the region could meet the row. Exon 4 has one three-star missense; p.Arg57Trp and p.Arg58Gln are P or LP from single submitters, with VUS from others. If one is not enough, the 10%-or-less rows apply. No in-frame predictor was run, so 0.0 (total 0.0, VUS-Low); a damaging call gives +1.0 (total +1.0, VUS-Low).
- Figure 10 against the text (affects ATM).\*\* For a deletion of 10% or less with a damaging in-frame prediction, the text gives +0.5 and the figure +1.0. Neither is used here, and ATM's 0.0 for no predictor stands either way. Figure 10's matrix also shows Suspected × Most as 0% (Likely × Most 25%), where the repository's primitives give the product, 0.125. This page is Established × All, so it is not affected.
- Exon relevance (class-changing).\*\* The PVS tab says exon 4 is in MANE and highly expressed in skeletal muscle, and SM 18 says no reduction is needed where an exon holds expert-classified Pathogenic variants: exon 4 holds two, both from the LGMD VCEP (p.Arg50Ter and p.Arg58Trp). So the tier is All, × 1.0. But gnomAD's pext for exon 4 is 0.59 in skeletal muscle (0.03 averaged over tissues), against 0.94 for exons 3 and 5, and GTEx has ENST00000684663, which lacks exon 4, at 4.63 TPM in muscle beside 7.97 for MANE. Under SM 18's definitions that reads as Most, × 0.5: SPL_PRD +1.0, total +1.0, VUS-Low. Which tier?
- The predicted product is close to a natural isoform.\*\* ENST00000684663 lacks exon 4 and one residue at the exon 3 acceptor; ENST00000682341 lacks exon 4 alone but has no muscle expression. If the shorter isoform makes working protein, an in-frame exon 4 skip might be tolerated, which weighs against the region row. SM 11 has no step for this. The isoform's level rests on GTEx isoform quantification; exon-level read coverage was not checked.
- SpliceAI just over the bar.\*\* Acceptor loss 0.211 (SpliceAI) and −0.215 (Pangolin), just over SM 11's 0.2. In both tools the delta is the whole reference score at the exon 4 acceptor (SpliceAI 0.211 to 0.000): the site is lost, but the tools rate exon 4 a weak exon to start with (SpliceAI donor 0.061). Read as uncertain, the blue path gives SPL_PRD 0.0 (total 0.0, VUS-Low). No cryptic site scores above 0.02 (SpliceAI acceptor gain 0.013 at +342; Pangolin gain 0.007), so the AG 9 nt into exon 4 is not predicted and the path stays lower orange.
- Single heterozygotes in an AR MDE.\*\* SM 4 Table 2's last column, a heterozygous VBC with no second variant (or phase unknown, or in cis), is +0.0 in every row; the registry codes it CLN_AFF_BIAL_OPEN_NON. Both probands are scored there as a 0.0 line with two items, as TRDN scored CLN_UAF_NON 0.0. ND or NA would give the same total. The items carry secondAlleleFound false, as TRDN's did, and no testingExtent, since the PVS tab names no test.
- Case fields (affects TRDN).\*\* The probands have a clinical suspicion of LGMD, not a diagnosis, so the case uses suspectedDiagnosis, with the general term (MONDO:0016971), not clinicalDiagnosis (first entered as clinicalSuspicion; renamed 2026-12-12 to match PKP2). Neither proband has phenotypes recorded, and SM 4's "consistent" rests on the proband's features. additionalVariantExists FALSE follows TRDN, but the PVS tab says only that no other ANO5 variant was found. The case model has no field for "no second variant in the gene". Add one?
- SPL_INF ND.\*\* SM 11 counts a P/LP informative variant only if it has the VBC's splice event. The exon 4 nonsense acts by NMD and the missense by the amino acid change; SpliceAI gives each a partial loss at the exon 4 acceptor (0.145 for c.148C\>T, 0.167 for c.172C\>T), in the uncertain band. SM 11 also says variants used for the region row should not count again as informative. ClinVar-GKM's only other splice-site P/LP variant at exon 4 is c.180+2T\>C (donor), LP from Labcorp alone (one star), so it fails SM 19's bar; SpliceAI gives it 0.061. Counted, SPL_INF +1.0 (total +3.0, still VUS-Mid).
- Exon relevance uses the VCEP records.\*\* The two LGMD VCEP Statements back establishedPathogenicInExon on transcriptRelevance, and p.Arg58Trp also backs the region row. Is using one variant for both steps a double count? The multiplier step only holds the points, so the page treats it as no.
- The VBC's own VCEP record.\*\* The LGMD VCEP classifies the VBC VUS (SCV005620285.1, three stars: PVS1_Moderate, PM2_Supporting), in line with this page. It is left out as circular, as on HNF4A, ADA and DYSF. Its summary counts five heterozygous individuals with no second variant and PM3 not met; the PVS tab's two probands look like a subset. It also says the skip removes 42 amino acids; exon 4 is 42 nucleotides, 14 residues.
- 13 or 14 residues.\*\* The PVS tab says 13 amino acids (13/913); p.(Pro47_Met60del) is 14, as exon 4 runs c.139 to c.180. 14/913 is 1.53%, still under 10%.
- POP.\*\* The grpmax FAF is 1.53e−5 (European non-Finnish, 26 of 28 alleles). The calculator's biallelic setting: √(1/50,000 × 0.25 ÷ 0.85) × 0.20 = 0.000485. The FAF is 0.03 × DAFT: 0.0. POP_HMZ is NA: a penetrance of 0.85 is not near 100%, and gnomAD has no homozygotes, so 0.0 would give the same total. DYSF made the same call.
- LOC ND.\*\* The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND and LOC is ND, as on ADA.
- Mechanism source.\*\* ClinGen has no dosage curation for ANO5. The Muscular Dystrophies and Myopathies GCEP rates ANO5 Definitive for autosomal recessive LGMD (2024-11-14); that record is a placeholder. Established LoF is from the PVS tab. ANO5's other Definitive MDE, autosomal dominant gnathodiaphyseal dysplasia, is a separate MDE and is not used.
- New fields.\*\* proteinConsequencePrediction gains regionWithSomeEvidenceAffected, to tell Figure 10's fourth row from the domain rows; criticalRegion gains mechanismEvidence; the proteinFeatureRecord gains enclosingFeature and pathogenicVariantsInRegion; the case gains suspectedDiagnosis. The pext record gains containsExon on each transcript. Penetrance 0.85 is entered as Typified by high penetrance (HP:4000158), as on DYSF.
- sumed, not stated in the sources: that the two probands are distinct people; that the transcripts without exon 4 are not clinically relevant (the PVS tab's reading). Looked up: gnomAD v4.1 counts and pext with GTEx transcript values (gnomAD API); SpliceAI and Pangolin for the VBC, c.148C\>T, c.172C\>T and c.180+2T\>C (Broad SpliceAI Lookup); VEP, transcripts, CDS and protein used to work out p.(Pro47_Met60del) and the cryptic AG (Ensembl 116); UniProt Q75V66 topology; ClinGen dosage (ANO5 not curated) and gene-disease validity; the VRS Alleles, ClinVar SCVs for every exon 4 variant and the LGMD VCEP records (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case reports, the gene-disease validity record, the specification document. Not run: an in-frame deletion predictor (MutationTaster or PROVEAN). Not in the sources, so left out: sex, age, phenotype detail, testing method, relatives, whether a non-genetic cause was excluded.
