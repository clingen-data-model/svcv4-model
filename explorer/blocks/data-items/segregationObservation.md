A `segregationObservation` records one relative in a family studied for
`LOC_SEG`: whether that relative is affected by the MDE and whether they carry
the VBC. If the VBC causes the disease, affected relatives should carry it and,
where penetrance is near complete, unaffected relatives should not. A family in
which the two track together supports pathogenicity; a relative whose genotype
and status do not fit counts against it.

A `LOC_SEG` line carries one observation per relative; the number of
observations on a case-type line is its count.

- `case` — a pointer to the relative's `CaseObservation` record.
- `relative` and `relationship` — the relative observed and how they are
  related to the proband.
- `affectedStatus` — whether the relative is affected by the MDE.
- `genotype` — whether, and how, the relative carries the VBC.
- `multipleLoci` — whether more than one locus is known to cause the trait. A
  single-locus trait is `LOC_SEG` NA.
- `phenocopyRateLow` — whether the phenocopy rate is zero or very low. An
  affected relative counts only when it is.
- `ageMatchedPenetrance` — whether penetrance at the relative's age is near
  100%. An unaffected relative counts only when it is.
- `sourceRecords` — the case records the values were taken from.

The mode of inheritance in the Proposition's `modeOfInheritanceQualifier`
selects a group of case types, and status and genotype choose one within it:
for example `LOC_SEG_AD_AFF_HET` for an affected heterozygous relative under a
dominant MDE, `LOC_SEG_AR_AFF_BIAL` for an affected relative with both copies
under a recessive one, and `LOC_SEG_XL_UNAFF_MALE_WT` for an unaffected male
without the VBC under an X-linked one. `LOC_SEG_NONSEG_AFF` and
`LOC_SEG_NONSEG_UNAFF` hold a relative whose genotype and status do not fit
the VBC causing the disease; a single one ends the counting.

The family is curated from published pedigrees and clinical laboratory data.
The curator judges each relative's affected status against the MDE, taking
age and penetrance into account, and records their genotype. Relatives whose
status or genotype was not reported are left out rather than recorded with a
placeholder.
