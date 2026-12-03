A `homozygoteTally` records how often the VBC occurs in the homozygous or
hemizygous state in a population database, for `POP_HMZ`. For a disease whose
affected people would not be expected among the database's participants,
finding the VBC homozygous or hemizygous in apparently healthy people is
evidence against pathogenicity. Like `POP_FRQ`, `POP_HMZ` can only argue for
benignity.

A `POP_HMZ` line carries one tally:

- `count` — the number of homozygous or hemizygous occurrences counted.
- `dataset` and `version` — the database the tally was read from and its
  release.
- `observations` — present when individuals are recorded. Each observation
  gives its `zygosity`, its `group` (the population group it was reported in)
  and its `karyotypicSex`. There is no separate hemizygote count; zygosity and
  karyotypic sex tell homozygotes and hemizygotes apart.
- `affectedExpectedInDatabase` — whether people affected by the MDE would be
  expected among the database's participants. When they would be, the
  occurrences do not count.
- `ageMatchedPenetranceNearComplete` — whether penetrance at the carriers' ages
  is near complete, part of judging whether an unaffected carrier is
  informative.
- `sourceRecords` — the `CohortAlleleFrequencyStudyResult` the tally came from,
  and the `epidemiologyRecord` behind the judgments about the disease.

The mode of inheritance in the Proposition's `modeOfInheritanceQualifier`
chooses between the `POP_HMZ` cells: `POP_HMZ_DOM` for a dominant MDE, where
only homozygotes count, and `POP_HMZ_OTH` for semidominant, recessive or
X-linked MDEs.

The tally is read from the database, but the two flags are the curator's
judgment about the disease: its penetrance and severity, and so whether the
database's participants can be taken as unaffected. When individuals are not
recorded, `observations` is left out.
