# Example FBN1 c.7003C>T

Pathogenic at +12.5: HOD +10.5 (POP 0.0, CLN +8.5, LOC +2.0) and PFD +2.0 (MIS). Every score is the one SM 24 §3 (November 2026 review version) works out for this worked variant. It is the first page with two scored PFD families: MIS +2.0 is kept and SPL −1.0 is not, because SM 6 keeps the amino acid score when the splice score is negative. The open questions say where FBN1 bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| FBN1 NM_000138.5:c.7003C\>T (p.Arg2335Trp) | Marfan syndrome (MONDO:0007947), AD | SM 24 §3 (November 2026 review version); PVS Example: FBN1 tab | PVS-EXAMPLE-FBN1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:3603](#r-HGNC-3603) or [\#/evidence/svcv4.record:FBN1-marfan-syndrome.epidemiology](#r-svcv4.record-FBN1-marfan-syndrome.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +12.5 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +10.5 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +8.5 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +1.5 points |  |
| [CLN_AFF_MONO_CONS_THOR](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.5 points | affectedCaseObservation |
| [CLN_AFF_MONO_SPEC_THOR](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +1.0 points | affectedCaseObservation |
| [CLN_DNV](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +7.0 points |  |
| [CLN_DNV_SPEC_CONF](#l-CLN) | [CLN_DNV](#l-CLN) | count_times_points | +7.0 points | deNovoCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +2.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | +2.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +2.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | +2.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +2.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | +2.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | +2.0 points | inSilicoPrediction |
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

HOD sums its three families: POP 0.0, CLN +8.5 and LOC +2.0, for +10.5. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the grpmax FAF, 2.80e−7 in the non-Finnish European group, is below 1.5 × the DAFT of 1.18e−5 (1.77e−5).

### CLN: Clinical observations {#l-CLN}

Proband 1 (TAAD, TAAD panel) is CONSISTENT: +0.5. Proband 2 (ectopia lentis, exome) is SPECIFIC: +1.0. CLN_AFF +1.5. Proband 2's variant is de novo with parentage confirmed, which CLN_DNV adds on top: +7.0. CLN +8.5.

### LOC: Locus data {#l-LOC}

LOC_PHE +2.0 for proband 2's ectopia lentis (yield about 60%); proband 1's TAAD would give 0.0. No segregation data, so LOC_SEG is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD is initial +2.0 (REVEL 0.841, band 0.773 to 0.878) × exon multiplier 1.0. MIS_FXN and MIS_INF are ND. +2.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI and Pangolin predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA016924, is not used as the Allele's id. No other variant is cited.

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
<td><a href="#r-ga4gh-VA.gjOp0Lj4SuHeSgpsuGGlQjr-cM75iGD9"><span class="cut" title="ga4gh:VA.gjOp0Lj4SuHeSgpsuGGlQjr-cM75iGD9">ga4gh:VA.gjOp0Lj4Su…</span></a></td>
<td><a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.gnomad">svcv4.record:PVS-EXAMPLE-FBN1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.gnomad">svcv4.record:PVS-EXAMPLE-FBN1.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.gnomad">svcv4.record:PVS-EXAMPLE-FBN1.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.vep">svcv4.record:PVS-EXAMPLE-FBN1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.revel">svcv4.record:PVS-EXAMPLE-FBN1.revel/focus</a><br />
<a href="#r-svcv4.record-FBN1.transcripts">svcv4.record:FBN1.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.spliceai">svcv4.record:PVS-EXAMPLE-FBN1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.pangolin">svcv4.record:PVS-EXAMPLE-FBN1.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript. No VCEP classification is cited, so there is no VCEP condition. ClinGen's dosage curation names the MDE itself, MONDO:0007947.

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
<td><a href="#r-HGNC-3603">HGNC:3603</a></td>
<td><a href="#r-svcv4.record-FBN1-marfan-syndrome.epidemiology">svcv4.record:FBN1-marfan-syndrome.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-FBN1-ectopia-lentis.diagnostic-yield">svcv4.record:FBN1-ectopia-lentis.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.vep">svcv4.record:PVS-EXAMPLE-FBN1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-FBN1.transcripts">svcv4.record:FBN1.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-FBN1.clingen-dosage">svcv4.record:FBN1.clingen-dosage/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0007947">MONDO:0007947</a></td>
<td><a href="#r-svcv4.record-FBN1-marfan-syndrome.epidemiology">svcv4.record:FBN1-marfan-syndrome.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-FBN1-ectopia-lentis.diagnostic-yield">svcv4.record:FBN1-ectopia-lentis.diagnostic-yield/value/condition</a><br />
<a href="#r-svcv4.record-FBN1.clingen-dosage">svcv4.record:FBN1.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-FBN1-marfan-syndrome.epidemiology">svcv4.record:FBN1-marfan-syndrome.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000138.5">NM_000138.5</a></td>
<td><a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.vep">svcv4.record:PVS-EXAMPLE-FBN1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.revel">svcv4.record:PVS-EXAMPLE-FBN1.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-FBN1.transcripts">svcv4.record:FBN1.transcripts/value/transcripts/1/refseq</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.spliceai">svcv4.record:PVS-EXAMPLE-FBN1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-EXAMPLE-FBN1.pangolin">svcv4.record:PVS-EXAMPLE-FBN1.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: TAAD and no other features, a TAAD gene panel with no other variant of interest. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the sources give no sex or age.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: ectopia lentis, an exome with no other variant of interest, and the variant de novo with parentage confirmed. The two members are the parents, neither with the VBC; deNovoCaseObservation points to the record. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the sources give no sex or age.

The gnomAD v4.1 result: four alleles in 1,613,678, two in the non-Finnish European group, which sets the grpmax FAF, and two in Remaining, which gnomAD leaves out of grpmax. Counts from the gnomAD browser API, 2026-11-27.

The DAFT calculator inputs, a gene–disease record every FBN1 classification can cite. The DAFT, 0.0002 × 0.1 × 1.0 ÷ 0.85 × ½ = 1.18e−5, stays on POP_FRQ's daft data item.

The diagnostic yield behind LOC_PHE, for isolated ectopia lentis. LOC_PHE's data item carries the value used (0.60, the low end) and nonSegregationObserved.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO, as a ComputationalVariantFunctionalImpactAnalysisResult. The version is a gap.

The transcript facts behind transcriptRelevance: FBN1's 4 protein-coding transcripts in Ensembl 116. The MANE transcript and one other hold the VBC in exon 58; the other 2 are short models ending before it.

ClinGen's dosage curation of FBN1. MIS_PRD_EXON_REL reads no mechanism, so this record is cited from the Statement only; SM 24 uses it to state the LoF mechanism.

The SpliceAI deltas behind SPL_PRD_INIT, all far below any splice-altering threshold.

The Pangolin scores behind SPL_PRD_INIT, the second predictor SM 24 shows.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[FBN1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +5.0 | Pathogenic, +12.5 |
| [CLN](#l-CLN) | CLN_AFF only | +8.5: CLN_AFF +1.5 (proband 1 CONSISTENT +0.5, proband 2 SPECIFIC +1.0) and CLN_DNV +7.0 (proband 2, parentage confirmed) |
| LOC_PHE, LOC_SEG | Not encoded | +2.0 for isolated ectopia lentis (about 60%); LOC_SEG ND |
| [PFD](#l-PFD) | MIS only | MIS +2.0 kept, SPL −1.0 scored and not kept |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **Two candidate families (new shape).** PFD holds both MIS and SPL, and its evidenceOutcome names the one it selected (MIS). PFD's score is MIS's, never a sum. This is the Evidence Code Mapping tab's proposal; is it the shape to keep?
- ND and NA lines inside a product (affects the build check).\*\* SPL_PRD is the product of SPL_PRD_INIT −1.0 and SPL_PRD_EXON_REL, which is NA because exon relevance scales positive points only. The NA line has no score, so the product takes SPL_PRD_INIT alone. The build check now skips ND, NA and non-contributing lines in sums and products; HNF4A and LDLR come out the same.
- SPL_PRD floor (affects the registry).\*\* The registry caps SPL_PRD at 0 to +6, which would turn this −1.0 into 0.0. SM 24 applies SPL_PRD −1.0, so the floor should be at most −1, like CDS_PRD's.
- MIS_FXN and MIS_INF: ND or NA.\*\* SM 24 §3.4 first says MIS_FXN_NA and MIS_INF_NA, then sums them as MIS_FXN_ND and MIS_INF_ND. No assay and no classified codon variant is no data, so this page uses ND.
- MIS_INF at codon 2335.\*\* SM 24 says there are no P/LP or B/LB missense variants in the codon. ClinVar has c.7003C\>G p.Arg2335Gly as LP from one submitter (with a VUS from another), and c.7004G\>A p.Arg2335Gln as VUS from four. Neither is from the FBN1 VCEP. Presumably they fail SM 19's review-status bar; should the ND line say so, as asked for LDLR's SPL_INF?
- LOC_PHE across probands (affects LDLR).\*\* SM 24 judges both probands: TAAD gives below 33% (0.0) and ectopia lentis about 60% (+2.0), and it keeps the higher. The data item holds only the one used and cannot say which proband it came from. Should locusPhenotypeSpecificity carry a case pointer, with one item per proband judged?
- Circularity, and a different story in ClinVar.\*\* The FBN1 VCEP classified the VBC Likely Pathogenic (SCV003762201.2), left out as circular. Its evidence differs from SM 24's: a TAAD proband with at least 5 affected relatives (PP1_strong), and 2 ectopia lentis reports (PMID 29357934, 12203992), with no de novo case. SM 24 has no segregation data (LOC_SEG ND) and a confirmed de novo. The worked example looks adapted for teaching, so the case reports stay placeholders.
- De novo in the case record.\*\* Proband 2's record shows de novo as two members with parentOfProband TRUE and vbcExists FALSE, plus confirmedParentalRelationship TRUE. The case model has no de novo field of its own. Is that enough for deNovoCaseObservation to point to?
- ComputationalVariantFunctionalImpactAnalysisResult.\*\* REVEL, SpliceAI and Pangolin are records of that class, its first use on these pages (LDLR's splice prediction stayed a DataItem because the tool is unnamed). transcriptVariationContext must be an Allele or an IRI, so it points to the transcript concept. SpliceAI and Pangolin give several scores; impactScore holds the largest and ancillaryResults the rest. Their versions are left out: the lookup service does not report them.
- PFD with a negative candidate.\*\* SM 24 states the rule only for a negative splice score. What if both are positive, or MIS is negative and SPL positive?
- Penetrance qualifier.\*\* 0.85 is entered as Typified by high penetrance (HP:4000158), as for LDLR's 0.8.
- sumed, not stated in the sources: the HPO codes for the probands' phenotypes; that both of proband 2's parents were tested. Looked up: gnomAD v4.1 counts and FAF (gnomAD browser API); SpliceAI and Pangolin scores (Broad SpliceAI Lookup); VEP and transcripts (Ensembl 116); ClinGen dosage; the VBC's VRS Allele (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case reports, the REVEL version. Not in the sources, so left out: sex and ages.
