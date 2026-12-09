# V25 MSH2 c.630G>A

Benign at −4.0: HOD 0.0 (POP 0.0, CLN no data, LOC no data) and PFD −4.0 (MIS). This is the first page with a functional assay from a multiplexed assay of variant effect (MAVE). In the MSH2 deep mutational scan of Jia et al. 2021 the variant scores −3.662, in the normal range, and MaveDB's primary calibration gives that range an OddsPath of 0.043: MIS_FXN −4.0. SM 24 §2 works the same assay and calibration for another MSH2 missense change and reaches the same −4.0. REVEL 0.40 earns nothing, no splice change is predicted, and the variant is rarer in gnomAD than the DAFT allows. The total sits on the Benign line, so a weaker calibration of the same assay would make it Likely benign.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| MSH2 NM_000251.3:c.630G\>A (p.Met210Ile) | Lynch syndrome (MONDO:0005835), AD | PVS v25 tab; scores worked from SM 3–6, 19, 20, with SM 24 §2 for the assay (November 2026 review version) | PVS-V25-MSH2 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance and the transcript. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:7325](#r-HGNC-7325) or [\#/evidence/svcv4.record:MSH2-lynch-syndrome.epidemiology](#r-svcv4.record-MSH2-lynch-syndrome.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | -4.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | 0.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [POP_HMZ](#l-POP) | [POP](#l-POP) | count_times_points | not applicable |  |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
| [PFD](#l-PFD) | [Statement](#l-SVCV4) | select_one | -4.0 points | variantConsequence |
| [MIS](#l-MIS) | [PFD](#l-PFD) | sum_with_cap | -4.0 points |  |
| [MIS_PRD_FXN](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | -4.0 points |  |
| [MIS_PRD](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | product | 0.0 points |  |
| [MIS_PRD_INIT_INSILICO](#l-MIS) | [MIS_PRD](#l-MIS) | table_range_lookup | 0.0 points | inSilicoPrediction |
| [MIS_PRD_EXON_REL](#l-MIS) | [MIS_PRD](#l-MIS) | category_multiplier | not applicable |  |
| [MIS_FXN](#l-MIS) | [MIS_PRD_FXN](#l-MIS) | classify_and_combine | -4.0 points | functionalAssayResult |
| [MIS_INF](#l-MIS) | [MIS](#l-MIS) | sum_with_cap | no data |  |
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

HOD is POP's 0.0: CLN and LOC have no data. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the grpmax FAF in gnomAD v4.1, 4.37e−5 (South Asian), is 0.49 times the DAFT of 8.93e−5, under the 1.5-times line. POP_HMZ is not applicable: the MDE's penetrance is 0.4, not near 100%, and gnomAD has no homozygote.

### CLN: Clinical observations {#l-CLN}

The PVS tab gives no clinical data, so CLN is ND, with no sub-line run. POP_FRQ 0.0 leaves the frequency gate open.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the missense change to both MIS and SPL. Both are scored; PFD selects MIS, and its evidenceOutcome names it; SPL is not selected, because SM 6 keeps the amino acid score when the splice score is negative.

### MIS: A missense VBC {#l-MIS}

MIS_PRD_INIT is 0.0 (REVEL 0.40, band 0.291 to 0.644). Exon relevance is skipped for a score of 0 or below, so MIS_PRD_EXON_REL is NA. MIS_FXN is −4.0: the variant scores −3.662 in the MSH2 deep mutational scan, in the normal range, which the Scott calibration gives an OddsPath of 0.043. The assay measures loss of mismatch repair, the MDE's mechanism, at the amino acid level. MIS_PRD plus MIS_FXN is −4.0, inside the −8.0 to +6.0 cap. MIS_INF is ND: codon 210's other missense changes are one-star LB or VUS. −4.0, the PFD score.

### SPL: A VBC that acts by altering splicing {#l-SPL}

The variant is 15 nt from the end of exon 3. SpliceAI (largest delta 0.037) and Pangolin (0.028) predict no splice effect, the lower violet path: SPL_PRD_INIT −1.0. Exon relevance does not scale negative points, so SPL_PRD_EXON_REL is NA. SPL_SPA and SPL_INF are ND. SPL_FXN is NA: the MAVE expresses MSH2 from cDNA and cannot show a splice effect. −1.0, not kept.

## The variants section {#s-the-variants-section}

The VBC, as ClinVar-GKM 1.2 has it (release 2026-11-22): a VRS Allele. Its ClinGen Allele Registry id, CA039549, is not used as the Allele's id. No other variant is cited.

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
<td><a href="#r-ga4gh-VA.7rOh6ZeSceHLIewnHdE0SamVLOFcpxpe"><span class="cut" title="ga4gh:VA.7rOh6ZeSceHLIewnHdE0SamVLOFcpxpe">ga4gh:VA.7rOh6ZeSce…</span></a></td>
<td><a href="#r-svcv4.record-PVS-V25-MSH2.gnomad">svcv4.record:PVS-V25-MSH2.gnomad/focus</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.gnomad">svcv4.record:PVS-V25-MSH2.gnomad/subCohortFrequency/0/focus</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.gnomad">svcv4.record:PVS-V25-MSH2.gnomad/subCohortFrequency/1/focus</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.gnomad">svcv4.record:PVS-V25-MSH2.gnomad/subCohortFrequency/2/focus</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.gnomad">svcv4.record:PVS-V25-MSH2.gnomad/subCohortFrequency/3/focus</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.vep">svcv4.record:PVS-V25-MSH2.vep/value/variant</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.revel">svcv4.record:PVS-V25-MSH2.revel/focus</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.mave">svcv4.record:PVS-V25-MSH2.mave/focus</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.spliceai">svcv4.record:PVS-V25-MSH2.spliceai/focus</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.pangolin">svcv4.record:PVS-V25-MSH2.pangolin/focus</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript. No VCEP classification is cited, so there is no VCEP condition.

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
<td><a href="#r-HGNC-7325">HGNC:7325</a></td>
<td><a href="#r-svcv4.record-MSH2-lynch-syndrome.epidemiology">svcv4.record:MSH2-lynch-syndrome.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.vep">svcv4.record:PVS-V25-MSH2.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-MSH2.mave-calibration">svcv4.record:MSH2.mave-calibration/value/gene</a><br />
<a href="#r-svcv4.record-MSH2.clingen-dosage">svcv4.record:MSH2.clingen-dosage/value/gene</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0005835">MONDO:0005835</a></td>
<td><a href="#r-svcv4.record-MSH2-lynch-syndrome.epidemiology">svcv4.record:MSH2-lynch-syndrome.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-MSH2.clingen-dosage">svcv4.record:MSH2.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0000006">HP:0000006</a></td>
<td><a href="#r-svcv4.record-MSH2-lynch-syndrome.epidemiology">svcv4.record:MSH2-lynch-syndrome.epidemiology/value/modeOfInheritance</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000251.3">NM_000251.3</a></td>
<td><a href="#r-svcv4.record-PVS-V25-MSH2.vep">svcv4.record:PVS-V25-MSH2.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.revel">svcv4.record:PVS-V25-MSH2.revel/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.spliceai">svcv4.record:PVS-V25-MSH2.spliceai/transcriptVariationContext</a><br />
<a href="#r-svcv4.record-PVS-V25-MSH2.pangolin">svcv4.record:PVS-V25-MSH2.pangolin/transcriptVariationContext</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

The gnomAD v4.1 result from the PVS v25 tab's link, from the gnomAD browser API, 2026-11-27: 10 alleles in 1,613,900, all in exomes, 8 of them in the South Asian group, which sets the grpmax FAF. The exome FAF is given because it falls in the same band.

The DAFT calculator inputs, a gene–disease record every MSH2 Lynch syndrome classification can cite. The DAFT, 1/14 × 0.10 × 0.01 ÷ 0.4 × ½ = 8.93e−5 (monoallelic), stays on POP_FRQ's daft data item. The prevalence looks like a stand-in; see the questions.

The annotation behind variantConsequence. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown.

The REVEL score behind MIS_PRD_INIT_INSILICO. The version is a gap.

The VBC's score in the MSH2 deep mutational scan (Jia et al. 2021, PMID 33357406), from MaveDB. It is the measurement behind MIS_FXN; the calibration that turns it into points is a separate record.

**Note:** this is the first page whose functional result is a MAVE score.

The Scott calibration (Scott et al. 2022, PMID 36550560), MaveDB's primary calibration for the score set and the one the PVS tab names. A gene-level record: any MSH2 missense variant in this score set can cite it.

ClinGen's dosage curation of MSH2, the source for MIS_FXN's check that the assay fits the MDE's loss-of-function mechanism.

The SpliceAI deltas behind SPL_PRD_INIT: none above 0.037, under SM 6's 0.1 line for an unlikely splice change.

The Pangolin scores behind SPL_PRD_INIT, a second predictor agreeing with SpliceAI.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[MSH2 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, autosomal dominant (ClinGen Hereditary Cancer GCEP, 2022-06-20) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Likely benign (illustrative), −4.0 | Benign, −4.0 |
| Functional assay | FNC −4.0 on its own line, with FNC_ASY beneath it | MIS_FXN −4.0 inside MIS, with the MaveDB score as an ExperimentalVariantFunctionalImpactStudyResult and the calibration as its own record |
| [MIS](#l-MIS) | REVEL captured, MIS_PRD 0 beside FNC | −4.0: MIS_PRD 0.0 (REVEL 0.40) plus MIS_FXN −4.0; MIS_INF ND (codon 210's other missense changes are one-star LB or VUS) |
| [POP_FRQ](#l-POP) | 0 (illustrative) | 0.0: grpmax FAF 4.37e−5 (sas, 8 of 91,066 alleles) is 0.49 times the DAFT of 8.93e−5 |
| [POP_HMZ](#l-POP) | Not captured | NA: no homozygotes, and penetrance 0.4 is not near 100% |
| CLN, LOC | No lines ("none countable") | ND: no clinical data, diagnostic yield or relatives |
| [SPL](#l-SPL) | "No splicing impact" captured, not scored | −1.0 (violet path), scored and not kept; SPL_FXN NA |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **Worked answers.** SM 24 has no worked answer for this variant. SM 24 §2 works MSH2 c.1189C\>G for the same MDE with the same MaveDB score set and calibration, and this page follows it for MIS_PRD 0.0, MIS_FXN −4.0, the violet splice path (SPL −1.0 with SPL_FXN NA) and the choice of MIS over SPL. The scores with no worked analogue are POP_FRQ 0.0 (SM 3 Figure 1), CLN ND (SM 4), LOC ND (SM 5) and MIS_INF ND (SM 6 Figure 4, SM 19).
- The total is on the class line.\*\* SVCv4 puts Benign at −4.0 or below and Likely benign above −4.0 to −1.0 (manuscript, November 2026 review version, Table 1). At −4.0 the variant is Benign, and MIS_FXN supplies all of it. Any call that takes a point away gives Likely benign, which is what the older fixture had at the same −4.0.
- Which calibration (new).\*\* MaveDB holds eight calibrations of this score set. The page uses the one the PVS tab and SM 24 §2 name, the Scott calibration (urn:mavedb:calibration-28a6e100-…), which MaveDB marks primary: normal below 0, OddsPath 0.043, −4.0. The newest non-research calibration, the IGVF Coding Variant Focus Group's of 2026-10-21 (urn:mavedb:calibration-c076cfc8-…), gives the same normal range an OddsPath of 0.1086, labelled BS3 Moderate: −2.0, or −3.0 if the OddsPath is converted on the points scale; total −2.0 or −3.0, Likely benign, a class change. The ExCALIBR calibrations are marked research use only; the current one gives this score BS3 Supporting, −1.0, total −1.0, Likely benign. Should a page take MaveDB's primary calibration, the newest one, or the one the PVS tab names?
- OddsPath to points.\*\* SM 20 sends the analyst to MaveMD or a Brnich-style calculation but gives no conversion table, apart from its small-experiment lookup tables (Tables 1 and 2), which do not apply to a calibrated MAVE. SM 24 §2 converts 0.043 to −4.0. On the points scale (about 2.08 to the point), 0.043 is −4.3, inside the −4.0 band (0.0257 to 0.0535). The PVS tab's rounded 0.04 gives the same. The page writes the OddsPath and the points on the data item, with calibratedStrength as text. Should the item carry the band edges too?
- The functional records (new).\*\* The MaveDB score is an ExperimentalVariantFunctionalImpactStudyResult, as DYSF's assay is, with the score as functionalImpactScore and the score set as sourceDataSet. The calibration is a separate gene-level DataItem, functionalAssayCalibrationRecord, which any MSH2 variant in this score set can cite. MIS_FXN's functionalAssayResult item carries scoreSet, calibration, functionalScore, functionalClass, oddsPath, calibratedStrength, fidelityToMechanism and measuresVbcConsequence. DYSF's item uses assayType, result, controls and calibrationSource for a small experiment. New fields to ratify: scoreSet, calibration, functionalScore, functionalClass, oddsPath; the record fields functionalClasses, scoreBelow and scoreFrom.
- The calibration's disease.\*\* MaveDB records the Scott calibration against disease or disorder (MONDO:0000001), not Lynch syndrome, although its controls are Lynch syndrome variants (Scott et al. 2022). SM 20's second step asks whether the assay fits the MDE's mechanism; the page says yes, as SM 24 §2 does, from ClinGen's haploinsufficiency score of 3 and the assay's loss-of-function readout.
- SPL_FXN NA.\*\* As SM 24 §2 says, the assay expresses MSH2 from cDNA, so it cannot show a splice effect. The page codes SPL_FXN NA, as DYSF does. ND would give the same total. SM 24 §2 calls SPL_SPA NA in its text and ND in its summary; this page uses ND, since there are no splice data.
- The PVS tab's prevalence (flag).\*\* The PVS tab gives a prevalence of 1 in 14 and a locus heterogeneity of 0.01. 1 in 14 is not a Lynch syndrome prevalence; it may be a cancer figure put in its place. SM 24 §2 uses 1 in 280 and 0.20 for MSH2. The two pairs have the same product (1 in 1,400), so both give the same DAFT, 8.93e−5, and POP_FRQ 0.0. Mixing them changes the result: 1 in 280 with 0.01 gives a DAFT of 4.46e−6, the FAF is 9.8 times it, POP_FRQ −3.0 and a total of −7.0, still Benign. With the other PVS-tab inputs fixed, POP_FRQ reaches −1.0 only at a prevalence of 1 in 43 or less. The page records what the PVS tab gives.
- MIS_INF ND.\*\* ClinVar-GKM has three other missense changes at codon 210. c.628A\>G p.Met210Val (ClinVar 581322) is LB from Ambry and VUS from Labcorp; c.628A\>C p.Met210Leu (933663) is LB from Ambry and VUS from Labcorp; c.629T\>C p.Met210Thr (1752703) is VUS from Ambry. All are one star. SM 19 counts an informative variant only if it was classified under SVCv4 or is three- or four-star, so none counts, as the PVS tab says. Had Ambry's two LBs counted, Met to Val (Grantham 21) and Met to Leu (15) are both at least the VBC's Met to Ile (10), so SM 6's third row gives −1.0 and −1.0: MIS_INF −2.0, MIS −6.0, total −6.0, still Benign. No other change giving Ile (c.630G\>C or G\>T) is in ClinVar.
- The InSiGHT panels.\*\* The ClinGen InSiGHT Hereditary Colorectal Cancer/Polyposis VCEP (clinvar.submitter:508966) has no MSH2 classification in ClinVar-GKM (release 2026-11-22), only APC and MLH1. The older InSiGHT expert panel (clinvar.submitter:500189) has 641 MSH2 three-star classifications, none at codon 210 and none of the VBC. So there is no VCEP record of the VBC to leave out for circularity, and none to cite. ClinVar's two SCVs for the VBC are Benign (Labcorp, 2026-02-15) and LB (Ambry, 2024-05-01), both one star; MaveDB's ClinVar snapshot still shows VUS.
- MIS over SPL.\*\* SM 6's Figure 1 caption says to take the more positive of the two paths; its text, and SM 24 §2, say a negative splice score yields to the amino acid path. The page follows the text: MIS −4.0 is kept over SPL −1.0. Taking the more positive score would give −1.0, Likely benign. This is the first page where the two readings differ: on every earlier page with a negative SPL, MIS was the same or higher.
- Distance to the splice site.\*\* c.630 is 15 nt from the end of exon 3 (c.645), outside the usual splice region. SpliceAI scores the exon 3 donor at 0.999 with or without the change, and its largest delta is a 0.037 donor gain 139 nt upstream; Pangolin's largest is 0.028. Both are under SM 6's 0.1 line for unlikely, so the violet path applies: SPL_PRD_INIT −1.0.
- CLN and LOC ND.\*\* The PVS tab gives no clinical data, so CLN is ND with no sub-line run, as on AIPL1. SM 24 §2 writes LOC as not evaluated (NE); the pages use ND. POP_FRQ 0.0 leaves the frequency gate open.
- POP_HMZ.\*\* gnomAD has no homozygote. SM 3 Table 7 counts homozygotes for an AD MDE only when the age-matched penetrance is near 100%, so the line is NA, as on TNNI3.
- Predictor chosen in advance.\*\* The PVS tab gives REVEL only; Ensembl VEP's REVEL plugin gives the same 0.40. VEP's SIFT (0.4, tolerated) and PolyPhen (0.03, benign) are not calibrated under SM 6 and are left out.
- Penetrance qualifier.\*\* 0.4 is entered as Typified by moderate penetrance (HP:4000159), which HPO defines as 20% to under 80%, as for TNNI3 and MYH7.
- sumed, not stated in the sources: the points for OddsPath 0.043 (taken from SM 24 §2); that the assay's readout fits Lynch syndrome's mechanism (MaveDB records the calibration for disease in general). Looked up: the MaveDB score, score set and calibrations (MaveDB API); the Jia 2021 and Scott 2022 PubMed records; gnomAD v4.1 counts, FAF and coverage (gnomAD browser API); SpliceAI and Pangolin (Broad SpliceAI Lookup); VEP and REVEL (Ensembl 116); ClinGen dosage and gene-disease validity; the VBC's VRS Allele and the codon 210 SCVs (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the gene-disease validity record. Not in the sources, so left out: any affected or unaffected individual, MSH2's diagnostic yield, relatives, splice assays, the REVEL version and the source of each DAFT input.
