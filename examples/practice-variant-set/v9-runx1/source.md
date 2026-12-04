# V9: RUNX1 — source capture

Verbatim transcription of the **v9-runx1** tab of the Practice Variant Set
spreadsheet. Nothing here is interpreted; the encoded example is
[`bundle.json`](bundle.json), described in [`notes.md`](notes.md).

- Source tab: [v9-runx1 ↗](https://docs.google.com/spreadsheets/d/1cxgrH3EZKFLBkUvCRbYdm7evP_vSXApB9_UWgeDT6SI/edit?gid=866552192#gid=866552192)
- PVS id: `PVS-V9-RUNX1`


## Variant Data
- **Gene:** RUNX1
- **Variant:** NM_001754.5:c.1412_1413dup
- NP_001745.2:p.Leu472AlafsTer123
- **CAID:** CA658799413
- Absent from gnomAD

## Disease Data
- Hereditary thrombocytopenia and hematologic cancer predisposition syndrome
- MONDO:0011071
- Loss of function is an established disease mechanism
- https://search.clinicalgenome.org/kb/genes/HGNC:10471
- MOI: AD

## Pop Frequency Data
- https://www.cardiodb.org/allelefrequencyapp/
- **Prevalence Estimate:** 1 in 40
- **Allelic Heterogeneity:** 0.10
- **Genetic (Locus) Heterogeneity:** 0.10
- **Penetrance:** 0.85

## Variant Impact Data
- No predicted impact on splicing
- This duplication variant resulting in a frameshift change occurs in exon 9 of 9 in RUNX1.
- This frameshit if not predicted to undergo NMD as the NMD boundary for this gene is c.917 (VBC is c.1412_1413dup)
- However, this frameshift (which starts at Leu472) does alter aa 472-480, which includes the VWRPY motif
- Altering this domain can be considered in "Removes/alters a portion of a critical functional domain that has been experimentally implicated in the Molecular Mechanism"
- Additionally, this frameshift results in an elongation; native stop is at position 481
- New stop codon would be >100 codons past native stop codon
- This variant can be assessed in the frameshift workflow under "NMD is not predicted" and "Non–stop Decay is not Predicted" - and the path with the most points awarded
- There is also a del at this position (NM_001754.5(RUNX1):c.1412_1413del (p.Arg471fs) classified as LP however no clinical evidence was applied for this LP variant

## Clinical Data

## Proband Data
- **Identified in a proband with Thrombocytopenia and Acute Myeloid Leukemia; 
Segregated with FPD/AML phenotype in 7 affected relatives:**    *case can be counted as "Phenotype consistent with gene AND All relevant genes for disorder tested, with no other variant of interest"
