# V6: NF1 — source capture

Verbatim transcription of the **v6-nf1** tab of the Practice Variant Set
spreadsheet. Nothing here is interpreted; the encoded example is
[`bundle.json`](bundle.json), described in [`notes.md`](notes.md).

- Source tab: [v6-nf1 ↗](https://docs.google.com/spreadsheets/d/1cxgrH3EZKFLBkUvCRbYdm7evP_vSXApB9_UWgeDT6SI/edit?gid=1040336969#gid=1040336969)
- PVS id: `PVS-V6-NF1`


## Variant Data
- **Gene:** NF1
- **Variant:** NM_001042492.3:c.3496G>C
- NP_001035957.1:p.Gly1166Arg
- **CAID:** CA398989536
- *Variant is absent from gnomAD: https://gnomad.broadinstitute.org/region/17-31232861-31232901?dataset=gnomad_r4

## Disease Data
- neurofibromatosis type 1
- MONDO:0018975
- Loss of function is an established disease mechanism
- https://search.clinicalgenome.org/kb/genes/HGNC:7765
- MOI: AD

## Pop Frequency Data
- https://www.cardiodb.org/allelefrequencyapp/
- **Prevalence Estimate:** 1 in 2600
- **Allelic Heterogeneity:** 0.06
- **Genetic (Locus) Heterogeneity:** 1.00
- **Penetrance:** 0.80

## Variant Impact Data
- Missense evidence:
- Bayesdel score: 0.05
- REVEL: 0.51
- Splicing evidence:
- Variant occurs in the last base of exon 26 of 57
- SpliceAI predicts loss of donor at this site
- Predicted to result in skipping of this out of frame exon
- Informative variants:
- See screenshot from ClinVar to the right
- Assume all have the same predicted splicing impact as VBC
- Two example are show further right - same SpliceAI score as VBC (0.76)

## Clinical Data
- **Proband Data:**   Additional Details
- **Proband 1: clinical diagnosis of NF1 (CAL spots, axillary freckling, and neurofibromas); confirmed de novo (parental relationships confirmed):**   These features would fit in the "Phenotype SPECIFIC for gene and all relevant genes for disorder tested, with no other variant of interest" for proband counting and de novo
- **Proband 2: Multiple neurofibromas, no other details:**   These features would fit in "Phenotype CONSISTENT with gene and all relevant genes for disorder tested, with no other variant of interest"
- **Proband 3: Multiple CALMs, inguinal freckling, Lisch nodules:**   These features would fit in the "Phenotype SPECIFIC for gene and all relevant genes for disorder tested, with no other variant of interest"
- **for LOC_PHE, assume that a clinical diagnosis of NF1  is in the >82% diagnostic yield bucket
