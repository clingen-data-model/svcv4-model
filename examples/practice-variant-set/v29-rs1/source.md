# V29: RS1 — source capture

Verbatim transcription of the **v29-rs1** tab of the Practice Variant Set
spreadsheet. Nothing here is interpreted; the encoded example is
[`bundle.json`](bundle.json), described in [`notes.md`](notes.md).

- Source tab: [v29-rs1 ↗](https://docs.google.com/spreadsheets/d/1cxgrH3EZKFLBkUvCRbYdm7evP_vSXApB9_UWgeDT6SI/edit?gid=616889408#gid=616889408)
- PVS id: `PVS-V29-RS1`


## Variant Data
- **Gene:** RS1
- **Variant:** NM_000330.4:c.53-713_78+266del   Due to limitations, the HGVS expression will not populate in the calculator
- p.?
- **CAID:** CA2499226544
- **gnomAD:** absent

## Disease Data
- X-linked retinoschisis
- MONDO:0010725
- LoF is an established mechanism of disease for RS1-related X-linked retinoschisis
- MOI: X-linked inheritance

## Pop Frequency Data
- The "Disease Allele Frequency Threshold - Binning Approach" can be used for this variant - click "Use Binning Approach" in the "Workflow for Population Frequency" section
- Using table "X-LINKED DOMINANT OR RECESSIVE - MALE (sex-specific prevalence)", you can assume 1/5000 prevalence and 80% penetrance

## Variant Impact Data
- NM_000330.4:c.53-713_78+266del is a deletion that starts in intron 1, includes all of exon 2, and ends in intron 2
- Exon 2 is out of frame and would be expected to result in p.(Ala18GlyfsTer2)
- Restricting to just VCEP variants, there are 2 Pathogenic and 1 Likely pathogenic LoF variant in this exon
- (Since from VCEP okay to assume clinical data were present for these variants)
- This deletion does remove the acceptor and donor for exon 2 which would also result in exon skipping
- Completion of SPL workflow is not required for this variant type

## Clinical Data
- **Proband 1: Variant identified in the hemizygous state in a male proband diagnosed with retinoschisis by the age of 13 with visual acuity impairment, schisis, and retinal detachment; proband tested via exome and no other candidate variants identified:**  Notes: According to RS1 VCEP, this phenotype can be considered in "Phenotype SPECIFIC for gene AND all relevant genes for disorder tested AND with no other variant of interest"
