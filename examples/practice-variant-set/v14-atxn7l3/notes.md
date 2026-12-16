# V14 ATXN7L3 c.332del

Likely pathogenic at +6.0: HOD +4.5 (POP 0.0, CLN +4.5, LOC no data) and PFD +1.5 (NUL). Like NF1 and ACTC1, this page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. The total sits exactly on the Likely pathogenic threshold, so most of the judgement calls below would make it VUS-High. It is the first page where loss of function is only Suspected: SM 18 keeps a quarter of the frameshift's +6.0. It is also the first page with a DAFT from SM 3's binning approach, the first with a CONSISTENT de novo proband, and the first whose MDE has no MONDO id of its own. The open questions say where ATXN7L3 bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| ATXN7L3 NM_001382309.1:c.332del (p.Asn111ThrfsTer16) | ATXN7L3-related developmental delay, hypotonia and facial dysmorphism, entered as complex neurodevelopmental disorder (MONDO:0100038), AD | PVS v14 tab; scores worked from SM 3–5, 9, 18, 19 (November 2026 review version) | PVS-V14-ATXN7L3 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:25416](#r-HGNC-25416) or [\#/evidence/svcv4.record:ATXN7L3-complex-neurodevelopmental-disorder.epidemiology](#r-svcv4.record-ATXN7L3-complex-neurodevelopmental-disorder.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +6.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +4.5 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +4.5 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +0.5 points |  |
| [CLN_AFF_MONO_CONS_EXCL](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +0.5 points | affectedCaseObservation |
| [CLN_DNV](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +4.0 points |  |
| [CLN_DNV_CONS_CONF](#l-CLN) | [CLN_DNV](#l-CLN) | count_times_points | +4.0 points | deNovoCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | +1.5 points | variantConsequence |
| [NUL](#l-NUL) | [PFD](#l-PFD) | sum_with_cap | +1.5 points |  |
| [NUL_PRD_FXN](#l-NUL) | [NUL](#l-NUL) | sum_with_cap | +1.5 points |  |
| [NUL_PRD](#l-NUL) | [NUL_PRD_FXN](#l-NUL) | product | +1.5 points |  |
| [NUL_PRD_INIT](#l-NUL) | [NUL_PRD](#l-NUL) | value_by_path | +6.0 points | proteinConsequencePrediction |
| [PRD_MECH_EXON_REL](#l-NUL) | [NUL_PRD](#l-NUL) | category_multiplier | multiplier 0.25 | transcriptRelevance |
| [NUL_FXN](#l-NUL) | [NUL_PRD_FXN](#l-NUL) | classify_and_combine | no data |  |
| [NUL_INF](#l-NUL) | [NUL](#l-NUL) | sum_with_cap | no data |  |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN +4.5 and LOC no data, for +4.5. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the variant is absent from gnomAD v4.1 at a covered site, below the binned DAFT of 0.001. That keeps the CLN_AFF and CLN_DNV tables open.

### CLN: Clinical observations {#l-CLN}

The proband's developmental delay, language delay, learning disability and hypotonia are not specific to ATXN7L3, so the PVS tab places them as CONSISTENT, with an exome that found no other candidate: +0.5. The variant is de novo with parentage confirmed, which CLN_DNV adds on top at the CONSISTENT row: +4.0. CLN +4.5.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the frameshift to NUL rather than CDS: NMD is predicted and no alternative start rescues it; no splicing change is predicted. The NUL line is shown in its own section below.

### NUL: A null VBC: the protein is lost {#l-NUL}

The new frame stops at codon 126, in exon 5 of 13, well before the last exon junction, so NMD is predicted: SM 9's yellow path, NUL_PRD_INIT +6.0. Exons 4 and 5 are in every full-length transcript, but LoF is only Suspected, so SM 18's matrix gives × 0.25 and NUL_PRD is +1.5. NUL_FXN is ND. The two other LoF variants in exon 4 are VUS, so NUL_INF is ND. NUL +1.5, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22, ClinVar 4070625): a VRS Allele whose state is a ReferenceLengthExpression, the two-base T run at g.44197252_44197253 shortened to one. Its ClinGen Allele Registry id, CA3246641821, is not used as the Allele's id. There are no other variants.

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
<td><a href="#r-ga4gh-VA.SqxYFcFhtAd0LNeE5ISgaxvxNlIU0PQB"><span class="cut" title="ga4gh:VA.SqxYFcFhtAd0LNeE5ISgaxvxNlIU0PQB">ga4gh:VA.SqxYFcFhtA…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V14-ATXN7L3.gnomad">svcv4.record:PVS-V14-ATXN7L3.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V14-ATXN7L3.vep">svcv4.record:PVS-V14-ATXN7L3.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V14-ATXN7L3.spliceai">svcv4.record:PVS-V14-ATXN7L3.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V14-ATXN7L3.pangolin">svcv4.record:PVS-V14-ATXN7L3.pangolin/focus</a><br />
<a href="#r-svcv4.record-ATXN7L3.transcripts">svcv4.record:ATXN7L3.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript. The MDE is the PVS tab's stand-in, complex neurodevelopmental disorder (MONDO:0100038); its description says so.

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
<td><a href="#r-HGNC-25416">HGNC:25416</a></td>
<td><a href="#r-svcv4.record-ATXN7L3-complex-neurodevelopmental-disorder.epidemiology">svcv4.record:ATXN7L3-complex-neurodevelopmental-disorder.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-ATXN7L3-complex-neurodevelopmental-disorder.lof-mechanism">svcv4.record:ATXN7L3-complex-neurodevelopmental-disorder.lof-mechanism/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V14-ATXN7L3.vep">svcv4.record:PVS-V14-ATXN7L3.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-ATXN7L3.transcripts">svcv4.record:ATXN7L3.transcripts/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0100038">MONDO:0100038</a></td>
<td><a href="#r-svcv4.record-ATXN7L3-complex-neurodevelopmental-disorder.epidemiology">svcv4.record:ATXN7L3-complex-neurodevelopmental-disorder.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-ATXN7L3-complex-neurodevelopmental-disorder.lof-mechanism">svcv4.record:ATXN7L3-complex-neurodevelopmental-disorder.lof-mechanism/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-ATXN7L3-complex-neurodevelopmental-disorder.epidemiology">svcv4.record:ATXN7L3-complex-neurodevelopmental-disorder.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_001382309.1">NM_001382309.1</a></td>
<td><a href="#r-svcv4.record-PVS-V14-ATXN7L3.vep">svcv4.record:PVS-V14-ATXN7L3.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V14-ATXN7L3.spliceai">svcv4.record:PVS-V14-ATXN7L3.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V14-ATXN7L3.pangolin">svcv4.record:PVS-V14-ATXN7L3.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-ATXN7L3.transcripts">svcv4.record:ATXN7L3.transcripts/value/transcripts/2/refseq</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: global developmental delay, expressive language disorder, learning disability and hypotonia, found by exome sequencing with no other candidate variant. Neither parent carries the VBC and parentage was confirmed, so the two members are the parents, neither with the VBC; deNovoCaseObservation points to the record. The record holds facts only; phenotype specificity and testing extent are judged on the line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, or affected status for the parents.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 query from the PVS v14 tab: the variant is absent. The site's coverage is from the gnomAD browser API, 2026-11-27; locusCount is the site's allele number from gnomAD v4.1's all-sites allele number files, 2026-12-09: 1,451,524 in exomes and 152,326 in genomes.

The DAFT binning inputs, a gene–disease record every ATXN7L3 classification for this MDE can cite. SM 3's autosomal dominant table gives 0.001 for 1 in 1,000 at 50% penetrance, the same as 0.001 × 1.0 × 1.0 ÷ 0.5 × ½; the value stays on POP_FRQ's daft data item.

The LoF mechanism level behind transcriptRelevance's mechanismClass Suspected and PRD_MECH_EXON_REL's × 0.25, as the PVS tab gives it. A drafted record; the PVS tab names no GenCC score or curation behind it.

The annotation behind variantConsequence and proteinConsequencePrediction. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown. VEP gives no NMD call here; the stop codon was placed from the Ensembl CDS.

The SpliceAI deltas behind spliceImpactPredicted unlikely: every delta is 0.024 or less, far under SM 6's 0.2 threshold.

The Pangolin scores, a second predictor agreeing with SpliceAI.

The transcript facts behind transcriptRelevance: ATXN7L3's 23 protein-coding transcripts in Ensembl 116. 21 hold the VBC, in the exon matching MANE exon 4 (numbered 3 or 4 by model), and 19 of those also hold all of MANE exon 5. The other 2 are partial models holding only the gene's 3' exons.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[ATXN7L3 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Strong, autosomal dominant (GenCC: Ambry Genetics for MONDO:0100038, 2024-07-31; PanelApp Australia for MONDO:0100500, 2025-01-17). ClinGen has no curation. |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), +2.0 | Likely pathogenic, +6.0 |
| [POP_FRQ](#l-POP) | 0, binning approach | 0.0: absent from gnomAD v4.1 at a covered site; DAFT 0.001 from SM 3's binning table (1 in 1,000, 50%) |
| [CLN](#l-CLN) | CLN_AFF +2.0; CLN_DNV noted, not encoded | +4.5: CLN_AFF +0.5 (CONSISTENT, exome) and CLN_DNV +4.0 (CONSISTENT, parentage confirmed) |
| [LOC](#l-LOC) | Not encoded | LOC_PHE and LOC_SEG no data, so LOC no data |
| [NUL](#l-NUL) | 0, reduced weight for a Suspected mechanism | +1.5: NUL_PRD_INIT +6.0 (SM 9 yellow path) × 0.25 (SM 18: Suspected, All); NUL_FXN and NUL_INF ND |
| VBC | Placeholder CAID | ClinVar-GKM's VRS Allele (ClinVar 4070625) |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: PRD_MECH_EXON_REL × 0.25 (SM 18), CLN_DNV_CONS_CONF +4.0 (SM 4 Table 3), CLN_AFF_MONO_CONS_EXCL +0.5 (SM 4 Table 1) and the binned DAFT (SM 3). The total is exactly +6.0, the Likely pathogenic threshold, so a quarter point down on any line makes it VUS-High.
- Suspected × All (affects ACTC1).\*\* SM 18 keeps a quarter of the initial points when LoF is Suspected, and its text gives Suspected with the exon in all transcripts as its example of × 0.25. The repo's config and apply_sm18_multiplier agree (0.25 × 1.0). So NUL_PRD is +6.0 × 0.25 = +1.5. This is the reading ACTC1's question offered as an alternative to × 0.0. If the mechanism were Uncertain, NUL would be 0.0 and the total +4.5 (VUS-High); if Likely, +3.0 and +7.5 (Likely pathogenic).
- Suspected × Most (affects every later page).\*\* Not used here, but the repo has moved: apply_sm18_multiplier now takes the plain product for Suspected × Most (0.125), citing the October 2026 draft, where the earlier project note assumed 0.25. Which does the November review version's Figure 1 show? The figure is an image, so it could not be checked here.
- Does a Suspected mechanism reduce the de novo points?\*\* SM 4 limits de novo points, in general, to variants that could well cause the MDE and that sit in exons of relevant transcripts. It asks for a reduction by the SM 18 table only for exons without evidence that they are needed, and Table 3's header reduces points only for an exon in Most transcripts. Exon 4 is in All, so this page gives the full +4.0. If the SM 18 Suspected fraction were applied to CLN_DNV as well, it would be +1.0 and the total +3.0 (VUS-Mid). SM 4 Table 1 has no mechanism caveat at all, so CLN_AFF keeps +0.5 either way.
- CLN_AFF row (new).\*\* The PVS tab says to count the proband as CONSISTENT with all relevant genes tested, and the exome found no other candidate. SM 4 Table 1's +0.5 row also needs a non-genetic cause to be unlikely, which the PVS tab does not state; the case record leaves nonGeneticEtiologyExcluded out. This page follows the PVS tab's instruction. Under the +0.25 row (non-genetic cause not excluded), the total is +5.75 (VUS-High). Does the same reading carry to CLN_DNV? Table 3 has one CONSISTENT row, so CLN_DNV is +4.0 either way.
- De novo with confirmed parentage.\*\* SM 4 defines confirmed de novo as both parents clinically unaffected, both negative for the VBC, and both shown to be the biological parents. The PVS tab gives the last two; it does not say the parents are unaffected. The case record's two members carry parentOfProband and vbcExists only, as on NF1 and FBN1. Is unaffected parents a safe reading for a de novo NDD proband? If not, CLN_DNV is 0.0 and the total +2.0 (VUS-Mid).
- The MONDO stand-in (new).\*\* The PVS tab says the MDE has no MONDO id and to use complex neurodevelopmental disorder (MONDO:0100038), so the proposition's object is that term, with a description saying it stands in. MONDO now has Harel-Tora neurodevelopmental syndrome (MONDO:0980703, OMIM 621377), and ClinVar maps OMIM's ATXN7L3 condition to it; it looks like the MDE itself. Should the page move to MONDO:0980703? MONDO:0100038 is a broad grouping, so an object that wide would let any NDD classification of this variant look like the same MDE. The GenCC Strong call is for MONDO:0100038 (Ambry); PanelApp Australia's is for MONDO:0100500.
- Gene-disease validity.\*\* ClinGen has not curated ATXN7L3. GenCC has two Strong calls, both autosomal dominant. SM 18 applies its mechanism axis only to MDEs at Moderate or above on ClinGen's framework, and the manuscript lets Strong reach Pathogenic. This page takes GenCC's Strong as meeting that bar; the record is still a placeholder. If only a ClinGen curation counts, the mechanism is treated as Uncertain: NUL 0.0, total +4.5 (VUS-High).
- Binned DAFT (new).\*\* SM 3's binning table for autosomal dominant MDEs gives 0.001 for a prevalence of 1 in 1,000 and penetrance of 50%, the PVS tab's threshold. SM 3 says to take the lower penetrance bin when the value is near a boundary; 50% is the boundary itself, and the 20% column would give 0.0025. The variant is absent, so POP_FRQ is 0.0 either way. The daft data item carries method "binning" with the heterogeneity the method fixes at 1.0; the calculator pages carry the curator's values there. Keep those two attributes, or drop them for a binned DAFT?
- gnomAD absent, with coverage (affects HNF4A, NF1).\*\* gnomAD v4.1 has no call at the site, and the site is covered (mean depth 31.4 in exomes and 31.1 in genomes, 97% of samples over 20x). locusCount is the site's allele number from gnomAD v4.1's all-sites files (1,451,524 in exomes, 152,326 in genomes). The exome figure is the same as that of 17-44197251-G-A, a call at the same position.
- NUL_INF ND, checked in ClinVar-GKM.\*\* The two other LoF variants in exon 4 are c.334dup (p.Ser112fs; VUS, Hadassah, one star) and c.340C\>T (p.Arg114Ter; VUS from Hadassah and Blueprint Genetics, one star each, and Pathogenic from OMIM for Harel-Tora neurodevelopmental syndrome, with no assertion criteria). Neither meets SM 19's bar, so NUL_INF is ND, as the PVS tab says. Two further points: SM 9 limits the yellow path's informative variants to those in the same exon as the PTC, which for the VBC is exon 5; c.334dup's stop also falls in exon 5, but c.340C\>T's is in exon 4. Had OMIM's P counted, NUL_INF would be +2.0 and the total +8.0 (still Likely pathogenic).
- The VBC's own ClinVar record.\*\* GeneDx classifies c.332del as a VUS (SCV006297541.1, one star), noting that LoF is not a well-established mechanism for the gene. It is not cited: counting the VBC's own classification would be circular.
- Exon relevance.\*\* All 19 full-length protein-coding models in Ensembl 116 hold exon 4, and all of them hold exon 5, where the new frame stops (SM 18 asks for both for a frameshift). Two partial models hold only the 3' exons and are listed in notRelevant; two more hold exon 4 but end inside exon 5. GTEx expression was not checked. The PVS tab says the exon is in all clinically relevant transcripts.
- Mechanism record (new).\*\* The PVS tab's GenCC LoF level is a new molecularMechanismRecord in the evidence section, which transcriptRelevance cites for mechanismClass Suspected. On ACTC1 and NF1 the ClinGen dosage record played this part; ATXN7L3 has no dosage curation. Is a record of its own right, or should the level sit in the gene-disease validity record?
- LOC ND.\*\* The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC, as on FOXG1. A yield for ATXN7L3 in exome-tested NDD would be far under 33%, so LOC_PHE would be 0.0 if scored; the total does not change.
- Penetrance qualifier.\*\* The PVS tab's 50% is a cautious DAFT input rather than a measured penetrance. It is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%. Leave the qualifier out instead?
- sumed, not stated in the sources: the HPO codes ("expressive language disorder" as Expressive language delay, "learning disability" as Specific learning disability); that the proband is heterozygous; that both parents were tested; where the new stop falls (codon 126, exon 5, worked from the Ensembl CDS). Looked up: gnomAD v4.1 coverage (gnomAD browser API) and the site's allele number (gnomAD v4.1 all-sites allele number files); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP and transcripts (Ensembl 116); GenCC validity calls; MONDO terms (OLS); the VRS Allele and the exon 4 LoF submissions (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case report, the gene-disease validity record. Not in the sources, so left out: sex, age, the parents' affected status, whether a non-genetic cause was excluded, and the facial dysmorphism the MDE name includes (the PVS tab does not list it for the proband).
