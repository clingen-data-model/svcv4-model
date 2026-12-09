# V16 DYSF c.5626G>A

Pathogenic at +10.25: HOD +6.25 (POP 0.0, CLN +2.25, LOC +4.0) and PFD +4.0 (MIS). There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. This is the first page that scores MIS_FXN: a membrane localization assay with 3 pathogenic and 9 benign controls, +2.0 from SM 20's lookup table. The total sits just above the Pathogenic line, so two of the judgement calls below change the class. The PVS tab's same-codon LP variant scores 0.0: its Grantham distance is larger than the VBC's. The open questions say where DYSF bears on earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| DYSF NM_001130987.2:c.5626G\>A (p.Asp1876Asn) | autosomal recessive limb-girdle muscular dystrophy (MONDO:0015152), AR | PVS v16 tab; scores worked from SM 3–6, 18–20 (November 2026 review version) | PVS-V16-DYSF |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the informative variant was classified for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:3097](#r-HGNC-3097) or [\#/evidence/svcv4.record:DYSF-ar-lgmd.epidemiology](#r-svcv4.record-DYSF-ar-lgmd.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +10.25 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +6.25 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +2.25 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +2.25 points |  |
| [CLN_AFF_BIAL_INCP_CTP](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +1.0 points | affectedCaseObservation |
| [CLN_AFF_BIAL_INCP_ATP](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.75 points | affectedCaseObservation |
| [CLN_AFF_BIAL_INCP_HOM](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.5 points | affectedCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +4.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | +4.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | +4.0 points |  |
| [LOC_SEG_AR_AFF_BIAL](#l-LOC) | [LOC_SEG](#l-LOC) | count_times_points | +6.0 points | segregationObservation ×3 |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +4.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | +4.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +4.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | +2.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | +2.0 points | inSilicoPrediction |
| [MIS_PRD_EXON_REL](#l-MIS) | [MIS_PRD](#l-MIS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [MIS_FXN](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | classify_and_combine | +2.0 points | functionalAssayResult |
| [MIS_INF](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | 0.0 points |  |
| [MIS_INF_OTHER](#l-MIS) | [MIS_INF](#l-MIS) | count_times_points | 0.0 points | informativeVariant |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | -1.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | -1.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | -1.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | -1.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | -1.0 points | proteinConsequencePrediction, splicePrediction ×2 |
| [SPL_PRD_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | not applicable |  |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | no data |  |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | not applicable |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +2.25 and LOC +4.0, for +6.25. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the group maximum FAF, 2.98e−5 (East Asian), is about 0.11 × the biallelic DAFT of 2.74e−4. POP_HMZ is NA: SM 3 counts homozygotes for an AR MDE only when penetrance is near 100%, and the PVS tab gives 0.85; gnomAD has none anyway.

### CLN: Clinical observations {#l-CLN}

Autosomal recessive, so all three probands go to SM 4 Table 2. The PVS tab does not say all relevant genes were tested, so each takes the incomplete-testing row: proband 1, confirmed in trans with a P LoF variant, +1.0; proband 2, assumed in trans, +0.75; proband 3, homozygous, +0.5. CLN_AFF +2.25. The three affected siblings are scored under LOC_SEG, not here.

### LOC: Locus data {#l-LOC}

LOC_PHE +4.0: the PVS tab puts progressive limb-girdle weakness with reduced or mislocalized dysferlin in the \>82% band. LOC_SEG +4.0: proband 3's three affected siblings are homozygous, +2.0 each, capped at +4.0. LOC is capped at +4.0.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD is initial +2.0 (REVEL 0.819, band 0.773 to 0.879) × exon multiplier 1.0. MIS_FXN +2.0: the membrane-localization assay had 3 pathogenic and 9 benign controls, and SM 20 Table 1 gives +2.0 for that. MIS_PRD_FXN holds +4.0. MIS_INF 0.0: p.Asp1876His is LP, but its Grantham distance (81) is above the VBC's (23), so it meets none of the four scoring rows. +4.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.083) and Pangolin predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA and SPL_INF are ND. SPL_FXN is NA: the assay expresses dysferlin from a construct and cannot show splicing. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA222190, is not used as the Allele's id. The informative variant, c.5626G\>C p.Asp1876His, is a ClinVar CategoricalVariant with its member Allele. The second alleles are not named in the PVS tab, so they are placeholders, not variants.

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
<td><a href="#r-ga4gh-VA.su3jmHQcxvvhVO4Nv5Mq94FHInePinUI"><span class="cut" title="ga4gh:VA.su3jmHQcxvvhVO4Nv5Mq94FHInePinUI">ga4gh:VA.su3jmHQcxv…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V16-DYSF.gnomad">svcv4.record:PVS-V16-DYSF.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.gnomad">svcv4.record:PVS-V16-DYSF.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.vep">svcv4.record:PVS-V16-DYSF.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.revel">svcv4.record:PVS-V16-DYSF.revel/focus</a><br />
<a href="#r-svcv4.record-DYSF.transcripts">svcv4.record:DYSF.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.membrane-localization">svcv4.record:PVS-V16-DYSF.membrane-localization/focus</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.spliceai">svcv4.record:PVS-V16-DYSF.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.pangolin">svcv4.record:PVS-V16-DYSF.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-2885593">clinvar:2885593</a></td>
<td><a href="#r-clinvar.submission-SCV004511316.3">clinvar.submission:SCV004511316.3/proposition/subject</a><br />
<a href="#l-MIS">MIS_INF_OTHER › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.Sf4KjgukYtrt5LlG5OEze7M-_-_3OT-8"><span class="cut" title="ga4gh:VA.Sf4KjgukYtrt5LlG5OEze7M-_-_3OT-8">ga4gh:VA.Sf4KjgukYt…</span></a></td>
<td><a href="#r-clinvar-2885593">clinvar:2885593/constraints/0/allele</a><br />
<a href="#r-clinvar-2885593">clinvar:2885593/members/0</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.spliceai-c5626GC">svcv4.record:PVS-V16-DYSF.spliceai-c5626GC/focus</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Neuromuscular disease caused by qualitative or quantitative defects of dysferlin (clinvar.trait:9484, MedGen C2931687), the condition Labcorp classified the informative variant for. ClinVar relates it to dysferlinopathy (MONDO:0016145), not to the MDE. For the gene, ClinVar-GKM codes ncbigene:8291, an exactMatch of HGNC:3097, so the Labcorp Statement points to the HGNC concept.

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
<td><a href="#r-HGNC-3097">HGNC:3097</a></td>
<td><a href="#r-svcv4.record-DYSF-ar-lgmd.epidemiology">svcv4.record:DYSF-ar-lgmd.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-DYSF.gnomad-cooccurrence">svcv4.record:DYSF.gnomad-cooccurrence/value/gene</a><br />
<a href="#r-svcv4.record-DYSF-ar-lgmd.diagnostic-yield">svcv4.record:DYSF-ar-lgmd.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.vep">svcv4.record:PVS-V16-DYSF.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.vep">svcv4.record:PVS-V16-DYSF.vep/value/transcriptConsequences/1/gene</a><br />
<a href="#r-svcv4.record-DYSF.transcripts">svcv4.record:DYSF.transcripts/value/gene</a><br />
<a href="#r-clinvar.submission-SCV004511316.3">clinvar.submission:SCV004511316.3/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0015152">MONDO:0015152</a></td>
<td><a href="#r-svcv4.record-PVS-V16-DYSF.proband-3">svcv4.record:PVS-V16-DYSF.proband-3/members/0/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.proband-3">svcv4.record:PVS-V16-DYSF.proband-3/members/1/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.proband-3">svcv4.record:PVS-V16-DYSF.proband-3/members/2/clinicalDiagnosis</a><br />
<a href="#r-svcv4.record-DYSF-ar-lgmd.epidemiology">svcv4.record:DYSF-ar-lgmd.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-DYSF-ar-lgmd.diagnostic-yield">svcv4.record:DYSF-ar-lgmd.diagnostic-yield/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000007">HP:0000007</a></td>
<td><a href="#r-svcv4.record-DYSF-ar-lgmd.epidemiology">svcv4.record:DYSF-ar-lgmd.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_001130987.2">NM_001130987.2</a></td>
<td><a href="#r-svcv4.record-PVS-V16-DYSF.vep">svcv4.record:PVS-V16-DYSF.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.revel">svcv4.record:PVS-V16-DYSF.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-DYSF.transcripts">svcv4.record:DYSF.transcripts/value/transcripts/6/refseq</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.spliceai">svcv4.record:PVS-V16-DYSF.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.pangolin">svcv4.record:PVS-V16-DYSF.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V16-DYSF.spliceai-c5626GC">svcv4.record:PVS-V16-DYSF.spliceai-c5626GC/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-9484">clinvar.trait:9484</a></td>
<td><a href="#r-clinvar.submission-SCV004511316.3">clinvar.submission:SCV004511316.3/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: progressive limb-girdle weakness with absent dysferlin in skeletal muscle, and the VBC confirmed in trans with a P LoF variant in DYSF that the PVS tab does not name. reportedIn cites PMID 18853459, inferred from the LGMD VCEP's summary of the VBC. The record holds facts only; phenotype specificity, testing extent and the second allele's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or gene coverage, does not name the second allele, and does not say whether another variant was found.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

Proband 2: as proband 1, with the VBC assumed, not confirmed, in trans with a P LoF variant. phaseEvidence records that the phase was assumed. No citation is inferred: the LGMD VCEP's patient in unknown phase has a missense second allele, not a LoF. The record holds facts only; phenotype specificity, testing extent and the second allele's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or gene coverage, does not name the second allele, and does not say whether another variant was found.

Proband 3 (the PVS tab's second "Proband 1"): the same phenotype, homozygous for the VBC, with no familial consanguinity reported. The three members are affected siblings, each homozygous; each segregationObservation points to one. reportedIn cites PMID 11257469, inferred from the LGMD VCEP's summary. The record holds facts only; phenotype specificity, testing extent and the second allele's classification are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or gene coverage, does not name the second allele, and does not say whether another variant was found.

The gnomAD v4.1 result: 17 alleles in 1,608,280 (16 in the exomes, 1 in the genomes), none homozygous. The East Asian group, 4 in 44,814, sets the group maximum FAF (95%), 2.98e−5. Counts from the gnomAD browser API, 2026-11-27.

The DAFT calculator inputs, a gene–disease record every DYSF classification can cite. The biallelic DAFT, √(1/50,000 × 0.5 ÷ 0.85) × 0.08 = 2.74e−4, stays on POP_FRQ's daft data item.

The gnomAD v2.1 co-occurrence counts behind the two compound heterozygous probands' genotype likelihood. Both read the pLoF + moderate missense row: 0 in trans and 1 unphased in 125,748, a likelihood of 7.95e−6. It is a gene record, not a case one, so each secondAllele's item points to its row.

The diagnostic yield behind LOC_PHE. The PVS tab gives the band and the phenotype that earns it, with no study behind it, so the record has no reportedIn.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service. It shows the MANE Select transcript, which the PVS tab uses, and the MANE Plus Clinical transcript, whose numbering (p.Asp1837Asn) the literature uses.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The transcript facts behind transcriptRelevance: DYSF's 20 protein-coding transcripts in Ensembl 116. The 18 that span the VBC all hold it, in the exon matching MANE exon 50 (numbered 20 to 50 by model); the other 2 are partial models that end before it.

The functional assay behind MIS_FXN: dysferlin with the VBC's change did not reach the membrane of HEK293T cells. ExperimentalVariantFunctionalImpactStudyResult is a VA-Spec 1.1.0 class; this is the first page to use it. The result is qualitative, so it sits in ancillaryResults, and the LGMD VCEP's control counts sit in qualityMeasures.

The SpliceAI deltas behind SPL_PRD_INIT, all below 0.1.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Labcorp's classification of c.5626G\>C p.Asp1876His, Likely pathogenic, one star, as ClinVar-GKM 1.2 has it, for dysferlinopathy. It is the classification the PVS tab points to. Its summary cites other pathogenic variants at this residue, which include the VBC, so it is not free of circularity. No ClinGen VCEP has classified this variant.

SpliceAI for c.5626G\>C: acceptor loss 0.174, in the uncertain range, so it is not settled that the variant acts through its amino acid change.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[DYSF gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive (ClinGen Muscular Dystrophies and Myopathies GCEP, 2024-11-14) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Pathogenic (illustrative), +8.0, which is in the LP range | Pathogenic, +10.25 |
| [CLN_AFF](#l-CLN) | +2.0 for one homozygous proband, SPECIFIC, thorough testing | +2.25 for three probands, CONSISTENT, incomplete testing: CLN_AFF_BIAL_INCP_CTP +1.0, CLN_AFF_BIAL_INCP_ATP +0.75, CLN_AFF_BIAL_INCP_HOM +0.5 |
| LOC_PHE, LOC_SEG | LOC_SEG noted as applicable, not encoded | LOC_PHE +4.0 (\>82%); LOC_SEG +4.0 (3 homozygous affected siblings, +6.0 before the cap); LOC capped at +4.0 |
| Functional assay | FNC +2.0 on its own line | MIS_FXN +2.0 inside MIS, with the assay as an ExperimentalVariantFunctionalImpactStudyResult |
| [MIS](#l-MIS) | REVEL 0.819 and the same-codon LP noted, not scored | +4.0: MIS_PRD +2.0 (REVEL 0.819, × 1.0), MIS_FXN +2.0, MIS_INF 0.0 (p.Asp1876His, Grantham 81 against the VBC's 23) |
| [SPL](#l-SPL) | Not scored | −1.0 (SpliceAI 0.083, violet path), scored and not kept |
| [POP_FRQ](#l-POP) | 0, biallelic threshold | 0.0: group maximum FAF 2.98e−5 against a biallelic DAFT of 2.74e−4; POP_HMZ NA |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: MIS_FXN +2.0 (SM 20 Table 1), the three biallelic CLN_AFF cells (SM 4 Table 2), LOC_SEG_AR_AFF_BIAL +2.0 per sibling (SM 5), MIS_INF_OTHER 0.0 (SM 6 Figure 4), MIS_PRD_INIT_INSILICO +2.0 (SM 6 Figure 2), the biallelic DAFT (SM 3) and SPL_PRD_INIT −1.0 (SM 6 violet path).
- The class rests on two calls.\*\* At +10.25 the page is 0.25 above the Pathogenic line. Scoring proband 2 as unknown phase (0.0) gives +9.5, LP. Setting MIS_FXN aside gives +8.25, LP. Scoring all three probands as thoroughly tested gives +13.5, Pathogenic.
- MIS_FXN +2.0 (new).\*\* SM 20 Table 1 gives +2.0 at 3 pathogenic and 9 benign controls, as the PVS tab says. The assay passes SM 6 Figure 3's two checks: loss of membrane localization is loss of function, the MDE's established mechanism, and a protein assay can measure an amino acid change. Table 1 assumes no false positives or negatives. The PVS tab calls the controls validated but does not say none was miscalled, so functionalAssayResult leaves falseCalls out. Is "validated" enough to use Table 1? If not, MIS_FXN would need an OddsPath from the paper (total +8.25, LP if 0.0).
- functionalAssayResult fields.\*\* The item uses assayType, result, controls, calibratedStrength, calibrationSource, fidelityToMechanism and contributing, and adds measuresVbcConsequence (proposed in the register for SM 20's third step). calibrationSource is a placeholder: the PVS tab cites the LGMD VCEP's review but not where it is published. Should the source be the VCEP specification, or SM 20 Table 1 itself?
- The functional record (new).\*\* VA-Spec 1.1.0 has ExperimentalVariantFunctionalImpactStudyResult, so the assay is one. Its only result field is functionalImpactScore, a number; the paper's result here is qualitative, so the record leaves it out and puts the result in ancillaryResults and the control counts in qualityMeasures. Is that the right split?
- Variant numbering.\*\* The paper, the 2001 family report and the LGMD VCEP name the change p.Asp1837Asn, on NM_003494.4 (c.5509G\>A, MANE Plus Clinical, exon 49 of 55). The PVS tab uses NM_001130987.2 (MANE Select, exon 50 of 56), which has 39 more codons upstream. VEP 116 maps both to NC_000002.12:g.71669191G\>A, so they are the same variant. The 2001 paper also gives an older cDNA number, nt 5882. The VEP record shows both transcripts.
- SPL_FXN NA.\*\* The assay expresses dysferlin from a construct, so it cannot show a splice effect. The page codes SPL_FXN NA, as SM 24 does for the MSH2 MAVE assay; PAH, with no assay, coded it ND. Both give 0.
- MIS_INF 0.0 for p.Asp1876His.\*\* SM 6's second row counts a distinct amino acid for pathogenicity only if its Grantham distance is no more than the VBC's. Asp to His is 81, Asp to Asn is 23, so it does not count, and it is not benign, so it falls in Figure 4's fifth row, 0.0. The PVS tab gives both distances, which reads as an exercise in that rule. It also fails on other grounds: Labcorp's LP is one star (SM 19 asks for three); its summary leans on other pathogenic variants at this residue, which is the VBC; it is classified for dysferlinopathy (MedGen C2931687), not the MDE; and its SpliceAI acceptor loss, 0.174, is uncertain. Counted as an LP distinct amino acid it would add +1.0 (total +11.25, still Pathogenic). MIS_INF_OTHER is a made-up count line, as in the Evidence Code Mapping tab. Should MIS_INF be 0.0 with the variant shown, or ND because it fails SM 19?
- circularityAvoided (new field).\*\* informativeVariant has circularityChecked but no field for the result. This item adds circularityAvoided false. PAH and NF1 used circularityChecked alone. Keep the new field (affects PAH, NF1)?
- Other codon 1876 variants.\*\* c.5628C\>A p.Asp1876Glu is LP from two labs (one star each); Asp to Glu is 45, above the VBC's 23, so it would also land in the fifth row. It is not on the tree, as the PVS tab does not name it. Should examined but ineligible variants be recorded, as asked on LDLR, PAH and ADA?
- The VBC's own VCEP classification.\*\* The LGMD VCEP classified the VBC Pathogenic (SCV007101693.1, expert panel, 2025): PM3_Strong, PP4_Strong, PP1, PS3_Moderate and PP3 (its closing list repeats PP1 and leaves out PP3). It is a classification of the VBC itself, so it is left out of the bundle. The PVS tab's probands, siblings, phenotype and assay all match its summary.
- Which Table 2 row (affects PAH, ADA).\*\* The PVS tab does not say all relevant genes were tested or that no other variant was found, so all three probands take the incomplete row: +1.0, +0.75 and +0.5 (CLN_AFF +2.25). With thorough testing, the co-occurrence likelihood for pLoF + moderate missense is 1 in 125,748 (below 0.0001), giving +3.0, +1.5 and +1.0 (CLN_AFF +5.5, total +13.5). PAH also took the incomplete row; ADA took the thorough one.
- Proband 2, assumed in trans.\*\* The PVS tab says assumed in trans, and the page scores it so (+0.75). SM 4 allows that only if neither variant has been seen in cis and both have been found in trans with other P/LP variants in other probands. The VBC has (proband 1), but the PVS tab does not name proband 2's variant, so this cannot be checked. Scored as unknown phase, Table 2's last column, it is 0.0 (total +9.5, LP). The LGMD VCEP's summary has one patient in unknown phase with c.6124C\>T p.Arg2042Cys (NM_003494.4), a missense, not a LoF; the page does not take that patient to be proband 2. Which reading should hold?
- Second alleles not named.\*\* Neither in-trans variant is named, so secondAllele.variant is a placeholder and circularityChecked is false. For proband 1 the LGMD VCEP names c.855+1del (NM_003494.4, PMID 18853459), which is not in ClinVar-GKM 1.2. The page takes proband 1 to be that patient for reportedIn only.
- Phase confidence for an assumed phase.\*\* The case model's enum is HIGH, MED or LOW. The page records proband 2 as LOW, with phaseEvidence "assumed" in the case record. Should the enum gain an assumed value, as the Evidence Code Mapping tab's ATP sample suggests?
- The homozygous proband.\*\* Proband 3 takes CLN_AFF_BIAL_INCP_HOM, +0.5, with no secondAllele, as on ADA. The PVS tab says no familial consanguinity was reported; the case record adds consanguinityReported FALSE, a new field. SM 4 already builds a lower weight for homozygotes, so the page adds nothing for it.
- The proband labels.\*\* The PVS tab labels the homozygous proband "Proband 1" a second time. The page numbers it proband 3.
- Case citations.\*\* Proband 1 cites PMID 18853459 and proband 3 PMID 11257469, both inferred from the LGMD VCEP's summary. The 2001 paper reports a homozygous change at codon 1837 in two Japanese families, with LGMD2B in one. The PVS tab cites no case reports. This follows PAH and ADA.
- LOC_SEG for three homozygous siblings (new).\*\* SM 5 gives +2.0 for each affected sibling who carries the biallelic genotype, so +6.0, capped at +4.0. LOC_PHE is already +4.0, so LOC stays at its +4.0 cap and LOC_SEG adds nothing to the total. SM 5 also says that for an AR phenotype with locus homogeneity, segregation cannot raise the locus further, and its sibling example assumes both parents are heterozygous; the PVS tab gives no parental genotypes. With LOC_SEG ND the total is the same. The LGMD VCEP's summary describes three affected family members in all; the PVS tab says three affected siblings besides the proband, and the page follows the PVS tab.
- LOC_PHE +4.0.\*\* The PVS tab puts progressive limb-girdle weakness with reduced or mislocalized dysferlin in the \>82% band, for all three probands. SM 5 counts patient-tissue protein data here, not under MIS_FXN, so the two do not overlap. One LOC_PHE line serves the locus.
- POP_FRQ 0.0.\*\* gnomAD v4.1 has 17 alleles in 1,608,280, no homozygotes; the group maximum FAF (95%) is 2.98e−5, East Asian (4 in 44,814). The biallelic DAFT is √(1/50,000 × 0.5 ÷ 0.85) × 0.08 = 2.74e−4, so the FAF is about 0.11 × DAFT. The LGMD VCEP quotes 2.31e−4 for the same East Asian count, the upper bound of a 95% interval rather than gnomAD's FAF; that would still be under 1.5 × DAFT.
- POP_HMZ NA (affects PAH, ATM).\*\* SM 3 Table 7 counts homozygotes for an AR MDE only when penetrance is near 100%; the PVS tab gives 0.85. gnomAD has no homozygotes, so ND or 0.0 would give the same total. This follows TRDN and ADA.
- MIS_PRD +2.0.\*\* REVEL 0.819 (the PVS tab and VEP 116 agree) is in the 0.773 to 0.879 band, +2.0. All 18 DYSF protein-coding models that span the VBC hold it (exon 49 or 50 in full-length models); the other 2 are partial models that end before it. Tier All, × 1.0. SM 4 Table 2's 50% reduction does not apply.
- SPL −1.0.\*\* SpliceAI's largest delta is 0.083 and Pangolin's 0.040, so the violet path: SPL_PRD_INIT −1.0, not kept. The PVS tab says no splicing impact is predicted.
- No ClinGen dosage record.\*\* DYSF is not in ClinGen's dosage list. The PVS tab's "LoF is an established mechanism" stands behind fidelityToMechanism with no record; the gene-disease validity record (Definitive, 2024) is still a placeholder.
- Penetrance qualifier.\*\* 0.85 is entered as Typified by high penetrance (HP:4000158), as for PAH and NF1.
- sumed, not stated in the sources: the HPO codes; that the proband 1 and 3 citations are the LGMD VCEP's patients; that the PVS tab's pLoF second alleles and gnomAD's "moderate missense" (REVEL 0.773 to 0.932) set the co-occurrence row; phase confidence HIGH for "confirmed in trans" and LOW for "assumed"; that the assay uses an expressed construct. Looked up: gnomAD v4.1 counts and v2.1 co-occurrence (gnomAD API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP, REVEL and transcripts (Ensembl 116); the VRS Alleles and Labcorp SCV (ClinVar-GKM 1.2, release 2026-11-22); the LGMD VCEP's SCV for the VBC; ClinGen dosage (absent) and gene-disease validity; the PubMed abstracts for PMIDs 35028538, 11257469 and 18853459. Left as placeholders: the second alleles, the assay's calibration source, the gene-disease validity record, the specification document. Not in the sources, so left out: sex, ages, testing method, gene coverage, whether a non-genetic cause was excluded, whether any other variant was found, parental genotypes, the assay's false calls.
