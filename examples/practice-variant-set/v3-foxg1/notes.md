# V3 FOXG1 c.234_236del

Benign at −10.0: HOD −6.0 (POP −6.0; CLN not applicable, LOC no data) and PFD −4.0 (CDS). This is the first benign page and the first in-frame deletion. The variant removes one of six GCC units in a repeat that gnomAD shows at many lengths, and it is far too common for FOXG1 disorder: its filtering allele frequency is about 250 times the DAFT. That closes the frequency gate, so the one affected proband is recorded but not scored. Like NF1, the page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. The open questions say where FOXG1 bears on decisions made on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| FOXG1 NM_005249.5:c.234_236del (p.Pro80del; the PVS tab writes p.Pro79del) | FOXG1-related disorder (MONDO:0100040), AD | PVS v3 tab; scores worked from SM 3–5, 10, 19 (November 2026 review version) | PVS-V3-FOXG1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the VCEP classified the informative variants for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:3811](#r-HGNC-3811) or [\#/evidence/svcv4.record:FOXG1-foxg1-disorder.epidemiology](#r-svcv4.record-FOXG1-foxg1-disorder.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -10.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | -6.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | -6.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | -6.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | not applicable |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | not applicable |  |
| [CLN_DNV](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | not applicable |  |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | -4.0 points | variantConsequence, splicePrediction ×2 |
| [CDS](#l-CDS) | [PFD](#l-PFD) | sum_with_cap | -4.0 points |  |
| [CDS_PRD_FXN](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | -1.0 points |  |
| [CDS_PRD](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | product | -1.0 points |  |
| [CDS_PRD_INIT](#l-CDS) | [CDS_PRD](#l-CDS) | value_by_path | -1.0 points | simpleSequenceRepeat |
| [CDS_FXN](#l-CDS) | [CDS_PRD_FXN](#l-CDS) | classify_and_combine | no data |  |
| [CDS_INF](#l-CDS) | [CDS](#l-CDS) | sum_with_cap | -3.0 points |  |
| [CDS_INF_BLB](#l-CDS) | [CDS_INF](#l-CDS) | count_times_points | -3.0 points | informativeVariant ×2 |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD is POP's −6.0 alone: CLN is not applicable and LOC has no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores −6.0: the grpmax FAF in gnomAD v4.1, 0.00030889 (nfe), is 247 times the DAFT of 0.00000125, past the 15-times line. POP_HMZ is not applicable: the MDE's penetrance is 0.50, not near 100%, and gnomAD has no homozygotes.

### CLN: Clinical observations {#l-CLN}

Proband 1 has severe intellectual disability and microcephaly. At POP_FRQ −6.0 the PVS tab and SM 3 say the affected-proband and de novo lines do not apply, so CLN_AFF and CLN_DNV are NA, and so is CLN. The case record is kept in the evidence section.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the in-frame deletion to CDS, the only candidate. SpliceAI and Pangolin predict no splice effect, so SM 10 does not send it to SPL; the two predictions sit beside variantConsequence. PFD selects CDS, and its evidenceOutcome names it.

### CDS: An in-frame VBC that alters the coding sequence {#l-CDS}

The VBC removes one of six GCC units, so SM 10's repeat branch applies. FOXG1 disorder has no repeat-length guidance and gnomAD holds the repeat at lengths from 3 to 9 units, so it is polymorphic: CDS_PRD_INIT −1.0. The branch has no exon relevance step. CDS_FXN is ND. CDS_INF −3.0 for two longer lengths the VCEP classified for FOXG1 disorder: GCC\[8\] Benign (−2.0) and GCC\[7\] Likely benign (−1.0). −4.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele whose state is a ReferenceLengthExpression, five GCC units over the repeat's six-unit location. Its ClinGen Allele Registry id, CA258396552, is not used as the Allele's id. The two informative variants are ClinVar CategoricalVariants, each with its member Allele on the same location.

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
<td><a href="#r-ga4gh-VA.cXVHwAnfx7A0L6R91nIfmH7g7z5aytnv"><span class="cut" title="ga4gh:VA.cXVHwAnfx7A0L6R91nIfmH7g7z5aytnv">ga4gh:VA.cXVHwAnfx7…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V3-FOXG1.gnomad">svcv4.record:PVS-V3-FOXG1.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.gnomad">svcv4.record:PVS-V3-FOXG1.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.gnomad">svcv4.record:PVS-V3-FOXG1.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.gnomad">svcv4.record:PVS-V3-FOXG1.gnomad/subCohortFrequency/2/focus</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.vep">svcv4.record:PVS-V3-FOXG1.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.spliceai">svcv4.record:PVS-V3-FOXG1.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.pangolin">svcv4.record:PVS-V3-FOXG1.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-487321">clinvar:487321</a></td>
<td><a href="#r-clinvar.submission-SCV007127664.1">clinvar.submission:SCV007127664.1/proposition/subject</a><br />
<a href="#l-CDS">CDS_INF_BLB › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.0p2hPRPNPxjj2clq7hQ2xV3LLgNigxCW"><span class="cut" title="ga4gh:VA.0p2hPRPNPxjj2clq7hQ2xV3LLgNigxCW">ga4gh:VA.0p2hPRPNPx…</span></a></td>
<td><a href="#r-clinvar-487321">clinvar:487321/constraints/0/allele</a><br />
<a href="#r-clinvar-487321">clinvar:487321/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-167090">clinvar:167090</a></td>
<td><a href="#r-clinvar.submission-SCV003933688.1">clinvar.submission:SCV003933688.1/proposition/subject</a><br />
<a href="#l-CDS">CDS_INF_BLB › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.NnmQm2moB4dxewPeSRve_IaXYzpucWTQ"><span class="cut" title="ga4gh:VA.NnmQm2moB4dxewPeSRve_IaXYzpucWTQ">ga4gh:VA.NnmQm2moB4…</span></a></td>
<td><a href="#r-clinvar-167090">clinvar:167090/constraints/0/allele</a><br />
<a href="#r-clinvar-167090">clinvar:167090/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's FOXG1 disorder (clinvar.trait:6854), the condition the VCEP classified the informative variants for. ClinVar relates it to the MDE, MONDO:0100040, as a relatedMatch. MONDO labels the MDE FOXG1 disorder; the PVS tab calls it FOXG1-related disorder.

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
<td><a href="#r-HGNC-3811">HGNC:3811</a></td>
<td><a href="#r-svcv4.record-FOXG1.gcc-repeat-alleles">svcv4.record:FOXG1.gcc-repeat-alleles/value/gene</a><br />
<a href="#r-svcv4.record-FOXG1-foxg1-disorder.epidemiology">svcv4.record:FOXG1-foxg1-disorder.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.vep">svcv4.record:PVS-V3-FOXG1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-clinvar.submission-SCV007127664.1">clinvar.submission:SCV007127664.1/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV003933688.1">clinvar.submission:SCV003933688.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0100040">MONDO:0100040</a></td>
<td><a href="#r-svcv4.record-FOXG1-foxg1-disorder.epidemiology">svcv4.record:FOXG1-foxg1-disorder.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-FOXG1-foxg1-disorder.epidemiology">svcv4.record:FOXG1-foxg1-disorder.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV007127664.1">clinvar.submission:SCV007127664.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV003933688.1">clinvar.submission:SCV003933688.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_005249.5">NM_005249.5</a></td>
<td><a href="#r-svcv4.record-FOXG1.gcc-repeat-alleles">svcv4.record:FOXG1.gcc-repeat-alleles/value/transcript</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.vep">svcv4.record:PVS-V3-FOXG1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.spliceai">svcv4.record:PVS-V3-FOXG1.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V3-FOXG1.pangolin">svcv4.record:PVS-V3-FOXG1.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-6854">clinvar.trait:6854</a></td>
<td><a href="#r-clinvar.submission-SCV007127664.1">clinvar.submission:SCV007127664.1/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV003933688.1">clinvar.submission:SCV003933688.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: severe intellectual disability and microcephaly. No line scores it, because the frequency gate is closed; the record is kept so that the observation is not lost. The record holds facts only; phenotype specificity and testing extent would be judged on a line's data items. An attribute left out means the curator did not find or report it: the PVS tab gives no sex, age, testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 result from the PVS v3 tab's link, from the gnomAD browser API, 2026-11-27: 321 alleles in 975,818, none homozygous. The exome and genome counts are shown because they disagree; quality measures give the lcr flag and the coverage at the site.

The repeat's lengths in gnomAD, behind CDS_PRD_INIT's polymorphic call and the repeat units of the informative variants. A gene-level record that any variant in this repeat can cite.

The DAFT calculator inputs, a gene–disease record every FOXG1 classification can cite. The DAFT, 0.000025 × 0.10 × 0.50 ÷ 0.50 × ½ = 0.00000125 (monoallelic), stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript, which has one exon, is shown.

The SpliceAI deltas behind the first splicePrediction: none above 0.001.

The Pangolin scores behind the second splicePrediction, agreeing with SpliceAI.

The VCEP's FOXG1 disorder classification of c.219GCC\[8\], Benign, three stars, as ClinVar-GKM 1.2 has it. It is the B variant CDS_INF counts.219GCC\[7\] Likely benign, has the same shape.

Same shape as clinvar.submission:SCV007127664.1.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[FOXG1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive (ClinGen Rett and Angelman-like Disorders GCEP, 2018) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | VUS (illustrative), 0.0 | Benign, −10.0 |
| [POP_FRQ](#l-POP) | 0 (prevalence 1/40,000, penetrance 0.50) | −6.0: grpmax FAF 0.00030889 (nfe, 321 of 975,818 alleles) is 247 times the DAFT of 0.00000125 |
| [CLN_AFF](#l-CLN) | +1.0 for proband 1, CONSISTENT | Not applicable: the frequency gate is closed at POP_FRQ −6.0. The case record is kept |
| PFD family | MIS, −1.0 for the polymorphic repeat | CDS (SM 10, simple sequence repeat branch), −4.0: CDS_PRD −1.0 (repeat polymorphic) and CDS_INF −3.0 (GCC\[8\] Benign and GCC\[7\] Likely benign, VCEP) |
| Protein change | p.Pro79del | p.Pro80del, as VEP, gnomAD and ClinVar give it |
| POP_HMZ, LOC | Not encoded | POP_HMZ not applicable (penetrance 0.50); LOC_PHE and LOC_SEG no data |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: POP_FRQ −6.0 (SM 3 Figure 1), CDS_PRD_INIT −1.0 for a polymorphic repeat (SM 10 Figure 2) and CDS_INF −3.0 (SM 10 Figure 4, SM 19).
- SM 3's stop at −6.0.\*\* SM 3 Figure 1 says that a VBC at 15 times the DAFT or more, which no other source calls P or LP, gets POP_FRQ −6.0 and every other criterion NA; the text lets the analyst classify it benign without further review. No ClinVar submitter calls the VBC P or LP: its four SCVs (Labcorp, Ambry, Blueprint, PreventionGenetics) are all LB, and the VCEP has not classified it. This page fully classifies, as the PVS tab's reminder implies. Stopping at POP_FRQ would give −6.0, still Benign. Which should the page show?
- NA or 0.0 for the gated lines.\*\* The PVS tab and SM 3's text say the affected-proband and de novo lines do not apply at this frequency, so CLN_AFF and CLN_DNV are NA. SM 4 Figure 1 instead codes every CLN line as 0 points when POP_FRQ is neither 0.0 nor −1.0. The total is the same either way. Had the gate been open, proband 1 would be CONSISTENT (severe intellectual disability and microcephaly fit many disorders): +0.25 with testing unknown (SM 4 Table 1), or +0.5 if all relevant genes were tested; −9.75 or −9.5, still Benign. CLN_DNV would be ND, with no parental data.
- A parent whose children are all NA or ND.\*\* CLN (both children NA) and LOC (both ND) carry the coded outcome of their children, not a score of 0.0. No earlier page had a family with nothing scored. Coded, or 0.0?
- POP_HMZ (affects all earlier pages).\*\* This is the first page to show POP_HMZ. SM 3 Table 7 counts homozygotes for an AD MDE only when its age-matched penetrance is near 100%; the PVS tab gives 0.50, so the line is NA (gnomAD also has no homozygotes). No earlier page shows the line; PAH and ATM are AR, where Table 7 can apply. The draft population-homozygote-assessment.md codes an ineligible case as ND, not NA. Show POP_HMZ on every page, and which code?
- gnomAD in a GC-rich repeat.\*\* SM 3 warns that an allele number cut by a hard region can make the frequency unreliable. The site is flagged lcr and poorly covered in exomes (mean depth 16, 40% of samples at 20x), so the exome AN is 835,846 rather than about 1.46 million, but neighbouring sites have the same AN, so the VBC is not singled out. Exomes and genomes disagree, though: 3.7e−4 in exomes against 5.7e−5 in genomes. Genomes alone give a grpmax FAF of 2.42e−5 (amr), 19 times the DAFT, still −6.0. Genome nfe alone (3 of 63,682; FAF about 1.3e−5, 10 times) would give −3.0 and a total of −7.0, still Benign, and the gate stays closed.
- The PVS tab's DAFT inputs, and the VCEP's threshold.\*\* The DAFT of 0.00000125 is low because the PVS tab sets allelic heterogeneity 0.10 and locus heterogeneity 0.50. With both at 1, as SM 3 allows under uncertainty, it is 0.000025 and the FAF is 12 times it: −3.0, total −7.0, still Benign. SM 3 prefers a VCEP threshold where one exists; the Rett and Angelman-like VCEP's FOXG1 specification sets BA1 at 0.000083 or more (v5.0.0, as quoted in its 2025 SCV). The page follows the PVS tab's calculator inputs; the VBC is above both.
- Repeat branch.\*\* SM 10 sends an in-frame indel in a repeat of five or more units down its repeat branch (the figure's diamond says more than five; six qualifies either way). FOXG1 disorder has no repeat-length guidance, and gnomAD holds the repeat at six lengths from 3 to 9 units, so it is polymorphic: −1.0. The branch has no exon relevance step, so CDS_PRD is CDS_PRD_INIT alone. On the non-repeat branch the deletion removes 1 of 489 amino acids (0.2%), outside the forkhead domain, with no indel predictor given: 0.0, and a total of −9.0, still Benign.
- Which repeat lengths count, for a contraction.\*\* SM 10 Figure 4 counts B/LB lengths longer than the VBC, a rule written with expansions in mind. Read as written, GCC\[8\] (B) and GCC\[7\] (LB), both from the VCEP for FOXG1 disorder, count: −2.0 and −1.0. For a contraction one could argue that only shorter benign lengths speak to it. The only one is GCC\[3\], LB from Labcorp (one star), which SM 19's three-star bar leaves out. CDS_INF would then be ND and the total −7.0, still Benign.
- c.237_239del (p.Pro80del).\*\* The VCEP calls it Benign. It gives the same protein as the VBC by a different DNA change: it shortens the run of five Cs after the repeat, not the GCC count. It is not counted: it is not a length of this repeat, and Figure 4 has no row for an equal length. Counted as a benign variant with the same effect, as the non-repeat branch would allow, it adds −1.0: −11.0, still Benign. The VCEP's other Benign in-frame changes here (c.209_232del, c.209_235del, c.209_235dup, c.209AGC\[5\]) span or sit in the neighbouring CAG repeat and are not counted.
- Splicing.\*\* SpliceAI's largest delta is 0.001 and Pangolin's −0.051, and FOXG1's MANE transcript has one exon. SM 10 sends an in-frame indel to SM 6's splice paths only when a splice effect is likely, so there is no SPL candidate; the two predictions sit on PFD beside variantConsequence. FBN1 and PAH scored SPL because SM 6 requires it for a missense. Scored the same way here (violet path, −1.0) and not kept, the total would not change.
- LOC_PHE ND.\*\* The PVS tab gives no diagnostic yield, so LOC_PHE is ND (SM 5). The yield of FOXG1 in severe intellectual disability with microcephaly would be well under 33%, which is 0.0. The total is the same.
- New sub-code and leaf name (affects NF1, ATM, PAH).\*\* CDS_INF_BLB is made up, like NUL_INF_PLP and SPL_INF_PLP. The registry has no CDS_PRD_INIT sub-code for the repeat branch (it lists \_INSILICO, \_PROT_IMP, \_ALT_START_IMP, \_ALT_START_FXN and \_MECH_IMP), so the leaf is CDS_PRD_INIT, as SPL_PRD_INIT and NUL_PRD_INIT are on earlier pages. simpleSequenceRepeat and repeatAlleleRecord are new data item names; informativeVariant gains repeatUnits and longerThanVbc. It still has no field for the MDE the variant was classified for (affects HNF4A).
- Protein name.\*\* The PVS tab writes p.Pro79del. The seven prolines run from Pro74 to Pro80, and HGVS shifts a deletion to the last of them, so VEP, gnomAD and ClinVar (variation 704508, c.219GCC\[5\]) give p.Pro80del. The records use p.Pro80del.
- Penetrance qualifier.\*\* 0.50 is entered as Typified by moderate penetrance (HP:4000159), as for HNF4A.
- sumed, not stated in the sources: that the proband is heterozygous; the HPO codes. Looked up: gnomAD v4.1 counts, the repeat's other lengths and coverage (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP and the transcript (Ensembl 116); the proline run and protein length (Ensembl CDS; UniProt P55316 puts it in a disordered region, 31 to 181, before the forkhead domain); the VRS Alleles and the VCEP SCVs (ClinVar-GKM 1.2, release 2026-11-22); FOXG1's gene-disease validity (ClinGen). Left as placeholders: the case report, the validity record. Not in the sources, so left out: sex, age, testing method and extent, other variants found, relatives, and FOXG1's diagnostic yield.
