# v4 HNF4A c.421del

Pathogenic at +15.0: HOD +5.0 (POP 0.0, CLN +1.0, LOC +4.0) and PFD +10.0 (NUL, at its +10 cap). Every score is the one SM 24 §1 (November 2026 review version) works out for this pilot variant. The tree below holds only the lines that ran, and each leaf carries its full data items.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| HNF4A NM_175914.5:c.421del (p.Arg141AspfsTer29) | monogenic diabetes (MONDO:0015967), AD | SM 24 §1 (November 2026 review version); PVS v4 tab | PVS-v4-HNF4A |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the VCEP classified for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:5024](#r-HGNC-5024) or [\#/evidence/svcv4.record:HNF4A-monogenic-diabetes.epidemiology](#r-svcv4.record-HNF4A-monogenic-diabetes.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +15.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +5.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +1.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +1.0 points |  |
| [CLN_AFF_MONO_SPEC_EXCL](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +1.0 points | affectedCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | +4.0 points |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | +1.0 points | locusPhenotypeSpecificity |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | +3.0 points |  |
| [LOC_SEG_AD_AFF_HET](#l-LOC) | [LOC_SEG](#l-LOC) | count_times_points | +3.0 points | segregationObservation ×3 |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +10.0 points | variantConsequence |
| [NUL](#l-NUL) | [PFD](#l-PFD) | sum_with_cap | +10.0 points |  |
| [NUL_PRD_FXN](#l-NUL) | [NUL](#l-NUL) | sum_with_cap | +6.0 points |  |
| [NUL_PRD](#l-NUL) | [NUL_PRD_FXN](#l-NUL) | product | +6.0 points |  |
| [NUL_PRD_INIT](#l-NUL) | [NUL_PRD](#l-NUL) | value_by_path | +6.0 points | proteinConsequencePrediction |
| [PRD_MECH_EXON_REL](#l-NUL) | [NUL_PRD](#l-NUL) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [NUL_FXN](#l-NUL) | [NUL_PRD_FXN](#l-NUL) | classify_and_combine | no data |  |
| [NUL_INF](#l-NUL) | [NUL](#l-NUL) | sum_with_cap | +4.0 points |  |
| [NUL_INF_PLP](#l-NUL) | [NUL_INF](#l-NUL) | count_times_points | +4.0 points | informativeVariant ×3 |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +1.0 and LOC +4.0, for +5.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the variant is absent from gnomAD, below the DAFT of 0.00004. A POP_FRQ of 0.0 is what lets CLN_AFF count the proband.

### CLN: Clinical observations {#l-CLN}

CLN_AFF counts the proband once, as a monoallelic case with a specific phenotype and thorough testing: +1.0.

### LOC: Locus data {#l-LOC}

LOC sums to exactly its +4 cap: LOC_PHE +1.0, and LOC_SEG +3.0 for 3 affected heterozygous relatives. Each segregationObservation points to its relative inside the case record. Zygosity is a MappableConcept coded in GENO (heterozygous, GENO:0000135).

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the frameshift to NUL rather than CDS: NMD is predicted and no alternative start rescues it. The NUL line is shown in its own section below.

### NUL: A null VBC: the protein is lost {#l-NUL}

NUL_PRD is the product of its two children, and NUL_FXN has no data. NUL_PRD_FXN +6.0 and NUL_INF +4.0 give +10.0, which is NUL's cap.

## The variants section {#s-the-variants-section}

The VBC and the four VCEP variants, as ClinVar-GKM 1.2 has them (release 2026-11-22). The VBC is a VRS Allele. Each VCEP variant is a ClinVar CategoricalVariant, the subject of the VCEP's proposition, whose defining member is a VRS Allele, also here. The VBC's ClinGen Allele Registry id, CA2573106197, is a closeMatch of its ClinVar variation, so it is not used as the Allele's id.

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
<td><a href="#r-ga4gh-VA.TWaWyHoIzCrKii2RztF4vzFQM1OyUKOR"><span class="cut" title="ga4gh:VA.TWaWyHoIzCrKii2RztF4vzFQM1OyUKOR">ga4gh:VA.TWaWyHoIzC…</span></a></td>
<td><a href="#r-svcv4.record-PVS-v4-HNF4A.gnomad">svcv4.record:PVS-v4-HNF4A.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-v4-HNF4A.vep">svcv4.record:PVS-v4-HNF4A.vep/value/variant</a><br />
<a href="#r-svcv4.record-HNF4A.transcripts">svcv4.record:HNF4A.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-3068531">clinvar:3068531</a></td>
<td><a href="#r-clinvar.submission-SCV004812229.1">clinvar.submission:SCV004812229.1/proposition/subject</a><br />
<a href="#l-NUL">NUL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.PQ0gKd0UuNYY0BlWWK13rGG24veZ_iwR"><span class="cut" title="ga4gh:VA.PQ0gKd0UuNYY0BlWWK13rGG24veZ_iwR">ga4gh:VA.PQ0gKd0UuN…</span></a></td>
<td><a href="#r-clinvar-3068531">clinvar:3068531/constraints/0/allele</a><br />
<a href="#r-clinvar-3068531">clinvar:3068531/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-1457657">clinvar:1457657</a></td>
<td><a href="#r-clinvar.submission-SCV004812231.1">clinvar.submission:SCV004812231.1/proposition/subject</a><br />
<a href="#l-NUL">NUL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.XTwg23GjUpQWsDuJ67Fkh45XF3pvUz6W"><span class="cut" title="ga4gh:VA.XTwg23GjUpQWsDuJ67Fkh45XF3pvUz6W">ga4gh:VA.XTwg23GjUp…</span></a></td>
<td><a href="#r-clinvar-1457657">clinvar:1457657/constraints/0/allele</a><br />
<a href="#r-clinvar-1457657">clinvar:1457657/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-450787">clinvar:450787</a></td>
<td><a href="#r-clinvar.submission-SCV004812234.1">clinvar.submission:SCV004812234.1/proposition/subject</a><br />
<a href="#l-NUL">NUL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.PRf7QtVPBCHlAVko_ehi21D0dPSGyb2R"><span class="cut" title="ga4gh:VA.PRf7QtVPBCHlAVko_ehi21D0dPSGyb2R">ga4gh:VA.PRf7QtVPBC…</span></a></td>
<td><a href="#r-clinvar-450787">clinvar:450787/constraints/0/allele</a><br />
<a href="#r-clinvar-450787">clinvar:450787/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-9211">clinvar:9211</a></td>
<td><a href="#r-clinvar.submission-SCV005050166.1">clinvar.submission:SCV005050166.1/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.OqCQIIOdDHqlmTWzSTXC3beFyhcXFLU8"><span class="cut" title="ga4gh:VA.OqCQIIOdDHqlmTWzSTXC3beFyhcXFLU8">ga4gh:VA.OqCQIIOdDH…</span></a></td>
<td><a href="#r-clinvar-9211">clinvar:9211/constraints/0/allele</a><br />
<a href="#r-clinvar-9211">clinvar:9211/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, and the condition the VCEP classified for. That is ClinVar's Monogenic diabetes (MedGen C3888631), not the MDE: ClinVar maps it to MONDO:0015967 only as a relatedMatch. The VCEP Statements point to it, so a reader sees which condition each variant was classified for (the SM 19 check). For the gene, ClinVar-GKM codes ncbigene:3172, an exactMatch of HGNC:5024, so the VCEP Statements point to the HGNC concept; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-5024">HGNC:5024</a></td>
<td><a href="#r-svcv4.record-HNF4A-monogenic-diabetes.epidemiology">svcv4.record:HNF4A-monogenic-diabetes.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-HNF4A-hyperinsulinemic-hypoglycemia.diagnostic-yield">svcv4.record:HNF4A-hyperinsulinemic-hypoglycemia.diagnostic-yield/value/gene</a><br />
<a href="#r-svcv4.record-PVS-v4-HNF4A.vep">svcv4.record:PVS-v4-HNF4A.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-HNF4A.transcripts">svcv4.record:HNF4A.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-HNF4A.clingen-dosage">svcv4.record:HNF4A.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV004812229.1">clinvar.submission:SCV004812229.1/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV004812231.1">clinvar.submission:SCV004812231.1/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV004812234.1">clinvar.submission:SCV004812234.1/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV005050166.1">clinvar.submission:SCV005050166.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0015967">MONDO:0015967</a></td>
<td><a href="#r-svcv4.record-HNF4A-monogenic-diabetes.epidemiology">svcv4.record:HNF4A-monogenic-diabetes.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-HNF4A-hyperinsulinemic-hypoglycemia.diagnostic-yield">svcv4.record:HNF4A-hyperinsulinemic-hypoglycemia.diagnostic-yield/value/condition</a><br />
<a href="#r-svcv4.record-HNF4A.clingen-dosage">svcv4.record:HNF4A.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-HNF4A-monogenic-diabetes.epidemiology">svcv4.record:HNF4A-monogenic-diabetes.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV004812229.1">clinvar.submission:SCV004812229.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV004812231.1">clinvar.submission:SCV004812231.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV004812234.1">clinvar.submission:SCV004812234.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV005050166.1">clinvar.submission:SCV005050166.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_175914.5">NM_175914.5</a></td>
<td><a href="#r-svcv4.record-PVS-v4-HNF4A.vep">svcv4.record:PVS-v4-HNF4A.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-HNF4A.transcripts">svcv4.record:HNF4A.transcripts/value/transcripts/4/refseq</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-37052">clinvar.trait:37052</a></td>
<td><a href="#r-clinvar.submission-SCV004812229.1">clinvar.submission:SCV004812229.1/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV004812231.1">clinvar.submission:SCV004812231.1/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV004812234.1">clinvar.submission:SCV004812234.1/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV005050166.1">clinvar.submission:SCV005050166.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The proband, the testing and the 3 affected relatives. affectedCaseObservation points to the record; each segregationObservation points to one of its members. The record holds facts only. Judgments made against this VBC and MDE, such as phenotype specificity, testing extent and whether a relative counts as affected, are on the line's data items (affectedCaseObservation, segregationObservation). The sources give no relationships for the relatives, so the record has none and the segregationObservations have no relationship: an attribute left out means the curator did not find or report it. The sources give no sex either, so none is recorded. Zygosity is a MappableConcept coded in GENO.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0, so a 1.1.0 validator has no schema to check it against.

The gnomAD query from the PVS v4 tab: the variant is absent. focus names the variant by id, so the record does not depend on the Statement. The site's allele number and the release are placeholders.

The DAFT calculator inputs. It is a gene–disease record, not a variant one, so every HNF4A classification can cite it. description says where each value came from, so the record needs no per-value provenance structure. The DAFT itself, 0.001 × 0.4 × 0.1 ÷ 0.5 × ½ = 0.00004, stays on POP_FRQ's daft data item.

The diagnostic yield behind LOC_PHE. Like the epidemiology record, it is a gene–phenotype record, not a variant one, so every HNF4A classification for this phenotype can cite it. SM 5 asks for robust yield data from a precisely defined phenotype and a testing method that matches the lab's, with cohort size and a 95% confidence interval where possible; phenotypeDefinition and testingMethod record the first two, and the description says the last two are not given. LOC_PHE's data item carries the value used (0.35) and nonSegregationObserved, and points here.

**Check:** Shields et al. 2012 is, as far as we can tell, the MODY probability calculator paper for young-onset diabetes, so it may not be the source of a 35–50% yield in hyperinsulinemic hypoglycemia.

The annotation behind variantConsequence and proteinConsequencePrediction. It is a DataItem, not a ComputationalVariantFunctionalImpactAnalysisResult: that class is for one in silico tool's score and requires a numeric impactScore, and a VEP consequence has no score. It keeps VEP's own output (consequence, exon, positions, HGVS); the data items on the lines hold what SVCv4 reads from it, such as entryWorkflows and workflowPath. Only the MANE Select transcript is shown.

**Check:** the NMD and splicing predictions come from the PVS tab, which does not name the tools. If they came from separate tools, they could be their own records, and a scored splice predictor such as SpliceAI fits ComputationalVariantFunctionalImpactAnalysisResult.

The transcript facts behind transcriptRelevance: every HNF4A protein-coding transcript in Ensembl 116, with whether it contains the VBC's position. All the full-length models (9) have it in exon 4; the 8 that do not are short models ending before that exon. The judgment that those 8 are not disease-relevant, which makes the tier All, is on transcriptRelevance (notRelevant), not in this record.

ClinGen's dosage curation of HNF4A, behind mechanismClass Established on transcriptRelevance. It is a DataItem because VA-Spec 1.1.0 has no dosage-sensitivity proposition. ClinGen gives MONDO:0015967 as the haploinsufficiency disease, the MDE's own code, so condition points to the MDE concept. Triplosensitivity (score 0) is not used here and is left out.

The first of four Monogenic Diabetes VCEP classifications, as ClinVar-GKM 1.2 has them (release 2026-11-22). Each is a summarized Statement: the VCEP's assertion with its evidence summary in description, and no hasEvidenceLines. Fields are ClinVar-GKM's, trimmed: the extensions keep only ClinVar's review status and the condition as the VCEP submitted it (MedGen C3888631, with a MONDO:0015967 xref). The proposition points into variants and concepts. NUL_INF counts this one and the next two, the three upstream of the VBC (SCV004812231.1, c.352C\>T; SCV004812234.1, c.403C\>T). The fourth, SCV005050166.1 for c.421C\>T at the VBC's own position, backs only the alternative-start judgment in proteinConsequencePrediction.

Same shape as clinvar.submission:SCV004812229.1.

Same shape as clinvar.submission:SCV004812229.1.

Same shape as clinvar.submission:SCV004812229.1.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[HNF4A gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely Pathogenic, +5.0 | Pathogenic, +15.0 |
| Phenotype specificity | CONSISTENT | SPECIFIC, so CLN_AFF_MONO_SPEC_EXCL +1.0 |
| LOC_PHE, LOC_SEG | Noted, not scored | +1.0 and +3.0 (3 affected relatives) |
| [NUL_PRD](#l-NUL) | +4.0 | +6.0: initial +6.0 × exon multiplier 1.0 |
| [NUL_INF](#l-NUL) | Not scored | +4.0 for 3 P variants in exon 4 |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |
| Variants and concepts | Written in full wherever used | Written once in the variants and concepts sections; every use points to them |
| evidenceOutcome | On every line, replaying its score | Only on a line with no score, coded (NUL_FXN: ND); a scored line has none, and its name is its code with its score (NUL_PRD(6.0)) |

</div>

## Open questions {#s-open-questions}

- DAFT inputs: SM 24 states prevalence as 1/1,000 but enters 0.0001 in the calculator. The stated DAFT of 4.0e−5 matches 1/1,000, so this draft uses 1 in 1,000.
- formative variants: ClinVar has four Monogenic Diabetes VCEP P LoF variants in exon 4 besides the VBC, as SM 24's alternative-start reasoning says: c.331G\>T, c.352C\>T, c.403C\>T and c.421C\>T. SM 24 scores at least three (+4.0). This draft counts the three upstream of the VBC and cites c.421C\>T, at the VBC's own position, only for the alternative-start judgment. Should c.421C\>T count too? Four give +5.0; NUL stays +10.0 either way, because of its cap.
- e VCEP has already classified the VBC itself: Pathogenic for monogenic diabetes (SCV004812232.1, evaluated 2024-04-05). It is left out of the evidence, since citing it would be circular.
- agnostic yield: SM 24 gives about 35–50% and scores it at about 35%; the PVS tab says 33–50%. Both fall in the +1.0 band.
- L_FXN with no data: should the ND line carry scoreOfEvidenceProvided 0.0, or no score as here?
- sease-relevant transcripts: of HNF4A's 17 protein-coding transcripts in Ensembl 116, the 8 that end before exon 4 are listed in transcriptRelevance.notRelevant, which is what lets exonRelevanceTier be All. SM 24 and the PVS tab only state that exon 4 is in all disease-relevant transcripts; is "ends before the VBC's exon" the reason to give?
- oteinConsequencePrediction has no field for where the PTC falls (exon 5 of 10, \>50 nt before the last junction), so this draft puts it in workflowPath only.
- formativeVariant has no field for the MDE it was classified for, which SM 19 gates on. Its source record carries it: the VCEP Statement's object is ClinVar's Monogenic diabetes (MedGen C3888631), which ClinVar maps to MONDO:0015967 only as a relatedMatch, although the VCEP submitted it with a MONDO:0015967 xref. Is that the same MDE for SM 19, and should the data item point to the condition?
- sumed, not stated in the sources: the HPO codes for the proband's phenotypes. Looked up: NM_175914.5 is MANE Select (its RefSeq record); the VCEP variants, their SCVs, review status and conditions, and every variant's VRS Allele (ClinVar-GKM 1.2, release 2026-11-22). circularityChecked rests on the VCEP summaries, which apply PVS1, PS4, PP1, PP4 and PM2 and cite no other variant. Left as placeholders: the gnomAD release and allele number at the site. Not in the sources, so left out: the relatives' relationships.
