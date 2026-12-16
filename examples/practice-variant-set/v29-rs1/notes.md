# V29 RS1 exon 2 deletion

Pathogenic at +11.0: HOD +1.0 (POP 0.0, CLN +1.0, LOC no data) and PFD +10.0 (NUL, at its +10 cap). There is no SM 24 worked answer, so every score is worked from the SM rules (November 2026 review version) and needs checking. This is the first exon-deletion page with known breakpoints and the first hemizygous proband. Losing exon 2 shifts the frame and puts a stop at codon 19 in exon 3, so SM 13's orange path gives +6.0. The three LoF variants the X-linked Inherited Retinal Disease VCEP classified in exon 2 add +4.0. One of them is LP on predictive evidence alone, and the PVS tab says to count it; without it the total is +10.0, still Pathogenic. The open questions say where RS1 bears on the earlier pages.

<div class="tablewrap">

| Variant | MDE | Source | PVS id |
|----|----|----|----|
| RS1 NM_000330.4:c.53-713_78+266del (exon 2 deleted; p.(Ala18GlyfsTer2)) | X-linked retinoschisis (MONDO:0010725), XL | PVS v29 tab; scores worked from SM 3–5, 13, 18, 19 (November 2026 review version) | PVS-V29-RS1 |

</div>

## The bundle {#s-the-bundle}

