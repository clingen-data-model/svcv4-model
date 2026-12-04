# V21: ANO5 — source capture

Verbatim transcription of the **v21-ano5** tab of the Practice Variant Set
spreadsheet. Nothing here is interpreted; the encoded example is
[`bundle.json`](bundle.json), described in [`notes.md`](notes.md).

- Source tab: [v21-ano5 ↗](https://docs.google.com/spreadsheets/d/1cxgrH3EZKFLBkUvCRbYdm7evP_vSXApB9_UWgeDT6SI/edit?gid=870504889#gid=870504889)
- PVS id: `PVS-V21-ANO5`


## Variant Data
- **Gene:** ANO5
- **Variant:** NM_213599.3:c.139-1del
- p.?
- **CAID:** CA10605474
- **gnomAD:** https://gnomad.broadinstitute.org/variant/chr11-22218244-AG-A?dataset=gnomad_r4

## Disease Data
- autosomal recessive limb-girdle muscular dystrophy
- MONDO:0015152
- LoF is an established mechanism of disease for ANO5-related autosomal recessive limb-girdle muscular dystrophy
- MOI: Autosomal Recessive

## Pop Frequency Data
- https://www.cardiodb.org/allelefrequencyapp/
- **Prevalence Estimate:** 1 in 50,000 (remember to select biallelic)
- **Allelic Heterogeneity:** 0.20
- **Genetic (Locus) Heterogeneity:** 0.25
- **Penetrance:** 0.85

## Variant Impact Data
- Exon 4 is present in the MANE Select transcript
- Exon 4 has variable expression across tissues but is highly expressed in skeletal muscle
- SpliceAI prediction is just above >0.20 threshold suggested for predicted impact to splicing
- Loss of exon 4 acceptor would be expended to result in skipping of exon 4
- Exon 4 is inframe and 13 AAs in length p.Pro47_Met60del
- Loss of this exon would remove ~1.5% of the protein (13/913)
- Exon 4 encodes part of the cytoplasmic region
- There are only 2 P/LP variants in this exon (ClinVar screenshot at right)
- One is a nonsense variant which would not be informative for if this exon codes a critical region
- However the other is a missense variant with supporting clinical data
- https://www.ncbi.nlm.nih.gov/clinvar/variation/197402/
- As there is evidence of P/LP missense variants in this exon, this could be considered under:
- "Removes/alters >10% of protein OR
- Removes/alters a functional domain with some evidence in the Molecular Mechanism"

## Clinical Data
- Proband 1:This variant has been observed in the heterozygous state in an individual with a clinical suspicion of LGMD; no other variant in ANO5 identified
- Proband 2:This variant has been observed in the heterozygous state in an individual with a clinical suspicion of LGMD; no other variant in ANO5 identified
