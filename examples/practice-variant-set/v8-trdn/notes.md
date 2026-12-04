# V8 TRDN c.1462A>T

VUS-Low at 0.0: HOD 0.0 (POP 0.0, CLN 0.0, LOC ND) and PFD 0.0 (NUL). Like NF1, this page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. It is the first page where exon relevance, not mechanism, decides the NUL points. The nonsense change is predicted to cause NMD, which earns +6.0, and LoF is the established mechanism. But the exon that holds it is not in the transcript that matters in heart, and SM 18 names TRDN's later exons as its own example of exons to multiply by zero. The only individual is an unaffected heterozygote for a recessive MDE, which SM 4 does not score. The open questions say where TRDN bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| TRDN NM_006073.4:c.1462A\>T (p.Lys488Ter) | catecholaminergic polymorphic ventricular tachycardia (MONDO:0017990), AR | PVS v8 tab; scores worked from SM 3–5, 8, 18, 19 (November 2026 review version) | PVS-V8-TRDN |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the MANE Select transcript and the cardiac-predominant transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:12261](#r-HGNC-12261) or [\#/evidence/svcv4.record:TRDN-cpvt.epidemiology](#r-svcv4.record-TRDN-cpvt.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | 0.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data |  |
| [CLN_UAF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_UAF_NON](#l-CLN) | [CLN_UAF](#l-CLN) | count_times_points | 0.0 points | unaffectedIndividualObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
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

HOD sums its three families: POP 0.0, CLN 0.0 and LOC ND, for 0.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: two alleles in gnomAD v4.1, a group maximum FAF of 4.06e−6, about 1% of the biallelic DAFT of 3.9e−4. POP_HMZ is NA: SM 3 counts homozygotes for an AR MDE only at near-100% penetrance, and the PVS tab gives 0.75.

### CLN: Clinical observations {#l-CLN}

No affected person carries the VBC, so CLN_AFF is ND. The one individual is unaffected and heterozygous, with no other TRDN variant found. For a recessive MDE, SM 4 scores an unaffected person only with a second P/LP variant in trans, so CLN_UAF_NON gives 0.0. The family history of sudden cardiac death is not scored. CLN 0.0.

### LOC: Locus data {#l-LOC}

No diagnostic yield in the PVS tab and no genotyped relatives: LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the nonsense change to NUL rather than CDS: NMD is predicted and no alternative start rescues it; no splicing change is predicted. The NUL line is shown in its own section below.

### NUL: A null VBC: the protein is lost {#l-NUL}

The stop codon is in exon 23 of 41, 588 nt before the last exon junction, so NMD is predicted: SM 8's yellow path, NUL_PRD_INIT +6.0. LoF is the established mechanism, but exon 23 is not in the cardiac transcript, and SM 18 names TRDN exons 9 to 41 as Few and as not needed for disease: × 0.0, so NUL_PRD is 0.0. NUL_FXN is ND. NUL_INF is ND: exon 23 holds only VUS, and no TRDN classification meets SM 19's bar. NUL 0.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC as a VRS Allele. ClinVar has no record of it, so it is computed here rather than taken from ClinVar-GKM: the T at g.123331888 becomes A, written as a LiteralSequenceExpression. Its ClinGen Allele Registry id, CA365563886, is not used as the Allele's id. There are no other variants: the ClinVar variants in the summary record are named by id only.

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
<td><a href="#r-ga4gh-VA.x1VY-QBNgQNWTqUkHfasIgMCmHJbrQJe"><span class="cut" title="ga4gh:VA.x1VY-QBNgQNWTqUkHfasIgMCmHJbrQJe">ga4gh:VA.x1VY-QBNgQ…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V8-TRDN.gnomad">svcv4.record:PVS-V8-TRDN.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V8-TRDN.gnomad">svcv4.record:PVS-V8-TRDN.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V8-TRDN.vep">svcv4.record:PVS-V8-TRDN.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V8-TRDN.spliceai">svcv4.record:PVS-V8-TRDN.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V8-TRDN.pangolin">svcv4.record:PVS-V8-TRDN.pangolin/focus</a><br />
<a href="#r-svcv4.record-TRDN.transcripts">svcv4.record:TRDN.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance, the MANE Select transcript, and NM_001256021.1, the cardiac-predominant transcript the PVS tab names. transcriptRelevance and the transcript set point to it.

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
<td><a href="#r-HGNC-12261">HGNC:12261</a></td>
<td><a href="#r-svcv4.record-TRDN-cpvt.epidemiology">svcv4.record:TRDN-cpvt.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V8-TRDN.vep">svcv4.record:PVS-V8-TRDN.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-TRDN.transcripts">svcv4.record:TRDN.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-TRDN.exon-expression">svcv4.record:TRDN.exon-expression/value/gene</a><br />
<a href="#r-svcv4.record-TRDN.clinvar-lof-variants">svcv4.record:TRDN.clinvar-lof-variants/value/gene</a><br />
<a href="#r-svcv4.record-TRDN.clingen-dosage">svcv4.record:TRDN.clingen-dosage/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0017990">MONDO:0017990</a></td>
<td><a href="#r-svcv4.record-TRDN-cpvt.epidemiology">svcv4.record:TRDN-cpvt.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-TRDN.clingen-dosage">svcv4.record:TRDN.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-TRDN-cpvt.epidemiology">svcv4.record:TRDN-cpvt.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_006073.4">NM_006073.4</a></td>
<td><a href="#r-svcv4.record-PVS-V8-TRDN.vep">svcv4.record:PVS-V8-TRDN.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V8-TRDN.spliceai">svcv4.record:PVS-V8-TRDN.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V8-TRDN.pangolin">svcv4.record:PVS-V8-TRDN.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-TRDN.transcripts">svcv4.record:TRDN.transcripts/value/transcripts/32/refseq</a><br />
<a href="#r-svcv4.record-TRDN.exon-expression">svcv4.record:TRDN.exon-expression/value/exon/transcript</a><br />
<a href="#r-svcv4.record-TRDN.clinvar-lof-variants">svcv4.record:TRDN.clinvar-lof-variants/value/transcript</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-NM_001256021.1">NM_001256021.1</a></td>
<td><a href="#r-svcv4.record-TRDN.transcripts">svcv4.record:TRDN.transcripts/value/transcripts/51/refseq</a><br />
<a href="#l-NUL">NUL_PRD_EXON_REL › transcriptRelevance/value/diseaseRelevantTranscripts/0/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The one individual: unaffected, heterozygous, with a family history of sudden cardiac death and no other variant found in TRDN. The record carries the unaffected status as excludedPhenotypes and the history as familyHistory; the PVS tab gives no relatives, so there are no members. The record holds facts only; zygosity, the missing second allele and penetrance are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 query from the PVS v8 tab: two alleles, both in exomes, both South Asian. The group maximum FAF is under ancillaryResults; POP_FRQ compares it with the DAFT. There are no homozygotes.

The DAFT calculator inputs, a gene–disease record every TRDN CPVT classification can cite. The biallelic DAFT, √(1/7,000 × 0.02 ÷ 0.75) × 0.20 = 3.9e−4, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence and proteinConsequencePrediction. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown. VEP gives no NMD call here; the stop codon was placed from the Ensembl CDS.

The SpliceAI deltas behind spliceImpactPredicted false: the largest is 0.05, under SM 6's 0.1 threshold for an unlikely splice change.

The Pangolin scores, a second predictor agreeing with SpliceAI.

The transcript facts behind transcriptRelevance: TRDN's 63 protein-coding transcripts in Ensembl 116. 34 hold the VBC, in the exon matching MANE exon 23 (numbered 16 to 23 by model); most are long-read models of the full-length transcript. ENST00000546248.7, which matches NM_001256021, has MANE exons 1 to 7 and a longer exon 8, and does not hold it.

Exon-level expression behind exonRelevanceTier Few: gnomAD's pext for exon 23 is 0.021 in heart left ventricle, so almost none of TRDN's expression there includes the exon. It is higher in skeletal muscle (0.63), where the full-length transcript dominates.

What the PVS tab's ClinVar screenshot shows, as counts from ClinVar-GKM 1.2: TRDN LoF variants are P or LP almost only in MANE exons 1 to 8. It backs transcriptRelevance and the NUL_INF ND judgement. plpOrBlbAfterExon8 lists the exceptions: two LP from one lab each, four with a P or LP submission among VUS ones, and one LB. inVbcExon lists the two exon 23 variants, both VUS.

ClinGen's dosage curation of TRDN: score 30, a gene for an autosomal recessive phenotype, with the MDE as its disease. With the PVS tab and the Definitive gene-disease validity, it is behind mechanismClass Established.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[TRDN gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal recessive (ClinGen Catecholaminergic Polymorphic Ventricular Tachycardia GCEP, 2021-01-20) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), 0.0 | VUS-Low, 0.0 |
| [POP_FRQ](#l-POP) | 0, biallelic threshold | 0.0: group maximum FAF 4.06e−6 against a biallelic DAFT of 3.9e−4; POP_HMZ NA |
| [CLN_UAF](#l-CLN) | 0.0, "expected for a recessive condition" | 0.0: CLN_UAF_NON, a heterozygote with no P/LP variant in trans (SM 4); CLN_AFF ND |
| [NUL](#l-NUL) | 0.0, "LoF weight is uncertain" | 0.0: NUL_PRD_INIT +6.0 (SM 8 yellow path) × 0.0 (SM 18: exon in Few disease-relevant transcripts, and named as not needed); NUL_FXN and NUL_INF ND |
| [LOC](#l-LOC) | Not encoded | ND: no diagnostic yield and no genotyped relatives |
| VBC | Placeholder CAID | A VRS Allele computed here; ClinVar has no record of it |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: NUL_PRD_EXON_REL × 0.0 (SM 18), CLN_UAF_NON 0.0 (SM 4), NUL_INF ND (SM 8 and SM 19), the biallelic DAFT (SM 3) and POP_HMZ NA (SM 3 Table 7). NUL_PRD_INIT +6.0 follows SM 8's yellow path directly.
- Exon relevance: Few, and named as not needed (new).\*\* SM 18 takes TRDN as its own example: the 8-exon transcript is the one expressed most in heart, nearly all ClinVar P variants are in exons 1 to 8, and so variants in MANE exons 9 to 41 go in the Few category; separately it says an exon known not to matter for disease should have its score multiplied by zero, and gives TRDN exons 9 to 41 as the case. Both routes give × 0.0. The data agree: Ensembl 116's ENST00000546248.7 (NM_001256021, 8 exons) lacks the exon; gnomAD pext for exon 23 is 0.021 in heart left ventricle against 0.89 to 0.95 for the shared exons; GTEx has the cardiac transcript at 87.6 TPM in left ventricle against 2.3 for MANE. The data item carries both exonRelevanceTier Few and exonKnownIrrelevant true. Other readings: Most (× 0.5) gives NUL +3.0 and a total of +3.0 (VUS-Mid); All gives +6.0 (Likely pathogenic). The PVS tab gives no tier, so the SM 18 text decides here.
- Disease-relevant transcripts as a field (affects HNF4A, PAH, ACTC1).\*\* On the earlier pages transcriptRelevance lists the models judged not relevant (notRelevant). Here the point is the reverse: 34 of 63 protein-coding models hold the exon, MANE Select among them, and the one that matters does not. This page adds diseaseRelevantTranscripts, naming the cardiac transcript, and leaves notRelevant out rather than list 34 models. Use one field for both, or keep both?
- NM_001256021 version.\*\* The PVS tab names NM_001256021.1; NCBI's current version is NM_001256021.2, and Ensembl's cross-reference carries no version. The concept uses the PVS tab's .1. The exon content that matters (MANE exons 1 to 7 and an extended exon 8) is the same in Ensembl 116.
- Mechanism with a Few tier.\*\* LoF is established (ClinGen Definitive, AR; haploinsufficiency score 30; the PVS tab), so mechanismClass is Established, × 1.0. SM 18's matrix multiplies the two axes, so the tier alone zeroes the points. establishedPathogenicInExon is false: no P or LP variant in exon 23.
- NUL_INF ND, and the PVS tab's ClinVar screenshot.\*\* SM 8 counts only other NMD-predicted variants that sit in the VBC's own exon. Exon 23 has two, c.1438G\>T p.Glu480Ter and c.1463del p.Lys488fs, both VUS. No TRDN submission in ClinVar-GKM 1.2 is above criteria provided, single submitter, and no VCEP covers TRDN, so none meets SM 19's three-star bar anyway. The screenshot's point, that LoF after exon 8 is not P or LP, mostly holds: of 45 such variants, 35 are VUS only, but c.892C\>T and c.1393A\>T are LP from one lab each, four more have a P or LP submission among VUS ones, and three have only flagged LP submissions. One is LB (c.889del, exon 10, one submitter). The screenshot is not transcribed, so the page cites a ClinVar-GKM summary record in its place. If the LB variant were counted despite the exon rule and the star bar, NUL_INF −1.0 gives NUL −1.0 and a total of −1.0, which is Likely benign. SM 18 asks for both lines to be re-examined if P/LP variants sit in an exon scored Few; none is in exon 23.
- A new record type.\*\* classifiedVariantSummaryRecord is new: counts of TRDN LoF variants by region and aggregate classification, the later-exon exceptions, and the variants in the VBC's exon. It backs transcriptRelevance and the NUL_INF judgement. The variants are named by ClinVar variation id, not entered under variants, since none is scored. Is a summary record the right shape, or should the screenshot be cited as a Document?
- CLN_UAF for a heterozygote in an AR MDE (new code on a page).\*\* SM 4 says that for a recessive MDE an unaffected person counts only when the VBC is homozygous or confirmed in trans with a P or LP variant; with no such variant, or unknown phase, no points. The PVS tab says no other TRDN variant was found, so the registry's CLN_UAF_NON applies, 0.0. The penetrance, 0.75, is also under SM 4's 80% row, which gives 0.0 on its own (CLN_UAF_LOW, as on ACTC1). Coding CLN_UAF NA instead gives the same total. Which code should a page use when both reasons hold? The data item carries secondAlleleFound false, a new field.
- CLN_AFF ND.\*\* No affected person carries the VBC, and SM 4 marks CLN_AFF ND when no case adds weight. The registry also has CLN_AFF_BIAL_UAF (an unaffected person scored 0.0 in Table 2 and moved to CLN_UAF). Using it gives the same total. ACTC1 left its unaffected person out of CLN_AFF too.
- The family history of sudden cardiac death.\*\* No SM 4 or SM 5 rule scores it: the relatives are not genotyped and their CPVT status is not given, so LOC_SEG is ND, and it does not make the individual affected. It most likely explains why the person was tested, the kind of ascertainment SM 4 warns about. The case record carries it as familyHistory (HP:0001645), as ACTC1 carries its DCM history.
- Unaffected status.\*\* The PVS tab says only "unaffected", with no age, exercise testing or Holter. SM 4 asks for well-phenotyped individuals of an age when the MDE would show. The case record carries the status as excludedPhenotypes, Effort-induced polymorphic ventricular tachycardia (HP:0004758), an assumed code; HPO has no CPVT term.
- Biallelic DAFT.\*\* √(1/7,000 × 0.02 ÷ 0.75) × 0.20 = 3.9e−4, so 1.5 × DAFT is 5.9e−4. The group maximum FAF, 4.06e−6 (South Asian, two alleles), is about 1% of the DAFT: POP_FRQ 0.0. SM 3 Table 2's binned AR value (1/5,000 bin, 50% penetrance bin) is 0.020, with both heterogeneities at 1. Any reasonable input gives 0.0 here.
- POP_HMZ NA (affects PAH, ATM).\*\* SM 3 Table 7 counts homozygotes for an AR MDE only when its age-matched penetrance is near 100%; the PVS tab gives 0.75, so the line is NA, as on FOXG1. gnomAD has no homozygotes, so ND or 0.0 would give the same total. PAH and ATM, both AR, do not show the line.
- LOC ND.\*\* The PVS tab gives no diagnostic yield, and there is no affected proband for LOC_PHE to apply to. LOC carries ND as its coded outcome, as on FOXG1.
- Exon 23 near its 3' end.\*\* The VBC is 9 nt before the exon 23 donor. SpliceAI (largest delta 0.05) and Pangolin (0.039) predict no splice effect, so variantConsequence has spliceImpactPredicted false and SPL is not a candidate.
- VBC not in ClinVar.\*\* ClinVar-GKM has no record of c.1462A\>T, so the VRS Allele is computed on this page (VRS 2.0 digest, a LiteralSequenceExpression A at g.123331888). The method reproduces ClinVar-GKM's ids for two other TRDN exon 23 SNVs. The PVS tab's ClinGen Allele Registry id, CA365563886, is not used as the Allele's id.
- Statement direction for a VUS.\*\* As on ACTC1: direction neutral, vus_low with a broadMatch to variant_of_uncertain_significance. Here the score is exactly 0.0.
- Penetrance qualifier.\*\* 0.75 is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%.
- sumed, not stated in the sources: the HPO codes; that "no other variant in gene" means no second TRDN variant was found by the test that found the VBC. Looked up: gnomAD v4.1 frequency, pext and GTEx transcript expression (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, transcripts, RefSeq cross-references and the CDS that places the stop codon (Ensembl 116); NCBI's current NM_001256021 version; ClinGen dosage and gene-disease validity; the ClinVar TRDN LoF submissions (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case report, the gene-disease validity record, the specification document. Not in the sources, so left out: sex, age, testing method and gene coverage, how the individual was phenotyped, and the relatives' number, relationships and genotypes.
