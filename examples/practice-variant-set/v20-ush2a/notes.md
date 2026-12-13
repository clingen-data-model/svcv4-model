# V20 USH2A exons 63-64 deletion

Likely pathogenic at +9.0: HOD +7.0 (POP 0.0, CLN +5.0, LOC +2.0) and PFD +2.0 (CDS). This page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. It is the first copy-number page: an in-frame deletion of exons 63 and 64 with unknown breakpoints, scored on SM 13's violet path by the share of protein it removes. The VBC is ClinVar-GKM's CategoricalVariant with a VRS CopyNumberChange member, since VRS has no Allele for unknown breakpoints. The three probands fill three columns of SM 4 Table 2: homozygous, in trans with a VUS, and in trans with a P/LP variant. The open questions say where USH2A bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| USH2A NM_206933.3:c.12295-?\_14133+?del (deletion of exons 63 and 64) | Usher syndrome (MONDO:0019501), AR | PVS v20 tab; scores worked from SM 3–5, 13, 18, 19 (November 2026 review version) | PVS-V20-USH2A |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript, and the conditions the two ClinVar submitters classified for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:12601](#r-HGNC-12601) or [\#/evidence/svcv4.record:USH2A-usher-syndrome.epidemiology](#r-svcv4.record-USH2A-usher-syndrome.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +9.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +7.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +5.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +5.0 points |  |
| [CLN_AFF_BIAL_THOR_HOM](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +1.0 points | affectedCaseObservation |
| [CLN_AFF_BIAL_UNCM_CTV](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +1.0 points | affectedCaseObservation |
| [CLN_AFF_BIAL_RARE_CTP](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +3.0 points | affectedCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +2.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | +2.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +2.0 points | variantConsequence |
| [CDS](#l-CDS) | [PFD](#l-PFD) | sum_with_cap | +2.0 points |  |
| [CDS_PRD_FXN](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | +2.0 points |  |
| [CDS_PRD](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | product | +2.0 points |  |
| [CDS_PRD_INIT](#l-CDS) | [CDS_PRD](#l-CDS) | value_by_path | +2.0 points | proteinConsequencePrediction |
| [CDS_PRD_EXON_REL](#l-CDS) | [CDS_PRD](#l-CDS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [CDS_FXN](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | classify_and_combine | no data |  |
| [CDS_INF](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +5.0 and LOC +2.0, for +7.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0. The gnomAD SV that deletes both exons has a FAF of 0.000139 (the PVS tab's, from 9 African alleles in 33,808), about 0.2 times the biallelic DAFT of 0.000707.

### CLN: Clinical observations {#l-CLN}

Autosomal recessive, so all three probands go to SM 4 Table 2, each in its own column, all on the thorough-testing rows (a large hearing loss panel). Proband 1 is homozygous: +1.0. Proband 2 is in trans with a VUS, genotype likelihood 0.000151: +1.0. Proband 3 is in trans with a P/LP pLoF, likelihood 0.0000318: +3.0. CLN_AFF +5.0.

### LOC: Locus data {#l-LOC}

LOC_PHE +2.0: the PVS tab gives a ~60% yield for the Usher phenotype with other genes ruled out, the 51-67% band, applied once. No segregation data, so LOC_SEG is ND.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the deletion to SM 13. It is subgenic, keeps the first coding exon and keeps the frame, so no NMD: the violet path, scored under CDS. The orange (NMD) path, scored under NUL, does not apply, so CDS is the only family run.

### CDS: A VBC that alters the coding sequence without loss of the transcript {#l-CDS}

CDS_PRD is initial +2.0 (more than 10% of the protein removed, no known critical domain) × exon multiplier 1.0 (LoF established; both exons in every functionally equivalent transcript). CDS_FXN and CDS_INF are ND. +2.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a CategoricalVariant whose member is a VRS CopyNumberChange (loss) with open outer ends, as the breakpoints are unknown. The PVS tab's CAID, CA3246685756, is a precise deletion in the Allele Registry and is not used. Then the gnomAD SV, as a CopyNumberChange computed on this page, and the two second alleles (c.1000C\>G, c.11241C\>A), ClinVar CategoricalVariants each with its member Allele.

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
<td><a href="#r-clinvar-177859">clinvar:177859</a></td>
<td><a href="#r-svcv4.record-PVS-V20-USH2A.vep">svcv4.record:PVS-V20-USH2A.vep/value/variant</a><br />
<a href="#r-svcv4.record-USH2A.transcripts">svcv4.record:USH2A.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-CX.tM09M3mPwQpD4pK1oERDoB5cLDUqVG9W"><span class="cut" title="ga4gh:CX.tM09M3mPwQpD4pK1oERDoB5cLDUqVG9W">ga4gh:CX.tM09M3mPwQ…</span></a></td>
<td><a href="#r-clinvar-177859">clinvar:177859/members/0</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-CX.qJQ_2Dih7sv9Bc8P02fxA331F0svhj2M"><span class="cut" title="ga4gh:CX.qJQ_2Dih7sv9Bc8P02fxA331F0svhj2M">ga4gh:CX.qJQ_2Dih7s…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V20-USH2A.gnomad-sv">svcv4.record:PVS-V20-USH2A.gnomad-sv/focus</a><br />
<a href="#r-svcv4.record-PVS-V20-USH2A.gnomad-sv">svcv4.record:PVS-V20-USH2A.gnomad-sv/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V20-USH2A.gnomad-sv">svcv4.record:PVS-V20-USH2A.gnomad-sv/subCohortFrequency/1/focus</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-48342">clinvar:48342</a></td>
<td><a href="#r-svcv4.record-PVS-V20-USH2A.proband-2">svcv4.record:PVS-V20-USH2A.proband-2/compoundHetVariant/variant</a><br />
<a href="#r-clinvar.submission-SCV000065359.6">clinvar.submission:SCV000065359.6/proposition/subject</a><br />
<a href="#l-CLN">CLN_AFF_BIAL_UNCM_CTV › affectedCaseObservation/value/secondAllele/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.ettSah27e2w9mnR0tFGrmuVFCzb1mesn"><span class="cut" title="ga4gh:VA.ettSah27e2w9mnR0tFGrmuVFCzb1mesn">ga4gh:VA.ettSah27e2…</span></a></td>
<td><a href="#r-clinvar-48342">clinvar:48342/constraints/0/allele</a><br />
<a href="#r-clinvar-48342">clinvar:48342/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-506273">clinvar:506273</a></td>
<td><a href="#r-svcv4.record-PVS-V20-USH2A.proband-3">svcv4.record:PVS-V20-USH2A.proband-3/compoundHetVariant/variant</a><br />
<a href="#r-clinvar.submission-SCV000840528.4">clinvar.submission:SCV000840528.4/proposition/subject</a><br />
<a href="#l-CLN">CLN_AFF_BIAL_RARE_CTP › affectedCaseObservation/value/secondAllele/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.C_6DAH_LNe-mgpXEeBIp76KitcrqoikI"><span class="cut" title="ga4gh:VA.C_6DAH_LNe-mgpXEeBIp76KitcrqoikI">ga4gh:VA.C_6DAH_LNe…</span></a></td>
<td><a href="#r-clinvar-506273">clinvar:506273/constraints/0/allele</a><br />
<a href="#r-clinvar-506273">clinvar:506273/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Usher syndrome (clinvar.trait:38085, MedGen CN469326), the condition the Hearing Loss VCEP classified for, which ClinVar relates to the MDE, MONDO:0019501, as a relatedMatch; and LMM's "not specified" (clinvar.trait:16789). For the gene, ClinVar-GKM codes ncbigene:7399, an exactMatch of HGNC:12601, so both Statements point to the HGNC concept.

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
<td><a href="#r-HGNC-12601">HGNC:12601</a></td>
<td><a href="#r-svcv4.record-USH2A-usher-syndrome.epidemiology">svcv4.record:USH2A-usher-syndrome.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-USH2A.gnomad-cooccurrence.plof-moderate-missense">svcv4.record:USH2A.gnomad-cooccurrence.plof-moderate-missense/value/gene</a><br />
<a href="#r-svcv4.record-USH2A.gnomad-cooccurrence.moderate-missense-missense">svcv4.record:USH2A.gnomad-cooccurrence.moderate-missense-missense/value/gene</a><br />
<a href="#r-svcv4.record-USH2A-usher-syndrome.diagnostic-yield">svcv4.record:USH2A-usher-syndrome.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V20-USH2A.vep">svcv4.record:PVS-V20-USH2A.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-USH2A.transcripts">svcv4.record:USH2A.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-USH2A.clingen-dosage">svcv4.record:USH2A.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV000840528.4">clinvar.submission:SCV000840528.4/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV000065359.6">clinvar.submission:SCV000065359.6/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0019501">MONDO:0019501</a></td>
<td><a href="#r-svcv4.record-USH2A-usher-syndrome.epidemiology">svcv4.record:USH2A-usher-syndrome.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-USH2A-usher-syndrome.diagnostic-yield">svcv4.record:USH2A-usher-syndrome.diagnostic-yield/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-USH2A-usher-syndrome.epidemiology">svcv4.record:USH2A-usher-syndrome.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV000840528.4">clinvar.submission:SCV000840528.4/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_206933.3">NM_206933.3</a></td>
<td><a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-38085">clinvar.trait:38085</a></td>
<td><a href="#r-clinvar.submission-SCV000840528.4">clinvar.submission:SCV000840528.4/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-16789">clinvar.trait:16789</a></td>
<td><a href="#r-clinvar.submission-SCV000065359.6">clinvar.submission:SCV000065359.6/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: congenital bilateral sensorineural hearing loss and retinitis pigmentosa, tested on a large hearing loss panel, homozygous for the VBC. reportedIn is LMM's ClinVar record for the VBC, inferred from the Hearing Loss VCEP's summary. The record holds facts only; phenotype specificity, testing extent and the second allele's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, consanguinity or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: as proband 1, with the VBC confirmed in trans with c.1000C\>G p.Arg334Gly, a VUS. The record holds facts only; phenotype specificity, testing extent and the second allele's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, consanguinity or relatives.

Proband 3: as proband 1, with the VBC confirmed in trans with c.11241C\>A p.Tyr3747Ter, a pLoF the VCEP classifies P. The record holds facts only; phenotype specificity, testing extent and the second allele's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, consanguinity or relatives.

The gnomAD SV result: 10 alleles in 126,058, 9 of them in the African/African American group (9 in 33,808), no homozygotes. Its focus is the SV's own CopyNumberChange; POP_FRQ's item says why it is taken as the VBC. Counts from the gnomAD browser API, 2026-11-27.

The DAFT calculator inputs, a gene–disease record every USH2A classification for Usher syndrome can cite. The biallelic DAFT, √(0.0000333 × 0.3 ÷ 0.8) × 0.2 = 0.000707, stays on POP_FRQ's daft data item.

The gnomAD v2.1 co-occurrence counts behind probands 2 and 3's genotype likelihoods: two records, one per pair of consequences. Both are the next most permissive pairing, since gnomAD has no category for an exon deletion. They are gene records, not case ones, so each secondAllele's item points to the row it used.

The diagnostic yield behind LOC_PHE. The PVS tab gives ~60% with no study behind it, so the record has no reportedIn.

The annotation behind variantConsequence: VEP 116 in structural variant mode on the smallest span that fits the PVS tab, a stand-in for the unknown breakpoints. Only the MANE Select transcript is shown.

The transcript facts behind transcriptRelevance: USH2A's four protein-coding transcripts in Ensembl 116. The three full-length models hold both exons, as 63 and 64; isoform a, with 21 exons, holds neither.

ClinGen's dosage curation of USH2A: score 30, a gene for an autosomal recessive phenotype, with Usher syndrome type 2A as its disease. It is behind CDS_PRD_EXON_REL's Established LoF mechanism, with the PVS tab's statement.

The Hearing Loss VCEP's classification of c.11241C\>A p.Tyr3747Ter, proband 3's second allele: Pathogenic, expert panel (3 stars), as ClinVar-GKM 1.2 has it. Its PM3_Supporting likely rests on the VBC; without it, PVS1 and PM2_Supporting give LP, which is what secondAllele records.

LMM's classification of c.1000C\>G p.Arg334Gly, proband 2's second allele: Uncertain significance, one star, for "not specified", with no mode of inheritance. It is the source for the PVS tab's "suspicious VUS"; other labs call the variant LP or P.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[USH2A gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | the classification for USH2A and Usher syndrome; not looked up |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +5.0 | Likely pathogenic, +9.0 |
| [CLN_AFF](#l-CLN) | +3.0 for three biallelic probands, SPECIFIC, as one item | +5.0: one item per proband in its Table 2 column. Proband 1 homozygous +1.0 (CLN_AFF_BIAL_THOR_HOM); proband 2 in trans with a VUS +1.0 (CLN_AFF_BIAL_UNCM_CTV, likelihood 0.00015); proband 3 in trans with a P/LP +3.0 (CLN_AFF_BIAL_RARE_CTP, likelihood 0.00003) |
| LOC_PHE, LOC_SEG | Noted as applicable (~60%), not encoded | +2.0 for the 51-67% band, applied once; LOC_SEG ND |
| [CDS](#l-CDS) | +2.0 as CDS_PRD, the line shape of an in-frame indel | +2.0: CDS_PRD_INIT +2.0 on SM 13's violet path (more than 10% of the protein removed) × exon relevance 1.0; CDS_FXN and CDS_INF ND |
| [POP_FRQ](#l-POP) | 0, biallelic threshold | 0.0: the gnomAD SV covering both exons, FAF 0.000139 (the PVS tab's), about 0.2 times the biallelic DAFT of 0.000707 |
| VBC | A placeholder Allele with the CAID as its id | ClinVar-GKM's CategoricalVariant clinvar:177859, with a CopyNumberChange member |
| Probands 2 and 3 | Summarized on the line only | Their own case records, with second alleles |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: CDS_PRD_INIT +2.0 (SM 13 Figure 8), CDS_PRD_EXON_REL × 1.0 (SM 18), the three CLN_AFF items (SM 4 Table 2), the co-occurrence categories behind them, LOC_PHE +2.0 for the 51-67% band (SM 5 Figure 1) and the biallelic DAFT (SM 3).
- Representing the VBC (new).\*\* ClinVar-GKM 1.2 has the VBC as clinvar:177859, a CategoricalVariant with a DefiningLocationConstraint (a location whose outer ends are open: start ≤ 215,670,971, end ≥ 215,675,616) and a CopyChangeConstraint (loss), and one member, the CopyNumberChange ga4gh:CX.tM09M3mPwQpD4pK1oERDoB5cLDUqVG9W. The page uses them as given, with the CategoricalVariant as the proposition's subject; the constraint points to its member's location rather than repeating it. ClinVar-GKM's constraint carries a liftover_to relation and an is_within match, kept as given though neither reads naturally for a defining location. Is the CategoricalVariant the right subject, or should it be the CopyNumberChange? VariantPathogenicityProposition 1.1.0 allows a CategoricalVariant but not a CopyNumberChange (not a MolecularVariation).
- The CAID.\*\* The PVS tab gives CA3246685756. In the ClinGen Allele Registry that is a precise 4,645 bp deletion, NC_000001.11:g.215670974_215675618del (c.12295_14133del), exactly the two exons and intron 63 with no intronic flank. That is one possible member of the VBC, not the VBC, so it is left out of the bundle; ClinVar-GKM does not map it to clinvar:177859 either. Should the CAID be kept as a related mapping?
- gnomAD SV and POP_FRQ (new).\*\* gnomAD's SV DEL_CHR1_311284BE deletes chr1:215,669,294-215,676,587: both exons, with its ends 1.7 kb into intron 64 and 1.0 kb into intron 62. It is called by read depth alone, so its own ends are approximate. It fits the PVS tab's assumed extent, so the page counts it as the VBC: AC 10 in 126,058, 9 of them African (9 in 33,808). It spans more than the smallest deletion that fits, but no more exons, and the VBC's own ends are unknown, so a longer intronic span is no reason to set it aside. The FAF, 0.0001388, is the PVS tab's (inverse allele frequency); gnomAD gives none for SVs. Against the biallelic DAFT of 0.000707 it is 0.2 times, so POP_FRQ 0.0. If the SV were judged a different event, the SV dataset still measured the site, so the VBC would be absent, also 0.0 (the absent-variant rule). No class change either way. SM 3 lists complex SVs as possibly not robust in population data; a simple deletion called by depth seems fine. The gnomAD record's focus is typed Allele in VA-Spec 1.1.0; here it points to a CopyNumberChange, which validates only because a pointer is accepted. That needs a VA-Spec change.
- The gnomAD SV's VRS id.\*\* gnomAD has no VRS record, so the CopyNumberChange id is computed on this page from gnomAD's POS and END, treating POS as the padding base (length 7,294). The digest method is checked against ClinVar-GKM's CopyNumberChange for the VBC. Should an imprecise read-depth call carry open or ranged ends instead?
- CDS_PRD_INIT +2.0 (SM 13 Figure 8).\*\* The violet path covers a subgenic deletion that keeps the first coding exon and is not predicted to cause NMD, including one that keeps the frame. Exon 63 starts at codon 4099 and exon 64 ends at codon 4711, so the frame is kept. Reading the table from the top, the first row that applies is "more than 10% of the protein": +2.0. The PVS tab says 612 residues (11.7%); 4099 to 4711 is 613 residues (11.8%), 1,839 bp of coding sequence. Same row either way.
- Critical domain.\*\* The PVS tab says the region encodes no known critical domain, and the page records that. UniProt (O75445) puts fibronectin type III repeats 27 to 31 wholly inside the deletion and parts of 26 and 32, 7 of the protein's 35 repeats. SM 7's bar for a critical domain is experimental evidence, which this page did not look for. If the repeats were part of a critical domain implicated in the mechanism: +4.0, total +11.0 (P); an entire critical domain: +6.0, total +13.0 (P). The Hearing Loss VCEP applied PVS1_Strong to the VBC for "truncation of a functionally important region".
- Exon relevance All (affects PAH, ATM).\*\* Three Ensembl 116 models hold both exons: MANE (ENST00000307340), ENST00000674083 (73 exons) and ENST00001141832. The fourth, ENST00000366942, is isoform a: 21 exons, 1,546 residues, ending before MANE exon 22. SM 18 lets an analyst set aside a transcript missing many exons as not functionally equivalent, so the tier is All (× 1.0). Isoform a is widely expressed, and variants in its exons cause Usher syndrome, but the long isoform is the one in retina and cochlea. If isoform a counts, the tier is Most: CDS_PRD × 0.5 = +1.0, and SM 4 Table 2's points halve (CLN_AFF +2.5), total +5.5, VUS-High. This is the call on the page that most changes the class.
- Mechanism Established.\*\* The PVS tab says LoF is established, ClinGen's dosage score is 30 (autosomal recessive) and the VCEP applies PVS1. No GenCC mechanism curation was looked up. Likely would give CDS_PRD +1.0, total +8.0 (LP).
- CDS_INF ND.\*\* SM 13's violet path counts P/LP variants that remove a similar region. Exon 63 (1,517 bp) and exon 64 (322 bp) each shift the frame alone, so only a deletion of both together removes the same in-frame region; ClinVar-GKM has none other than the VBC. The Hearing Loss VCEP's c.12295-3T\>A (P, 3 stars) at exon 63's acceptor causes out-of-frame skipping of exon 63, an NMD consequence, not a similar region; it is not counted. Counted at P it would give +2.0, total +11.0 (P). The VCEP's missense LP/P variants in exons 63 and 64 (p.Arg4192Cys, p.His4603Pro, p.Asn4292Asp) alter one residue each and are not counted either. Should examined but ineligible variants be recorded, as asked on LDLR, FBN1 and PAH?
- Testing row (affects PAH).\*\* All three probands were tested on a large hearing loss panel. This page reads that as all relevant genes tested (coversAllGenesRelevantToMde TRUE), takes a congenital dual sensory phenotype as making a non-genetic cause unlikely, and takes the PVS tab's silence on other variants as none found. That gives the thorough rows. PAH, whose tab named no testing, was scored on the incomplete-testing row. If the incomplete row applied here: homozygous +0.5, VUS +0.5, P/LP +1.0, CLN_AFF +2.0, total +6.0, still LP, at the threshold.
- Co-occurrence category for an exon deletion (new).\*\* gnomAD's co-occurrence table has no category for an exon deletion. SM 4 says to use the next most permissive combination when the exact one is missing. This page reads the VBC as moderate missense or worse, the tier whose weight matches its +2.0 prediction. Proband 3 (pLoF + moderate missense or worse): 0 in trans, 4 unphased, 0.0000318, the 0.0001-or-less row, +3.0. Read as pLoF (pLoF + pLoF: 2 unphased, 0.0000159), the same. Read as plain missense or worse (pLoF + missense or worse: 14 unphased, 0.000111): the next row, +2.0, total +8.0 (LP). Proband 2's VUS has REVEL 0.316, below gnomAD's tiers, so its row is moderate missense or worse + missense or worse: 19 unphased, 0.000151, the \>0.0001 row, +1.0; read as pLoF + missense or worse, 0.000111, the same.
- Proband 2's second allele (new).\*\* Inferred as c.1000C\>G p.Arg334Gly: the Hearing Loss VCEP's PM3 for the VBC names it as the second allele in one proband, and LMM's VUS record (SCV000065359.6, one star, "uncertain, favor pathogenic") matches the PVS tab's "suspicious VUS". ClinVar is in conflict for it: five labs call it LP or P (one star each) and three VUS; no VCEP has classified it. The page records the PVS tab's VUS. Read as LP, proband 2 moves to confirmed in trans with P/LP; at a likelihood of 0.000151 that is +2.0, total +10.0, Pathogenic. SM 4 sets no review-status bar for the second allele.
- Proband 3's second allele and circularity (affects PAH, LDLR).\*\* Inferred as c.11241C\>A p.Tyr3747Ter, which the VCEP names. The VCEP classifies it P (SCV000840528.4, 3 stars) from PVS1, PM2_Supporting and PM3_Supporting. Its PM3_Supporting cites one LMM patient "in trans with a suspected pathogenic variant", and LMM's record for the VBC describes the VBC found with p.Tyr3747Ter, so it likely leans on the VBC. Without it, PVS1 and PM2_Supporting give LP, so the column is the same. secondAllele records LP with circularityChecked true, as PAH did.
- Case citations and phenotypes.\*\* The PVS tab cites no case reports. The VCEP's PM3 summary for the VBC names a homozygote and two compound heterozygotes (with p.Arg334Gly and p.Tyr3747Ter), all from LMM's internal data, so each case's reportedIn is LMM's ClinVar record for the VBC. Those summaries give the phenotypes as Usher syndrome, hearing loss with light sensitivity, and hearing loss; the PVS tab stipulates congenital bilateral hearing loss with retinitis pigmentosa for all three, and the case records follow the tab. The VCEP itself classifies the VBC LP (SCV000840526.5), which this page agrees with and does not cite, as it is the VBC's own classification.
- Homozygous proband.\*\* SM 4 gives a homozygote less weight because of consanguinity or identity by descent. The PVS tab says nothing on consanguinity. The thorough rows both give +1.0, so the likelihood does not matter. A homozygous deletion could also be a hemizygous one over a larger deletion; "confirmed homozygous" is taken as stated.
- LOC_PHE once, not per proband (affects PAH, ATM).\*\* The PVS tab repeats ~60% for each proband. SM 5 takes the yield from whichever proband is best described clinically, and all three share one, so it is applied once: +2.0 for 51-67%. SM 5's note that a compound heterozygote's yield goes to both variants is about the two variants in one proband, not about adding probands. Summed over three probands it would be +6.0, capped at LOC +4.0, total +11.0, Pathogenic. PAH and ATM applied it once too.
- Biallelic DAFT.\*\* √(0.0000333 × 0.3 ÷ 0.8) × 0.2 = 0.000707, so 1.5 × DAFT is 0.00106. SM 3 Table 2's binned AR value at 1/50,000 and 80% is 0.005; between bins, the calculator's lower value is used.
- POP_HMZ not run.\*\* gnomAD SVs has no homozygotes, as on PAH.
- Transcript version.\*\* The PVS tab and ClinVar name NM_206933.3; MANE Select is NM_206933.4. VEP on .4 gives the same coding range, c.12295 to c.14133. The transcript concept keeps the PVS tab's .3; transcriptStatus says MANE Select for the matching .4.
- VEP record.\*\* The breakpoints are unknown, so VEP was run in structural variant mode on the smallest deletion that fits the PVS tab (one intronic base each side of the exons). Its variant is the VBC, but the input is a stand-in span. Is a stand-in acceptable, or should the annotation be left out?
- New fields to ratify.\*\* alleleFrequency.fafMethod and svMatchBasis; proteinConsequencePrediction.assumedExtent, breakpointsKnown and initialPointsRow; variantConsequence.wholeGene and nmdPredicted. No new sub-codes: CLN_AFF_BIAL_THOR_HOM, UNCM_CTV and RARE_CTP are in the registry. CDS_PRD_INIT is the leaf name, as on FOXG1 and RUNX1; the registry's nearest is CDS_PRD_INIT_PROT_IMP.
- Penetrance qualifier.\*\* 0.80 is entered as Typified by high penetrance (HP:4000158), as for PAH and LDLR.
- sumed, not stated in the sources: the HPO codes; that the gnomAD SV is the VBC; that a large hearing loss panel covers every gene relevant to Usher syndrome; that a non-genetic cause is unlikely and no other variant was found; that the probands and second alleles are those the Hearing Loss VCEP cites from LMM; the co-occurrence categories for the VBC; phase confidence HIGH for "confirmed in trans"; the gnomAD SV dataset version, 4.1. Looked up: gnomAD SV counts (gnomAD API, gnomad_sv_r4); gnomAD v2.1 co-occurrence counts (gnomAD API, gene query); the VBC's CategoricalVariant and CopyNumberChange, the second alleles, the Hearing Loss VCEP and LMM SCVs (ClinVar-GKM 1.2, release 2026-11-22); VEP, REVEL for c.1000C\>G and transcripts (Ensembl 116); the CAID (ClinGen Allele Registry); UniProt domains; ClinGen dosage; HPO labels (OLS4). Left as placeholders: the gene-disease validity record, the specification document. Not in the sources, so left out: sex, ages, consanguinity, relatives, whether a non-genetic cause was excluded.
