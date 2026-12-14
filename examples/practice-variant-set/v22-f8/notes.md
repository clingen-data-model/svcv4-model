# V22 F8 c.1420G>C

Likely pathogenic at +8.0: HOD 0.0 (POP 0.0, CLN and LOC ND) and PFD +8.0 (MIS). There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. This is the first X-linked page, and the first whose MIS_INF counts two kinds of informative variant: an LP with the same amino acid change (+2.0) and a P with a different, milder one (+2.0). A third, LP but further from glycine than the VBC, is not counted. The variant has no clinical data, so the class rests on REVEL and the Coagulation Factor Deficiency VCEP's classifications of the other changes at codon 474. The open questions say where F8 bears on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| F8 NM_000132.4:c.1420G\>C (p.Gly474Arg) | hemophilia A (MONDO:0010602), XL | PVS v22 tab; scores worked from SM 3–6, 18, 19 (November 2026 review version) | PVS-V22-F8 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the VCEP classified the other variants for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:3546](#r-HGNC-3546) or [\#/evidence/svcv4.record:F8-hemophilia-A.epidemiology](#r-svcv4.record-F8-hemophilia-A.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +8.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +8.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | +8.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +4.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | +4.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | +4.0 points | inSilicoPrediction |
| [MIS_PRD_EXON_REL](#l-MIS) | [MIS_PRD](#l-MIS) | category_multiplier | multiplier 1.0 | transcriptRelevance |
| [MIS_FXN](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | classify_and_combine | no data |  |
| [MIS_INF](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | +4.0 points |  |
| [MIS_INF_PLP_SAME_AA](#l-MIS) | [MIS_INF](#l-MIS) | count_times_points | +2.0 points | informativeVariant |
| [MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE](#l-MIS) | [MIS_INF](#l-MIS) | count_times_points | +2.0 points | informativeVariant |
| [MIS_INF_OTHER](#l-MIS) | [MIS_INF](#l-MIS) | count_times_points | 0.0 points | informativeVariant |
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

HOD sums its three families: POP 0.0, with CLN and LOC ND, for 0.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the variant is absent from gnomAD v4.1 at a covered site, below the binned DAFT of 0.000333 (SM 3's X-linked dominant combined table, 1 in 10,000, 20%), as the PVS tab instructs. With no call there are no hemizygotes, so no POP_HMZ line runs.

### CLN: Clinical observations {#l-CLN}

The PVS tab says the variant has not been seen in a case with the phenotype, so CLN is ND, with no sub-line run.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 uses the amino acid path when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

REVEL 0.972 is in the top band: MIS_PRD_INIT +4.0. Exon 9 is in every full-length transcript, so × 1.0. MIS_FXN is ND. MIS_INF +4.0: c.1420G\>A, the same p.Gly474Arg, LP (+2.0), and c.1421G\>A p.Gly474Glu, P, Grantham 98 against the VBC's 125 (+2.0). c.1420G\>T p.Gly474Trp is LP but at Grantham 184, so it scores 0. All three are the VCEP's, three stars, and none used the VBC. +8.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI's largest delta is 0.024, under SM 6's 0.1 threshold for an unlikely splice change: the lower violet path, SPL_PRD_INIT −1.0. Exon relevance is skipped for a negative score, so SPL_PRD_EXON_REL is NA. SPL_SPA, SPL_FXN and SPL_INF are ND. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele on chromosome X. Its ClinGen Allele Registry id, CA414914392, is not used as the Allele's id. The three informative variants are ClinVar CategoricalVariants, each with its member Allele; c.1420G\>A and c.1420G\>T share the VBC's location.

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
<td><a href="#r-ga4gh-VA.ISCiK-e1sdlY5-IOv2szUSiy7KO1hB5e"><span class="cut" title="ga4gh:VA.ISCiK-e1sdlY5-IOv2szUSiy7KO1hB5e">ga4gh:VA.ISCiK-e1sd…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V22-F8.gnomad">svcv4.record:PVS-V22-F8.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.vep">svcv4.record:PVS-V22-F8.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.revel">svcv4.record:PVS-V22-F8.revel/focus</a><br />
<a href="#r-svcv4.record-F8.transcripts">svcv4.record:F8.transcripts/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.spliceai">svcv4.record:PVS-V22-F8.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.pangolin">svcv4.record:PVS-V22-F8.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-3358854">clinvar:3358854</a></td>
<td><a href="#r-clinvar.submission-SCV005367811.1">clinvar.submission:SCV005367811.1/proposition/subject</a><br />
<a href="#l-MIS">MIS_INF_PLP_SAME_AA › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.2ZBhI8HJULf83YxIWUSxKkvGOpK6VpUO"><span class="cut" title="ga4gh:VA.2ZBhI8HJULf83YxIWUSxKkvGOpK6VpUO">ga4gh:VA.2ZBhI8HJUL…</span></a></td>
<td><a href="#r-clinvar-3358854">clinvar:3358854/constraints/0/allele</a><br />
<a href="#r-clinvar-3358854">clinvar:3358854/members/0</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.spliceai-c1420GA">svcv4.record:PVS-V22-F8.spliceai-c1420GA/focus</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-3775065">clinvar:3775065</a></td>
<td><a href="#r-clinvar.submission-SCV005903421.1">clinvar.submission:SCV005903421.1/proposition/subject</a><br />
<a href="#l-MIS">MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.TzsIn4emJzXtOPkQWBtKkg0OREbDUGQ0"><span class="cut" title="ga4gh:VA.TzsIn4emJzXtOPkQWBtKkg0OREbDUGQ0">ga4gh:VA.TzsIn4emJz…</span></a></td>
<td><a href="#r-clinvar-3775065">clinvar:3775065/constraints/0/allele</a><br />
<a href="#r-clinvar-3775065">clinvar:3775065/members/0</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.spliceai-c1421GA">svcv4.record:PVS-V22-F8.spliceai-c1421GA/focus</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-3775067">clinvar:3775067</a></td>
<td><a href="#r-clinvar.submission-SCV005903424.1">clinvar.submission:SCV005903424.1/proposition/subject</a><br />
<a href="#l-MIS">MIS_INF_OTHER › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.zj3hfsZFPgTUZs1V6VKeIRw2Xgo1Y6aa"><span class="cut" title="ga4gh:VA.zj3hfsZFPgTUZs1V6VKeIRw2Xgo1Y6aa">ga4gh:VA.zj3hfsZFPg…</span></a></td>
<td><a href="#r-clinvar-3775067">clinvar:3775067/constraints/0/allele</a><br />
<a href="#r-clinvar-3775067">clinvar:3775067/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Hereditary factor VIII deficiency disease (clinvar.trait:2126, MedGen C0019069), the condition the VCEP classified for. ClinVar relates it to the MDE, MONDO:0010602, only as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:2157; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-3546">HGNC:3546</a></td>
<td><a href="#r-svcv4.record-F8-hemophilia-A.epidemiology">svcv4.record:F8-hemophilia-A.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.vep">svcv4.record:PVS-V22-F8.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-F8.transcripts">svcv4.record:F8.transcripts/value/gene</a><br />
<a href="#r-clinvar.submission-SCV005367811.1">clinvar.submission:SCV005367811.1/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV005903421.1">clinvar.submission:SCV005903421.1/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV005903424.1">clinvar.submission:SCV005903424.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0010602">MONDO:0010602</a></td>
<td><a href="#r-svcv4.record-F8-hemophilia-A.epidemiology">svcv4.record:F8-hemophilia-A.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0001417">HP:0001417</a></td>
<td><a href="#r-svcv4.record-F8-hemophilia-A.epidemiology">svcv4.record:F8-hemophilia-A.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV005367811.1">clinvar.submission:SCV005367811.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV005903421.1">clinvar.submission:SCV005903421.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV005903424.1">clinvar.submission:SCV005903424.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000132.4">NM_000132.4</a></td>
<td><a href="#r-svcv4.record-PVS-V22-F8.vep">svcv4.record:PVS-V22-F8.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.revel">svcv4.record:PVS-V22-F8.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-F8.transcripts">svcv4.record:F8.transcripts/value/transcripts/3/refseq</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.spliceai">svcv4.record:PVS-V22-F8.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.pangolin">svcv4.record:PVS-V22-F8.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.spliceai-c1420GA">svcv4.record:PVS-V22-F8.spliceai-c1420GA/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V22-F8.spliceai-c1421GA">svcv4.record:PVS-V22-F8.spliceai-c1421GA/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-2126">clinvar.trait:2126</a></td>
<td><a href="#r-clinvar.submission-SCV005367811.1">clinvar.submission:SCV005367811.1/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV005903421.1">clinvar.submission:SCV005903421.1/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV005903424.1">clinvar.submission:SCV005903424.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The gnomAD v4.1 query from the PVS v22 tab: the variant is absent. The site's coverage is from the gnomAD browser API, 2026-11-27; locusCount is the site's allele number from gnomAD v4.1's all-sites allele number files, 2026-12-09: 1,097,915 in exomes and 113,676 in genomes. Genome coverage is lower than exome coverage, as is usual on chromosome X.

The DAFT binning inputs, a gene–disease record every F8 classification for hemophilia A can cite. SM 3's X-linked dominant combined table gives 0.000333 for 1 in 10,000 and 20%; the value stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The transcript facts behind transcriptRelevance: F8's 8 protein-coding transcripts in Ensembl 116. Two hold the VBC, in exon 9 of 26: the MANE transcript and ENST00001132502.1. Four are 5' partial models that end before it, and two are short 3' isoforms, F8B among them, that start after it.

The SpliceAI deltas behind SPL_PRD_INIT: every delta is 0.024 or less, under SM 6's 0.1 threshold for an unlikely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

The VCEP's classification of c.1420G\>A p.Gly474Arg, Likely Pathogenic, three stars, as ClinVar-GKM 1.2 has it. Its protein change, p.Gly474Arg, matches the VBC's, so MIS_INF_PLP_SAME_AA counts it: +2.0. Its codes include PS4_Moderate and PP4_Moderate from three patients, and PM5 from p.Gly474Glu; none uses the VBC.

The VCEP's classification of c.1421G\>A p.Gly474Glu, Pathogenic, three stars. Its Grantham distance from glycine, 98, is less than the VBC's 125, so MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE counts it: +2.0. It rests on PS4_Very Strong (at least 8 patients), PP3 and PM2_Supporting.

The VCEP's classification of c.1420G\>T p.Gly474Trp, Likely Pathogenic, three stars. Its Grantham distance, 184, is more than the VBC's, so it is shown on MIS_INF_OTHER and scores 0.

SpliceAI for c.1420G\>A: largest delta 0.058, so it acts through the amino acid change and belongs to MIS_INF, not SPL_INF.

SpliceAI for c.1421G\>A: largest delta 0.019, so it too acts through the amino acid change.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[F8 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, X-linked (ClinGen Hemostasis/Thrombosis GCEP, 2019-07-24) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely pathogenic (illustrative), +5.0 | Likely pathogenic, +8.0 |
| Mode of inheritance | XLR | XL (HP:0001417 X-linked inheritance), as the PVS tab, the VCEP's records and ClinGen's validity curation give it |
| [POP_FRQ](#l-POP) | 0, binning approach, no DAFT value | 0.0: absent from gnomAD v4.1 at a covered site; DAFT 0.000333 from SM 3's X-linked dominant combined table (1 in 10,000, 20%) |
| [MIS](#l-MIS) | +5.0: MIS_PRD +4.0, MIS_INF +1.0 (INF_SAMEAA +1.0, INF_DISTAA 0) | +8.0: MIS_PRD +4.0 (REVEL 0.972, × 1.0) and MIS_INF +4.0 (c.1420G\>A LP same amino acid +2.0; c.1421G\>A P Grantham 98 +2.0; c.1420G\>T not counted, Grantham 184) |
| [SPL](#l-SPL) | Not scored ("splice_impact: none") | −1.0 (violet path), scored and not kept |
| CLN, LOC | Not encoded | ND |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: MIS_INF +4.0 (SM 6 Figure 4 and SM 19), MIS_PRD_INIT_INSILICO +4.0 (SM 6 Figure 2), MIS_PRD_EXON_REL All (SM 18) and SPL_PRD_INIT −1.0 (SM 6 violet path).
- MIS_INF scoring (new; affects PAH).\*\* SM 6 Figure 4's first row gives an LP with the same amino acid change +2.0 (a P would get +4.0); its second row gives the first P with a different amino acid change +2.0, if its Grantham distance from the wild type is no more than the VBC's. c.1420G\>A p.Gly474Arg is LP: +2.0. c.1421G\>A p.Gly474Glu is P at 98 against the VBC's 125: +2.0. MIS_INF +4.0. The repo's five-group config (#107) gives the same: group a 2 × 1, group b 1 × 1 plus the one-time P bonus of 1. PAH's MIS_INF_PLP_SAME_AA is reused; MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE and MIS_INF_OTHER are new on this page. All three are MIS_INF case types in the registry.
- c.1420G\>T not counted (Grantham).\*\* p.Gly474Trp is LP from the VCEP, but its Grantham distance from glycine (184) is more than the VBC's (125), so SM 6's second row does not apply; in the repo's config it falls in group e, 0 points. It is shown on MIS_INF_OTHER with notCountedReason. Counted at +1.0 it would give MIS_INF +5.0 and +9.0 (still Likely pathogenic). SM 6's bullet says "less than" the VBC's distance and its next paragraph says "equal to, or less than"; that does not matter here.
- Circularity (new check, passed).\*\* SM 19 needs a three- or four-star classification that did not use the VBC. All three are the Coagulation Factor Deficiency VCEP's, three stars. c.1420G\>A (evaluated 2024-10-08) rests on PS4_Moderate, PP4_Moderate, PP3, PM2_Supporting and PM5 from p.Gly474Glu; c.1421G\>A (2025-04-13) on PS4_Very Strong, PP3 and PM2_Supporting; c.1420G\>T (2025-04-13) on PP4_Moderate, PP3, PM2_Supporting and PM5 from p.Gly474Glu. None uses the VBC, and both counted variants have clinical evidence, so neither is LP on predictive data alone. circularityChecked is true on all three items.
- One variant's evidence counted twice?\*\* c.1420G\>A's LP uses PM5 from p.Gly474Glu, which MIS_INF also counts directly. Without PM5 its codes still sum to LP (+6 on the Bayesian scale), so the page counts both. SM 19 does not address an informative variant whose classification leans on another informative variant. Dropping c.1420G\>A gives MIS_INF +2.0 and +6.0 (still Likely pathogenic, at the boundary); MIS_INF ND gives +4.0 (VUS-High).
- Other variants at codon 474.\*\* The VCEP also classified c.1421G\>T p.Gly474Val (Grantham 109) as a VUS (SCV006337741.1, three stars); a VUS scores nothing under SM 6, so it is left out. gnomAD v4.1 has c.1421G\>C p.Gly474Ala once in exomes; it is not in ClinVar.
- The VCEP's own classification of the VBC.\*\* The VCEP classified c.1420G\>C Likely Pathogenic (SCV005903425.1, 2025-04-13) on PS1_Moderate (from c.1420G\>A), PM5 (from c.1421G\>A), PM2_Supporting and PP3, with no cases. It is left out of the evidence, as on HNF4A and SCN2A, since citing it would be circular. SVCv4 reaches the same class from the same evidence.
- The Grantham rule assumes LoF.\*\* SM 6 notes its Grantham criteria assume a loss of function effect. The PVS tab says LoF is established for F8-related hemophilia, and ClinGen gives F8 haploinsufficiency score 3 for MONDO:0010602 (2020-10-13), so the rule is applied. No dosage record is drafted, since MIS_PRD_EXON_REL does not use mechanism. Should the informative variant items cite one?
- POP binning table (new; X-linked).\*\* The PVS tab says to use SM 3's X-linked dominant combined table at 1 in 10,000 and 20% penetrance: DAFT 0.000333. The page records that. Hemophilia A is usually called X-linked recessive, for which SM 3 offers the male table (Table 3: 0.0005 at 20%, 0.000125 at 80%) or the recessive female table (Table 5: 0.0224 at 20%). The variant is absent, so POP_FRQ is 0.0 under any of them. Why the dominant combined table? Is 20% meant to allow for heterozygous females, given near-complete penetrance in males?
- Mode of inheritance (affects the MDE pattern).\*\* The earlier pages write the MDE as "name (MONDO id), AD" or "AR". This page writes "XL" with HP:0001417 X-linked inheritance: the PVS tab says X-linked, the VCEP's ClinVar records use HP:0001417, and ClinGen's validity curation says XL. The older fixture said XLR (HP:0001419 would be the term). SM 4 needs dominant or recessive to place an XX proband (Table 1 for XL dominant, Table 2 for XL recessive; XY probands always Table 1), and SM 3's binning tables split the same way. Should an X-linked MDE carry XLD or XLR when SM 3 and SM 4 need it, and where?
- POP_HMZ left out (as on NF1).\*\* SM 3 Table 7 gives −0.5 for each X-linked hemizygote from the second. The variant has no call in gnomAD, so it has no hemizygotes and the line is left out, as on the other absent-variant pages. ADA shows POP_HMZ as NA. Show it here, as the first X-linked page?
- gnomAD absent, with coverage (as on NF1).\*\* gnomAD v4.1 has no call at X-154965993-C-G. The exome coverage is good (mean depth 29.0, 96% of samples over 20x); the genome coverage is lower (mean 24.0, 60% over 20x), as expected on chromosome X with hemizygous males. locusCount is the site's allele number from gnomAD v4.1's all-sites files (1,097,915 in exomes, 113,676 in genomes); on chrX an XY sample adds one allele and an XX sample two.
- Penetrance qualifier.\*\* The PVS tab's 20% is a DAFT input, not a measured penetrance. It is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%, as on ATXN7L3. In affected males penetrance is near complete. Leave the qualifier out instead?
- Exon relevance All.\*\* Two Ensembl 116 protein-coding models hold the VBC's exon 9: the MANE transcript and ENST00001132502.1, both 2,351 residues. Four are 5' partial models that end before it; two are short 3' isoforms (F8B, 216 residues, and a 262-residue model) with only the C-terminal domains, which SM 18 sets aside as not functionally equivalent. With Most (× 0.5), MIS_PRD is +2.0 and the total +6.0 (still Likely pathogenic). No pext or GTEx check was made.
- SPL on the violet path.\*\* SpliceAI's largest delta is 0.024 and Pangolin's 0.010, under SM 6's 0.1 threshold, so SPL_PRD_INIT is −1.0 and SPL is −1.0, not kept. SPL uses the violet-path caps, as on SCN2A.
- Predictor chosen in advance.\*\* The PVS tab gives only REVEL. The page uses it, as on the other missense pages.
- sumed, not stated in the sources: that the VCEP's codes sum on the Bayesian point scale as written (for the PM5 question). Looked up: gnomAD v4.1 coverage (gnomAD browser API) and the site's allele number (gnomAD v4.1 all-sites allele number files); SpliceAI and Pangolin for the VBC and the counted informative variants (Broad SpliceAI Lookup); VEP and transcripts (Ensembl 116); ClinGen dosage and gene-disease validity; the VRS Alleles and the VCEP SCVs with their evidence summaries (ClinVar-GKM 1.2, release 2026-11-22); the CAID's coordinates (ClinGen Allele Registry); the Grantham distances (Grantham 1974, matching the PVS tab's 125 and 98). Left as placeholders: the gene-disease validity record. Not in the sources, so left out: any clinical observation, segregation or diagnostic yield.
