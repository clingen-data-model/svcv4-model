A `segregationObservation` records one relative in a family studied for
`LOC_SEG`: whether that relative is affected by the MDE and whether they carry
the VBC. If the VBC causes the disease, affected relatives should carry it and,
where penetrance is near complete, unaffected relatives should not. A family in
which the two track together supports pathogenicity; a relative whose genotype
and status do not fit counts against it.

A `LOC_SEG` line carries one observation per relative; the number of
observations on a cell line is its count.

- `case` — a pointer to the relative's `CaseObservation` record.
- `relative` and `relationship` — the relative observed and how they are
  related to the proband.
- `affectedStatus` — whether the relative is affected by the MDE.
- `genotype` — whether, and how, the relative carries the VBC.
- `sourceRecords` — the case records the values were taken from.

Status and genotype together choose the cell: `LOC_SEG_AFF` for affected
relatives who carry the VBC, `LOC_SEG_UAF` for unaffected relatives without it
where penetrance is near complete, `LOC_SEG_UAF_AR` for unaffected relatives
who carry the VBC under a recessive MDE, and `LOC_SEG_NONSEG` for a relative
whose genotype and status do not fit the VBC causing the disease. The mode of
inheritance in the Proposition's `modeOfInheritanceQualifier` decides which
relatives count and how.

The family is curated from published pedigrees and clinical laboratory data.
The curator judges each relative's affected status against the MDE, taking
age and penetrance into account, and records their genotype. Relatives whose
status or genotype was not reported are left out rather than recorded with a
placeholder.