The example is one JSON bundle with four sections, each keyed by id. variants holds the VBC and every other variant the evidence names. concepts holds the gene, the MDE, the mode of inheritance, the transcript and the condition the VCEP classified the other variants for. evidence holds every record that may be referenced. classification holds the Statement; a bundle with one classification has one entry. Everything else points into the bundle with a JSON Pointer from its root, such as [\#/concepts/HGNC:10457](#r-HGNC-10457) or [\#/evidence/svcv4.record:RS1-X-linked-retinoschisis.epidemiology](#r-svcv4.record-RS1-X-linked-retinoschisis.epidemiology), so a gene, MDE or variant used in several places is written once and each use can be traced. Ids used as keys avoid / and ~, so pointers need no escaping.

## The tree at a glance {#s-the-tree-at-a-glance}

Each row is a line in the tree, in order. Under names the line it sits in. Lines that did not run (other case types, families and codes) are left out.

<div class="tablewrap">

| Code | Under | Pattern | Score | Data items |
|----|----|----|----|----|
| [Statement (SVCV4)](#l-SVCV4) | — | sum_then_classify | +11.0 points |  |
| [HOD](#l-HOD) | [Statement](#l-SVCV4) | sum_with_cap | +1.0 points |  |
| [POP](#l-POP) | [HOD](#l-HOD) | sum_with_cap | 0.0 points |  |
| [POP_FRQ](#l-POP) | [POP](#l-POP) | range_lookup | 0.0 points | alleleFrequency, daft |
| [CLN](#l-CLN) | [HOD](#l-HOD) | sum_with_cap | +1.0 points |  |
| [CLN_AFF](#l-CLN) | [CLN](#l-CLN) | sum_with_cap | +1.0 points |  |
| [CLN_AFF_MONO_SPEC_EXCL](#l-CLN) | [CLN_AFF](#l-CLN) | count_times_points | +1.0 points | affectedCaseObservation |
| [LOC](#l-LOC) | [HOD](#l-HOD) | sum_with_cap | no data |  |
| [LOC_PHE](#l-LOC) | [LOC](#l-LOC) | range_lookup | no data |  |
| [LOC_SEG](#l-LOC) | [LOC](#l-LOC) | sum_with_cap | no data |  |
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

HOD sums its three families: POP 0.0, CLN +1.0 and LOC no data, for +1.0. Each family's line is shown in its own section below.

### POP: Population data {#l-POP}

POP_FRQ scores 0.0: the deletion is absent from gnomAD v4.1's SV and exome CNV sets, below the binned DAFT of 0.00025 (SM 3's X-linked male table, 1 in 5,000, 80%), as the PVS tab instructs. With no call there are no hemizygotes, so no POP_HMZ line runs.

### CLN: Clinical observations {#l-CLN}

One hemizygous male: retinoschisis by age 13 with reduced visual acuity and retinal detachment, exome tested with no other candidate. An affected XY proband is counted on SM 4 Table 1, and the PVS tab places the phenotype as SPECIFIC with all relevant genes tested: +1.0.

### LOC: Locus data {#l-LOC}

The PVS tab gives no diagnostic yield and no relatives, so LOC_PHE and LOC_SEG are ND, and so is LOC.

## PFD: predictive and functional data {#l-PFD}

variantConsequence routes the exon 2 deletion to SM 13: one gene, not the whole gene, first coding exon kept, frame shifted. NMD is predicted, so it reaches NUL rather than CDS; the PVS tab says no SPL workflow is needed. The NUL line is shown in its own section below.

### NUL: A null VBC: the protein is lost {#l-NUL}

Exon 2 is 26 nt, so losing it shifts the frame and puts a stop at codon 19, in exon 3 of 6, well before the last exon junction: NMD is predicted, SM 13's orange path, NUL_PRD_INIT +6.0. LoF is established and RS1 has one protein-coding transcript, so × 1.0. NUL_FXN is ND. NUL_INF +4.0 for the VCEP's three nonsense variants in exon 2: c.61G\>T P (+2.0), c.68C\>A P (+1.0), c.76G\>T LP (+1.0). +10.0, at NUL's cap, the PFD score.

## The variants section {#s-the-variants-section}

The VBC as ClinVar-GKM 1.2 has it (release 2026-11-22): ClinVar's CategoricalVariant clinvar:1048161, with a DefiningLocationConstraint and a CopyChangeConstraint (loss), and one member, a VRS CopyNumberChange with an exact location. The constraint points to the member's location rather than repeating it. The ClinGen Allele Registry id, CA2499226544, is a closeMatch. The three informative variants are ClinVar CategoricalVariants, each with its member Allele.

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
<td><a href="#r-clinvar-1048161">clinvar:1048161</a></td>
<td><a href="#r-svcv4.record-PVS-V29-RS1.gnomad-sv">svcv4.record:PVS-V29-RS1.gnomad-sv/focus</a><br />
<a href="#r-svcv4.record-PVS-V29-RS1.vep">svcv4.record:PVS-V29-RS1.vep/value/variant</a><br />
<a href="#r-svcv4.record-RS1.transcripts">svcv4.record:RS1.transcripts/value/variant</a><br />
<a href="#l-SVCV4">Statement/proposition/subject</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-CX.hKPSIcvx_EZc5v1j4gylFpVuqcf2swpr"><span class="cut" title="ga4gh:CX.hKPSIcvx_EZc5v1j4gylFpVuqcf2swpr">ga4gh:CX.hKPSIcvx_E…</span></a></td>
<td><a href="#r-clinvar-1048161">clinvar:1048161/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-4279570">clinvar:4279570</a></td>
<td><a href="#r-clinvar.submission-SCV006555208.1">clinvar.submission:SCV006555208.1/proposition/subject</a><br />
<a href="#l-NUL">NUL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.wgYZpitBE09J_GDj2z3zf5cpnSH8cUCu"><span class="cut" title="ga4gh:VA.wgYZpitBE09J_GDj2z3zf5cpnSH8cUCu">ga4gh:VA.wgYZpitBE0…</span></a></td>
<td><a href="#r-clinvar-4279570">clinvar:4279570/constraints/0/allele</a><br />
<a href="#r-clinvar-4279570">clinvar:4279570/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-99020">clinvar:99020</a></td>
<td><a href="#r-clinvar.submission-SCV006081023.1">clinvar.submission:SCV006081023.1/proposition/subject</a><br />
<a href="#l-NUL">NUL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.IyzmVBnxn_IMry6E86plA-FI5YMjYcML"><span class="cut" title="ga4gh:VA.IyzmVBnxn_IMry6E86plA-FI5YMjYcML">ga4gh:VA.IyzmVBnxn_…</span></a></td>
<td><a href="#r-clinvar-99020">clinvar:99020/constraints/0/allele</a><br />
<a href="#r-clinvar-99020">clinvar:99020/members/0</a></td>
</tr>
<tr>
<td><a href="#r-clinvar-99021">clinvar:99021</a></td>
<td><a href="#r-clinvar.submission-SCV006080973.1">clinvar.submission:SCV006080973.1/proposition/subject</a><br />
<a href="#l-NUL">NUL_INF_PLP › informativeVariant/value/variant</a></td>
</tr>
<tr>
<td><a href="#r-ga4gh-VA.uOhZjzXpmKMG2fE9Nmlg-54kOLVHdWTa"><span class="cut" title="ga4gh:VA.uOhZjzXpmKMG2fE9Nmlg-54kOLVHdWTa">ga4gh:VA.uOhZjzXpmK…</span></a></td>
<td><a href="#r-clinvar-99021">clinvar:99021/constraints/0/allele</a><br />
<a href="#r-clinvar-99021">clinvar:99021/members/0</a></td>
</tr>
</tbody>
</table>

</div>

## The concepts section {#s-the-concepts-section}

The gene, the MDE, the mode of inheritance and the transcript, plus ClinVar's Juvenile retinoschisis (clinvar.trait:6163, MedGen C3714753), the condition the VCEP classified for. ClinVar relates it to the MDE, MONDO:0010725, only as a relatedMatch. For the gene, ClinVar-GKM codes ncbigene:6247; the mode of inheritance is the same HPO term.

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
<td><a href="#r-HGNC-10457">HGNC:10457</a></td>
<td><a href="#r-svcv4.record-RS1-X-linked-retinoschisis.epidemiology">svcv4.record:RS1-X-linked-retinoschisis.epidemiology/value/gene</a><br />
<a href="#r-svcv4.record-PVS-V29-RS1.vep">svcv4.record:PVS-V29-RS1.vep/value/transcriptConsequences/0/gene</a><br />
<a href="#r-svcv4.record-RS1.transcripts">svcv4.record:RS1.transcripts/value/gene</a><br />
<a href="#r-svcv4.record-RS1.protein-features">svcv4.record:RS1.protein-features/value/gene</a><br />
<a href="#r-svcv4.record-RS1.clingen-dosage">svcv4.record:RS1.clingen-dosage/value/gene</a><br />
<a href="#r-clinvar.submission-SCV006555208.1">clinvar.submission:SCV006555208.1/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV006081023.1">clinvar.submission:SCV006081023.1/proposition/geneContextQualifier</a><br />
<a href="#r-clinvar.submission-SCV006080973.1">clinvar.submission:SCV006080973.1/proposition/geneContextQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/geneContextQualifier</a></td>
</tr>
<tr>
<td><a href="#r-MONDO-0010725">MONDO:0010725</a></td>
<td><a href="#r-svcv4.record-RS1-X-linked-retinoschisis.epidemiology">svcv4.record:RS1-X-linked-retinoschisis.epidemiology/value/condition</a><br />
<a href="#r-svcv4.record-RS1.clingen-dosage">svcv4.record:RS1.clingen-dosage/value/condition</a><br />
<a href="#l-SVCV4">Statement/proposition/object</a></td>
</tr>
<tr>
<td><a href="#r-HP-0001417">HP:0001417</a></td>
<td><a href="#r-svcv4.record-RS1-X-linked-retinoschisis.epidemiology">svcv4.record:RS1-X-linked-retinoschisis.epidemiology/value/modeOfInheritance</a><br />
<a href="#r-clinvar.submission-SCV006555208.1">clinvar.submission:SCV006555208.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV006081023.1">clinvar.submission:SCV006081023.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#r-clinvar.submission-SCV006080973.1">clinvar.submission:SCV006080973.1/proposition/modeOfInheritanceQualifier</a><br />
<a href="#l-SVCV4">Statement/proposition/modeOfInheritanceQualifier</a></td>
</tr>
<tr>
<td><a href="#r-NM_000330.4">NM_000330.4</a></td>
<td><a href="#r-svcv4.record-PVS-V29-RS1.vep">svcv4.record:PVS-V29-RS1.vep/value/transcriptConsequences/0/transcript</a><br />
<a href="#r-svcv4.record-RS1.transcripts">svcv4.record:RS1.transcripts/value/transcripts/0/refseq</a><br />
<a href="#l-SVCV4">Statement/proposition/transcriptQualifier</a><br />
<a href="#l-PFD">PFD › variantConsequence/value/transcript</a></td>
</tr>
<tr>
<td><a href="#r-clinvar.trait-6163">clinvar.trait:6163</a></td>
<td><a href="#r-clinvar.submission-SCV006555208.1">clinvar.submission:SCV006555208.1/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV006081023.1">clinvar.submission:SCV006081023.1/proposition/object</a><br />
<a href="#r-clinvar.submission-SCV006080973.1">clinvar.submission:SCV006080973.1/proposition/object</a></td>
</tr>
</tbody>
</table>

</div>

## The evidence section {#s-the-evidence-section}

Proband 1: a hemizygous male diagnosed with retinoschisis by age 13, with reduced visual acuity, schisis and retinal detachment, found by exome sequencing with no other candidate variant. Sex is the HL7 sex parameter; the age is the age by which he was diagnosed, in the case model's Age shape with the PVS tab's words in raw. Zygosity is GENO's hemizygous. The record holds facts only; phenotype specificity and testing extent are judged on the line's data item. An attribute left out means the curator did not find or report it: the PVS tab gives no current age, relatives, or whether a non-genetic cause was excluded.

**Note:** CaseObservation is **not a VA-Spec 1.1.0 class**. It is presumed to be added as a new InformationEntity class in a VA-Spec version after 1.1.0.

The gnomAD query for a 1 kb deletion: the SV set, not the short-variant set, which cannot call it. The PVS tab says absent. From the gnomAD browser API, 2026-11-27; gnomAD gives no allele number for a variant it does not call, so locusCount is a placeholder. The description says what lies nearby.

The DAFT binning inputs, a gene–disease record every RS1 classification for X-linked retinoschisis can cite. SM 3's male table gives 0.00025 for 1 in 5,000 males at 80% penetrance; the value stays on POP_FRQ's daft data item.

The annotation behind variantConsequence and proteinConsequencePrediction. Release 116 from Ensembl's REST service; only the MANE Select transcript is shown. VEP calls the loss of both splice sites but gives no protein change; the stop was placed from the Ensembl CDS and matches the PVS tab's p.(Ala18GlyfsTer2).

The transcript facts behind transcriptRelevance: RS1's one protein-coding transcript in Ensembl 116, the MANE transcript, which holds exon 2 and exon 3.

The protein facts behind alternativeStart: the next in-frame ATG is codon 148, after the signal peptide and inside the discoidin domain, so no rescue is predicted.

ClinGen's dosage curation of RS1, the source for PRD_MECH_EXON_REL's Established LoF mechanism. ClinGen names the MDE itself, MONDO:0010725.

The VCEP's classification of c.61G\>T p.Gly21Ter, Pathogenic, three stars, as ClinVar-GKM 1.2 has it, on PVS1, PM2_Supporting and PP4 (a proband with schisis and reduced acuity before age 13). NUL_INF counts it and the next two: SCV006081023.1 for c.68C\>A p.Ser23Ter (P: PVS1, PS4_Supporting, PM2_Supporting) and SCV006080973.1 for c.76G\>T p.Glu26Ter (LP: PVS1, PM2_Supporting). None uses the VBC.

Same shape as clinvar.submission:SCV006555208.1.

Same shape as clinvar.submission:SCV006555208.1.

Not yet drafted. These stay as placeholder strings in hasEvidence and sourceRecords until each gets an evidence entry:

<div class="tablewrap">

| Record | Type | What it gives |
|----|----|----|
| \[RS1 gene-disease validity record\] | Svcv4GeneDiseaseValidityRecord | Definitive, X-linked (ClinGen Retina GCEP, 2020-12-18) |

</div>

## Changes from the older fixture {#s-changes-from-the-older-fixture}

<div class="tablewrap">

| What | Older fixture | This draft |
|----|----|----|
| Class and total | Pathogenic (illustrative), +7.0 | Pathogenic, +11.0 |
| VBC | Placeholder CAID as a VRS Allele | ClinVar-GKM's CategoricalVariant clinvar:1048161, with a CopyNumberChange member |
| Mode of inheritance | XLR | XL (HP:0001417 X-linked inheritance), as the PVS tab, the VCEP's records and ClinGen's validity curation give it |
| [POP_FRQ](#l-POP) | 0, binning approach, no DAFT value | 0.0: absent from gnomAD v4.1 SVs and exome CNVs; DAFT 0.00025 from SM 3's X-linked male table (1 in 5,000, 80%) |
| [CLN_AFF](#l-CLN) | +2.0, hemizygous male | +1.0: one hemizygous male, SPECIFIC, exome (SM 4 Table 1) |
| [NUL](#l-NUL) | +4.0, NUL_PRD only | +10.0: NUL_PRD +6.0 (SM 13 orange path, × 1.0) and NUL_INF +4.0 (c.61G\>T P, c.68C\>A P, c.76G\>T LP) |
| [LOC](#l-LOC) | Not encoded | ND |
| Line shape | Codes as outcomes, flat lines | Codes on specifiedBy, HOD and PFD on the Statement, full tree to the leaves |

</div>

## Open questions {#s-open-questions}

- **No worked answer.** Every score on this page comes from reading the SMs, not from SM 24. The ones most worth checking: NUL_PRD_INIT +6.0 (SM 13 orange path), NUL_INF +4.0 (SM 13 and SM 19), PRD_MECH_EXON_REL × 1.0 (SM 18), CLN_AFF_MONO_SPEC_EXCL +1.0 (SM 4 Table 1) and the binned DAFT (SM 3 Table 3).
- The VBC is a CopyNumberChange (affects USH2A).\*\* ClinVar-GKM 1.2 has the VBC as clinvar:1048161, a CategoricalVariant (CategoricalCnvChange) whose one member is the CopyNumberChange ga4gh:CX.hKPSIcvx_EZc5v1j4gylFpVuqcf2swpr, copy change loss. Unlike USH2A's, its location has exact ends (start 18,657,377, end 18,658,382, interbase), matching the ClinGen Allele Registry's CA2499226544; the digests were checked. ClinVar-GKM has no VRS Allele for it, although a deletion with known breakpoints could be one (VEP's −4 offset says it can slide 4 bp, so a normalized Allele would cover a wider span). The page uses ClinVar-GKM's records as given, with the CategoricalVariant as subject, as USH2A does. Should a precise deletion be a VRS Allele instead? The copyNumberChange table is not in the 1.2 parquet set here, so the member is rebuilt from the variation record.
- NUL_INF: which exon (conflict with SM 13).\*\* SM 13's orange path counts P/LP variants whose PTC is in the same exon as the VBC's PTC. The VBC's stop is at codon 19 in exon 3; the three variants the PVS tab counts are nonsense variants in exon 2, so their PTCs are in exon 2. The next sentence of SM 13 widens this to other deletions of the same exon and to nonsense or frameshift variants whose PTC is likewise NMD-inducing. The page follows the PVS tab. Under the strict reading the exon 2 variants drop out and the VCEP's P variants with a stop in exon 3 come in: the nonsense variants c.98G\>A, c.103C\>T and c.149G\>A, not checked for circularity (the frameshifts c.96dup and c.97del stop in exon 4). Three P give NUL_INF +4.0 again and NUL stays at its +10 cap, so the total is +11.0 either way. The VCEP's exon 2 splice variants (c.53-1G\>A P, c.78+1G\>A P, c.78+5G\>A LP) are not counted: they act through splicing, and NUL is at its cap regardless.
- c.76G\>T is LP on predictive evidence (conflict with SM 19).\*\* The VCEP classifies c.76G\>T LP on PVS1 and PM2_Supporting; it notes one proband but PS4 was not met, so no clinical code was applied. SM 19 says not to count an LP informative variant whose classification rests on predictive data alone. The PVS tab says to assume clinical data were present for the VCEP's variants, so the page counts it, with predictiveEvidenceOnly true and a new countedReason attribute. Not counted: NUL_INF +3.0, NUL +9.0, total +10.0 (still Pathogenic, on the line). The two P variants carry clinical codes (c.61G\>T PP4, c.68C\>A PS4_Supporting).
- Circularity (checked, passed).\*\* All three are the VCEP's, three stars, for Juvenile retinoschisis (MedGen C3714753, submitted with a MONDO:0010725 xref; ClinVar maps it to the MDE only as a relatedMatch). Their summaries cite PMIDs 15932525, 9618178 and 35456481, and none uses the VBC, which the VCEP's own record ties to PMID 33546218. circularityChecked is true on all three.
- The VCEP's own classification of the VBC.\*\* The VCEP classified the deletion Likely Pathogenic (SCV006081021.1, evaluated 2025-05-19) on PVS1 and PM2_Supporting, with one proband not enough for PS4 and segregation through one meiosis left unscored. It is left out of the evidence, as on HNF4A and F8, since citing it would be circular. Is the PVS tab's proband the VCEP's proband? The PVS tab does not say.
- NMD with a stop at codon 19.\*\* The new stop is 81 nt into the CDS. SM 13 applies the 50 nt rule, which predicts NMD here, and SM 8 and SM 9 note that PTCs close to the start may escape NMD but set no standard for it. The page takes NMD as predicted, as the PVS tab does. The next in-frame ATG is codon 148, past the signal peptide and inside the discoidin domain, so a restarted protein could not be secreted and no rescue is predicted. If NMD escape were assumed, SM 13's violet path (CDS) would apply; its initial points table (Figure 8) is an image and was not checked, but at +6.0 the CDS caps would give the same +10.0.
- SPL not run.\*\* The PVS tab says the SPL workflow is not needed. SM 13 sends a deletion flanking a single exon-intron boundary to SM 11; this one removes both splice sites and the whole exon, so SM 13 applies and PFD has one candidate, NUL. Skipping exon 2 and deleting it give the same transcript.
- Exon relevance All.\*\* RS1 has one protein-coding transcript in Ensembl 116, the MANE transcript, and it holds both exon 2 and exon 3 (where the PTC falls; SM 18 asks about both). The other model, ENST00000476595, has no CDS. Exon 2 also holds VCEP P variants, which SM 18 says removes any need to reduce. GTEx was not checked. With Most (× 0.5), NUL_PRD would be +3.0 and the total +8.0 (Likely pathogenic).
- CLN_AFF row.\*\* The PVS tab says the RS1 VCEP treats this phenotype as SPECIFIC, all relevant genes tested, with no other variant of interest. SM 4 Table 1's +1.0 row also needs a non-genetic cause to be unlikely, which the PVS tab does not state (as on ATXN7L3). The page follows the PVS tab. Under the +0.5 row the total is +10.5 (Pathogenic). Together with dropping c.76G\>T it is +9.5 (Likely pathogenic): the only combination of these calls that changes the class.
- Hemizygous on Table 1 (new).\*\* SM 4 counts an affected XY proband on Table 1 whatever the X-linked pattern. The item's zygosity is hemizygous (GENO:0000134); the case record carries the HL7 sex parameter male-typical, as DICER1 and PTEN carry female-typical. The older fixture's open question (sex M, zygosity HEMI) is answered this way.
- Age at diagnosis (affects DICER1, PTEN).\*\* The PVS tab says the proband was diagnosed by age 13; it gives no current age. The case record uses the Age shape (value 13, unit YEAR) with the PVS tab's words in raw, and no qualifier, since AgeQualifier has no "at or before" (LT is strictly under). It is an age at diagnosis, not the age at testing that DICER1 and PTEN record. Use an ageAtDiagnosis attribute, or qualifier LT?
- POP binning table (X-linked; affects F8).\*\* The PVS tab names SM 3's male table (sex-specific prevalence) at 1 in 5,000 and 80%: DAFT 0.00025. SM 3 says to take the lower penetrance bin near a boundary; the 50% column gives 0.0004. The variant is absent, so POP_FRQ is 0.0 either way. F8 used the dominant combined table; RS1 uses the male one.
- Absent from which gnomAD? (new).\*\* The short-variant callset cannot call a 1 kb deletion, so the absence is from the gnomAD v4.1 SV set (genomes only) and the exome CNV set. The SV set has no deletion of exon 2; the nearest local call (215 bp, intron 2, filtered) misses the exon. The page's record cites the SV set, with exon 2's short-variant coverage (exome mean 24.2, 73% over 20x; genome 23.4, 59%) under qualityMeasures. locusCount stays a placeholder. Is an SV set of about 63,000 genomes enough to call the variant absent, and should the CNV set have its own record?
- POP_HMZ left out (as on F8).\*\* No gnomAD call means no hemizygotes, so the line is left out.
- Mode of inheritance (affects F8).\*\* Written XL with HP:0001417, as on F8: the PVS tab, the VCEP's records and ClinGen's validity curation (Definitive, Retina GCEP, 2020-12-18) all say X-linked. The older fixture said XLR. For a male proband SM 3's table and SM 4's Table 1 are the same either way.
- LOC ND.\*\* The PVS tab gives no diagnostic yield and no relatives. RS1 is the only gene for X-linked retinoschisis, so a yield in clinically diagnosed males would likely be high; at the \>82% band LOC_PHE would be +4.0 and the total +15.0. Not scored.
- Penetrance qualifier.\*\* 0.80 is entered as Typified by high penetrance (HP:4000158), as on NF1 and LDLR.
- Page-made names.\*\* NUL_INF_PLP is reused from HNF4A. New data-item fields: ptcCodon, predictedProtein, alternativeStart.codon and rescuePredicted, wholeGene, firstCodingExonDeleted and countedReason; binningTable is F8's.
- sumed, not stated in the sources: the HPO codes ("visual acuity impairment" as Reduced visual acuity, "schisis" as Retinoschisis); the HL7 sex code; that the 13 is an age at diagnosis; where the new stop falls (codon 19, exon 3, worked from the Ensembl CDS). Looked up: gnomAD v4.1 SVs, exome CNVs and short-variant coverage (gnomAD browser API); VEP, transcripts and CDS (Ensembl 116); UniProt features; ClinGen dosage and gene-disease validity; the CAID's coordinates (ClinGen Allele Registry); the VBC's CategoricalVariant, the VRS Alleles and the VCEP SCVs with their evidence summaries (ClinVar-GKM 1.2, release 2026-11-22). Left as placeholders: the case report, the allele number, the gene-disease validity record. Not in the sources, so left out: the proband's current age, whether a non-genetic cause was excluded, relatives, a diagnostic yield, and any functional data.
