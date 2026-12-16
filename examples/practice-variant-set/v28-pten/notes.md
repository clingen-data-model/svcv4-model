# V28 PTEN c.802-3T>A

Benign at −5.0: HOD 0.0 (POP 0.0, CLN 0.0, LOC no data) and PFD −5.0 (SPL). The VBC is the third base before exon 8, outside the canonical ±1,2, so SM 12's intronic workflow applies. SpliceAI and Pangolin predict no splice change, which takes the lilac path: −1.0 for the prediction, −2.0 for an RNA study that found no abnormal splicing, and −2.0 for a Benign deletion in the same intron from the PTEN VCEP. The one proband is a 24-year-old unaffected woman; with penetrance 0.1 she scores 0.0. Like AIPL1, the page has no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. The class rests on two calls: whether the RNA study counts (SM 12 limits this path's assays to constructs) and whether the deletion counts. Without either, the total is −3.0, Likely benign.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| PTEN NM_000314.8:c.802-3T\>A | PTEN hamartoma tumor syndrome (MONDO:0017623), AD | PVS v28 tab; scores worked from SM 3–5, 12, 19 (November 2026 review version) | PVS-V28-PTEN |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the PTEN VCEP classified the informative variant for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:9588](#r-HGNC-9588) or [\#/evidence/svcv4.record:PTEN-PHTS.epidemiology](#r-svcv4.record-PTEN-PHTS.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -5.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | no data |  |
| [CLN_UAF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | 0.0 points |  |
| [CLN_UAF_DOM_LOW](#l-CLN) | [CLN_UAF](#l-CLN) | count_times_points | 0.0 points | unaffectedIndividualObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | -5.0 points | variantConsequence |
| [SPL](#l-SPL) | [PFD](#l-PFD) | sum_with_cap | -5.0 points |  |
| [SPL_PRD_SPA_FXN](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | -3.0 points |  |
| [SPL_PRD_SPA](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | sum_with_cap | -3.0 points |  |
| [SPL_PRD](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | product | -1.0 points |  |
| [SPL_PRD_INIT](#l-SPL) | [SPL_PRD](#l-SPL) | value_by_path | -1.0 points | proteinConsequencePrediction, splicePrediction ×2 |
| [PRD_MECH_EXON_REL](#l-SPL) | [SPL_PRD](#l-SPL) | category_multiplier | not applicable |  |
| [SPL_SPA](#l-SPL) | [SPL_PRD_SPA](#l-SPL) | value_by_path | -2.0 points | spliceAssayResult |
| [SPL_FXN](#l-SPL) | [SPL_PRD_SPA_FXN](#l-SPL) | classify_and_combine | no data |  |
| [SPL_INF](#l-SPL) | [SPL](#l-SPL) | sum_with_cap | -2.0 points |  |
| [SPL_INF_BLB](#l-SPL) | [SPL_INF](#l-SPL) | count_times_points | -2.0 points | informativeVariant |

</div>

## The classification section: the Statement {#l-SVCV4}

The Statement is the SVCV4 node: specifiedBy names svcv4:SVCV4:4.0, score is HOD + PFD, and classification is the class that total falls in. HOD and PFD hang directly from hasEvidenceLines, with no SVCV4 line between.

**Note:** transcriptQualifier names the transcript the assessment is made on, for the gene in geneContextQualifier. It is **not yet a property of VariantPathogenicityProposition**: VA-Spec 1.1.0 allows no extra properties there, so a 1.1.0 validator rejects it. It is shown as a top-level qualifier because it is to be added in the next version of the VariantPathogenicityProposition schema.

## HOD: human observational data {#l-HOD}

HOD sums its three families: POP 0.0, CLN 0.0 and LOC ND, for 0.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: gnomAD v4.1 has one allele (6.3e−7), in an exome call that fails gnomAD's filter, far below the DAFT of 4.4e−5. That keeps the CLN tables open.

### CLN: Clinical observations {#l-CLN}

The only individual is a 24-year-old unaffected woman with a family history of nonspecific cancer. For a dominant MDE with penetrance under 80%, SM 4 gives an unaffected person 0.0, so CLN_UAF_DOM_LOW is 0.0. No affected person carries the VBC, so CLN_AFF is ND. CLN 0.0.

### LOC: Locus data {#l-LOC}

No diagnostic yield in the PVS tab and no genotyped relatives: LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the intronic change, three bases before exon 8, to SM 12. SPL is the only candidate family; PFD selects it, and its evidenceOutcome names it. Its line is shown in its own section below.

### SPL: A VBC that acts by altering splicing {#l-SPL}

SpliceAI (largest delta 0.072) and Pangolin predict no splice effect, so SM 12's lilac path applies: SPL_PRD_INIT −1.0. The path does not weigh exon relevance, so PRD_MECH_EXON_REL is NA. SPL_SPA −2.0: the PVS tab's RNA study from the proband found no abnormal splicing, which agrees with the prediction. The held total, −3.0, is at its cap. SPL_FXN is ND. SPL_INF −2.0 for c.802-51_802-14del, a deletion upstream of the same acceptor with the same unlikely prediction, which the PTEN VCEP classified Benign. −5.0, the PFD score.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA000593, is not used as the Allele's id. The informative variant, c.802-51_802-14del, is a ClinVar CategoricalVariant with its member Allele, a VRS ReferenceLengthExpression for the 38 nt deletion in the T-rich tract.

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
<td><a href="#r-ga4gh-VA.cvlyRaNtLR71WZnZLRo_NS9UWOhvsUSw"><span class="cut" title="ga4gh:VA.cvlyRaNtLR71WZnZLRo_NS9UWOhvsUSw">ga4gh:VA.cvlyRaNtLR…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V28-PTEN.gnomad">svcv4.record:PVS-V28-PTEN.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.gnomad">svcv4.record:PVS-V28-PTEN.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.vep">svcv4.record:PVS-V28-PTEN.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.spliceai">svcv4.record:PVS-V28-PTEN.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.pangolin">svcv4.record:PVS-V28-PTEN.pangolin/focus</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.splice-assay">svcv4.record:PVS-V28-PTEN.splice-assay/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-220416">clinvar:220416</a></td>
<td><a href="#r-clinvar.submission-SCV001335269.1">clinvar.submission:SCV001335269.1/proposition/subject</a><br />
<a href="#l-SPL">SPL_INF_BLB › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.zWQCOYpCpkBG05g0vW3g_jryDSq9ZXXB"><span class="cut" title="ga4gh:VA.zWQCOYpCpkBG05g0vW3g_jryDSq9ZXXB">ga4gh:VA.zWQCOYpCpk…</span></a></td>
<td><a href="#r-clinvar-220416">clinvar:220416/constraints/0/allele</a><br />
<a href="#r-clinvar-220416">clinvar:220416/members/0</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.spliceai-c802-51_802-14del">svcv4.record:PVS-V28-PTEN.spliceai-c802-51_802-14del/focus</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's PTEN hamartoma tumor syndrome (clinvar.trait:10363, MedGen C1959582), the condition the PTEN VCEP classified for. ClinVar relates it to the MDE, MONDO:0017623, as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:5728, an exactMatch of HGNC:9588, so the VCEP Statement points to the HGNC concept; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-9588">HGNC:9588</a></td>
<td><a href="#r-svcv4.record-PTEN-PHTS.epidemiology">svcv4.record:PTEN-PHTS.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.vep">svcv4.record:PVS-V28-PTEN.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-clinvar.submission-SCV001335269.1">clinvar.submission:SCV001335269.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0017623">MONDO:0017623</a></td>
<td><a href="#r-svcv4.record-PTEN-PHTS.epidemiology">svcv4.record:PTEN-PHTS.epidemiology/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-PTEN-PHTS.epidemiology">svcv4.record:PTEN-PHTS.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV001335269.1">clinvar.submission:SCV001335269.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000314.8">NM_000314.8</a></td>
<td><a href="#r-svcv4.record-PVS-V28-PTEN.vep">svcv4.record:PVS-V28-PTEN.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.spliceai">svcv4.record:PVS-V28-PTEN.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.pangolin">svcv4.record:PVS-V28-PTEN.pangolin/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.splice-assay">svcv4.record:PVS-V28-PTEN.splice-assay/value/transcript</a><br />
<a href="#r-svcv4.record-PVS-V28-PTEN.spliceai-c802-51_802-14del">svcv4.record:PVS-V28-PTEN.spliceai-c802-51_802-14del/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-10363">clinvar.trait:10363</a></td>
<td><a href="#r-clinvar.submission-SCV001335269.1">clinvar.submission:SCV001335269.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: a 24-year-old unaffected female with a family history of nonspecific cancer. The record carries the unaffected status as excludedPhenotypes (Neoplasm) and the history as familyHistory (Neoplasm). Age follows the case model's Age shape; sex is the HL7 sex parameter. Her RNA is the sample of the splice assay record. The record holds facts only; zygosity and penetrance are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no testing method or relatives.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD v4.1 result from the PVS v28 tab's link, from the gnomAD browser API, 2026-11-27: one exome allele, which fails gnomAD's AS_VQSR filter, at a low-complexity site. The filter, the flag and the coverage are in qualityMeasures. POP_FRQ is 0.0 whether the allele is counted or not.

The DAFT calculator inputs, a gene–disease record every PTEN classification for this MDE can cite. The DAFT, 1/9,000 × 0.08 × 1.00 ÷ 0.1 × ½ = 4.4e−5, stays on POP_FRQ's daft data item.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The SpliceAI deltas behind SPL_PRD_INIT, all below 0.1.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

The RNA study behind SPL_SPA, as the PVS tab reports it: RNA from the proband, no abnormal splicing. The sample points to the case record. The PVS tab gives no method or report, so those are left out or left as a placeholder.

The PTEN VCEP's classification of c.802-51_802-14del, Benign, expert panel (3 stars), as ClinVar-GKM 1.2 has it. Its only code is BA1 (1.9% in gnomAD), so it does not use the VBC and is not prediction-only. It is the B variant SPL_INF counts.

SpliceAI for c.802-51_802-14del: largest delta 0.060, so its predicted splice impact is unlikely, the same as the VBC's.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[PTEN gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive (ClinGen Hereditary Cancer GCEP, 2024) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely benign (illustrative), −3.0 | Benign, −5.0 |
| [POP_FRQ](#l-POP) | 0 | 0.0: one allele in gnomAD v4.1 (6.3e−7), far below the DAFT of 4.4e−5 |
| [SPL](#l-SPL) | −3.0, all of it on SPL_SPA | −5.0 (SM 12, lilac path): SPL_PRD −1.0, SPL_SPA −2.0 (capped held total −3.0) and SPL_INF −2.0 (c.802-51_802-14del, Benign, PTEN VCEP) |
| [CLN](#l-CLN) | Not encoded: the unaffected proband is not countable | 0.0: CLN_UAF_DOM_LOW for the unaffected proband (penetrance under 80%, SM 4 Table 5) |
| [LOC](#l-LOC) | Not encoded | No data |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: SPL_PRD_INIT −1.0 (SM 12, lilac path), SPL_SPA −2.0 (SM 12 Figure 16), SPL_INF −2.0 (SM 12 Figure 18 and SM 19), CLN_UAF_DOM_LOW 0.0 (SM 4 Table 5) and POP_FRQ 0.0 (SM 3).
- Patient RNA on the lilac path (the class turns on this; affects ADA). **SM 12's assay step for an unlikely prediction is limited to controlled experiments: the VBC put into a construct and compared with wild type. SM 11 allows patient RNA only on its high-prior paths, and says why: a negative or positive patient result is hard to pin on the VBC without a strong prior. The PVS tab's assay is RNA from the proband, and it reports it as the splice assay, so this page scores it: no abnormal splicing, concordant with the prediction, −2.0 (SPL_PRD_SPA −3.0, at its cap). Read strictly, SPL_SPA is ND: SPL_PRD_SPA −1.0, SPL −3.0, total −3.0,** Likely benign\*\*. ADA scored patient RNA on SM 11's lower orange path, where SM 11 allows it.
- A negative result from a heterozygote.\*\* The proband carries one copy, so a normal transcript is always present. A result of no abnormal splicing is only as good as the assay's ability to see a minority product; the PVS tab gives no method, tissue or NMD inhibition. SM 12 counts incomplete or no aberrant product the same (−2.0), so the score would not change for a weak aberrant band, but a low-level product gives 0.0 (total −3.0, Likely benign).
- Which benign variants inform the VBC (the class turns on this; affects AIPL1). **On the lilac path SM 12 counts B/LB variants with the same predicted splice impact, classified for the same MDE; it sets no distance. This page counts only c.802-51_802-14del, a 38 nt deletion upstream of the same acceptor that the PTEN VCEP classified Benign (3 stars) on BA1 alone, SpliceAI 0.060: SPL_INF −2.0, total −5.0, Benign. AIPL1 counted only the same exon; this page reads that as the same intron and acceptor. Other readings: no informative variant, −3.0 (**Likely benign**). Adding c.801+23G\>A (LB, same intron but at the exon 7 donor, SpliceAI 0.002), −6.0. Gene-wide, the VCEP has nine more intronic B/LB variants with SpliceAI under 0.1 (c.79+7A\>G, c.79+35C\>T, c.165-24TTTG\[2\], c.210-39A\>G, c.210-7_210-3del, c.254-39G\>T, c.254-30dup, c.801+23G\>A, c.1026+32T\>G): SPL_INF reaches its −8.0 cap, SPL is capped at −8.0, total −8.0. Each of these is** Benign\*\*. c.253+4_253+7del (LB) has SpliceAI 0.995, so it does not share the VBC's predicted impact and is out under any reading.
- The VCEP's own record of the VBC (circular).\*\* The PTEN VCEP classifies c.802-3T\>A Likely benign (SCV001335274.2, 3 stars). The page leaves it out, as on HNF4A and ADA. It agrees with this page's direction, not its class. Its text still says the variant is a VUS on PM2 and BP4, which does not match its Likely benign label; and gnomAD v4.1 now has one allele, so PM2 rests on the call failing gnomAD's filter. The VCEP's codes show no RNA evidence (no BS3), so the PVS tab's assay is not in the VCEP's record.
- CLN_UAF and her age (affects DICER1, TP53).\*\* The proband is 24 and unaffected. SM 4 Table 5 gives 0.0 for a dominant MDE with age-matched penetrance under 80%, and the PVS tab's penetrance is 0.1, so CLN_UAF_DOM_LOW 0.0, as on DICER1 and TP53. Her age does not change that row. It would matter on a higher row: SM 4 gives no points to someone younger than the age the penetrance estimate refers to, and the PVS tab gives no age for 0.1. Most PHTS cancer risk accrues after 30, so at 24 she is likely below that range whatever the penetrance. Its skin and head-size signs often show earlier; if a curator took her as well examined for those and in the 80% to 100% row, CLN_UAF −2.0 and the total −7.0; near 100%, −4.0 and −9.0. Both are still Benign. Coding CLN_UAF NA instead gives −5.0.
- Penetrance 0.1 (affects DICER1, TP53).\*\* Published lifetime cancer risks in PHTS are much higher than 10% (breast cancer alone is usually put above 50%). 0.1 reads as a cautious DAFT input, not an age-matched penetrance. It makes the DAFT high (4.4e−5) and keeps CLN_UAF at 0.0. POP_FRQ is 0.0 under any likely input: the VBC's frequency is 6.3e−7.
- Unaffected status and family history.\*\* The PVS tab says only "unaffected" and "family history of non-specific cancer types". The case record carries them as excludedPhenotypes and familyHistory, both Neoplasm (HP:0002664), an assumed code, as on DICER1. Nothing is scored from the family history: no relative is genotyped, so LOC_SEG is ND.
- POP_FRQ and the filtered call.\*\* gnomAD v4.1 has one allele, in the exomes, and that call fails AS_VQSR; the site is flagged low-complexity (a run of 15 T's). The genomes have no call at a well-covered site (mean depth 30.6). Taken at face value or as absent, the frequency is far below 1.5 × DAFT, so POP_FRQ is 0.0 either way and the CLN gate stays open. With one allele gnomAD gives no FAF, so the item carries the group frequency, as on ADA. Should a page note a failed filter on the data item too?
- DAFT.\*\* AD, so no square root: 1/9,000 × 0.08 × 1.00 ÷ 0.1 × ½ = 4.44e−5, and 1.5 × DAFT is 6.7e−5. The VBC's joint frequency is 0.014 times the DAFT.
- CLN_AFF ND, LOC ND.\*\* No affected person carries the VBC, so CLN_AFF is ND, as on TP53. The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND.
- Exon relevance and mechanism.\*\* SM 12 does not weigh them on the lilac path, so PRD_MECH_EXON_REL is NA, as on AIPL1. The PVS tab says LoF is established; ClinGen's dosage score for PTEN is 3. All PTEN transcripts in Ensembl 116 that reach exon 8 share its acceptor.
- Predictor chosen in advance.\*\* SM 12 asks for one splice tool used consistently. The page uses SpliceAI (largest delta 0.072, acceptor gain 46 nt into exon 8) and records Pangolin (0.036) beside it, as on AIPL1. Both say unlikely.
- New names (affects AIPL1, ADA).\*\* SPL_INF_BLB is an SPL_INF case type, as on AIPL1. spliceAssayResult gains sampleSource; the splice assay record gains sample (a pointer to the case) and abnormalSplicingObserved. informativeVariant gains intron and sameIntronAsVbc, beside AIPL1's exon and sameExonAsVbc. variantConsequence gains intronPosition.
- Penetrance qualifier.\*\* 0.1 is entered as Typified by low penetrance (HP:4000160), as on DICER1.
- sumed, not stated in the sources: the HPO code Neoplasm for "unaffected" and for the family history; that the proband is heterozygous; the HL7 sex code for "female". Looked up: gnomAD v4.1 counts, filters and coverage (gnomAD browser API); SpliceAI and Pangolin for the VBC and c.802-51_802-14del, and SpliceAI for the VCEP's other intronic B/LB variants (Broad SpliceAI Lookup); VEP and transcripts (Ensembl 116); the VRS Alleles and the PTEN VCEP SCVs (ClinVar-GKM 1.2, release 2026-11-22); PTEN's gene-disease validity (ClinGen, Definitive for PHTS, Hereditary Cancer GCEP, 2024) and dosage (ClinGen); the MONDO and HPO labels (OLS). Left as placeholders: the case report, the splice assay report, the validity record, the specification document. Not in the sources, so left out: the assay method, tissue and NMD inhibition; the proband's testing method; relatives; diagnostic yield; functional assays.
