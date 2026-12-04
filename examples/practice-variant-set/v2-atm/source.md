# V2: ATM — source capture

Verbatim transcription of the **v2-atm** tab of the Practice Variant Set
spreadsheet. Nothing here is interpreted; the encoded example is
[`bundle.json`](bundle.json), described in [`notes.md`](notes.md).

- Source tab: [v2-atm ↗](https://docs.google.com/spreadsheets/d/1cxgrH3EZKFLBkUvCRbYdm7evP_vSXApB9_UWgeDT6SI/edit?gid=174163698#gid=174163698)
- PVS id: `PVS-V2-ATM`


## Variant Data
- **Gene:** ATM
- **Variant:** NM_000051.4:c.5005+1G>A
- **CAID:** CA382538604
- https://gnomad.broadinstitute.org/variant/chr11-108297383-G-A?dataset=gnomad_r4

## Disease Data
- ataxia telangiectasia
- MONDO:0008840
- Loss of function is an established disease mechanism
- https://search.clinicalgenome.org/kb/gene-dosage/HGNC:795
- MOI: AR

## Pop Frequency Data
- https://www.cardiodb.org/allelefrequencyapp/
- **Prevalence Estimate:** 1 in 40000 (using A-T estimate)  AR
- **Allelic Heterogeneity:** 0.10
- **Genetic (Locus) Heterogeneity:** 1.00
- **Penetrance:** 0.90

## Variant Impact Data
- Variant is predicted to lead to inframe skipping of exon 33 (c.4910_5005)
- Exon 33 is part of the HEAT REPEAT domain (exons 2 to 38), which the ATM VCEP has a critical region
- This skipping of this inframe exon would remove only a portion of the larger critical domain, loss of this exon can be considered as "Removes/alters a portion of a critical functional domain that has been experimentally implicated in the Molecular Mechanism"
- Another variant at this same position (c.5005+1G>T) has been classified as LP by the ATM VCEP (https://www.ncbi.nlm.nih.gov/clinvar/variation/371636/)
- The +1G>T change has an equal SpliceAI prediction as the +1G>A variant and has the same predicted outcome (inframe skipping of this exon)
- Clinical
- **Clinical Data:** Additional Data
- **Proband1: Individual with ataxia-telangiectasia noted on req form; carries another LoF variant confirmed in trans
Proband meets classic A-T criteria and has elevated serum AFP (>10 ng/mL, range: 200-1,000 ng/mL):** The diagnostic yield for classic A-T and ATM is >90%
