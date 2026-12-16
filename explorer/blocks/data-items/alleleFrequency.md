An `alleleFrequency` holds the VBC's frequency in a population database, the
observed value that `POP_FRQ` compares against the disease allele frequency
threshold (`daft`). A pathogenic variant for a rare, highly penetrant disease
cannot be common in the general population, so a frequency well above the
threshold is evidence against pathogenicity. `POP_FRQ` can only argue for
benignity, never for pathogenicity.

- `faf` — the filtering allele frequency (FAF): the lower confidence bound on
  the VBC's frequency in the genetic ancestry group where that frequency is
  highest. It is a derived statistic, not the raw cohort frequency, so that a
  handful of chance observations in a small group does not count as common.
- `alleleCount` — the number of copies of the VBC observed. gnomAD gives no FAF
  for a single copy; an allele count of 1 scores `POP_FRQ` 0.0.
- `alleleNumber` — the number of alleles genotyped at the site. A low allele
  number, such as at a site with a gnomAD low-complexity-region flag, makes the
  FAF unreliable.
- `sourceRecords` — a pointer to the `CohortAlleleFrequencyStudyResult` record
  the FAF was read from, such as a gnomAD result. That record holds the
  frequency as published: the allele it is about, the allele and locus counts,
  the cohort and the dataset.

The curator does not choose a category here. The rule compares `faf` with the
`daft` value on the same line, and the result falls in one of the `POP_FRQ`
cells, from too low to count as benign evidence, through supporting and
moderate, to strong.

The `POP_FRQ` result also matters beyond its own line: `CLN_AFF` and
`CLN_DNV` read it to decide whether affected and de novo observations can count
for pathogenicity, and `SVCV4` reads it for the high-frequency stop, where a
variant far above the threshold may need no other code. Settling the frequency first keeps those codes from being
read on a variant that is too common.

When no frequency is available for the VBC, for example because the database
does not cover its position, the field is left out rather than filled with a
placeholder.
