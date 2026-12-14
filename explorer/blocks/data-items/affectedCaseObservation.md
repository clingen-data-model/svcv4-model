An `affectedCaseObservation` records one affected individual: a proband who
has the MDE and carries the VBC, as the curator judged that person for
`CLN_AFF`. Observations like this are the most common case-level support for
pathogenicity. Unrelated probands with a matching phenotype and thorough
testing support it most.

Each observation sits on the `CLN_AFF` case-type line that matches the
curator's judgment, and the number of observations on a case-type line is its
count of cases. The Proposition's `modeOfInheritanceQualifier` decides whether
the monoallelic or the biallelic case types apply, and the `POP_FRQ` result decides
whether affected observations can count at all.

- `case` — a pointer to the proband's `CaseObservation` record.
- `phenotypeSpecificity` — how closely the phenotype matches what is expected
  for the MDE: `SPECIFIC`, `CONSISTENT` or `INCONSISTENT`.
- `testingExtent` — whether the testing that found the VBC covered the genes
  relevant to the MDE: thorough or limited. With `nonGeneticCauseExcluded`,
  it decides whether other causes are excluded (the `EXCL` case types) or
  another cause is still possible (`OPEN`).
- `nonGeneticCauseExcluded` — whether a non-genetic cause of the phenotype was
  ruled out.
- `zygosity` — how the proband carries the VBC.
- `secondAllele`, `secondAlleleFound` — under biallelic inheritance, whether a
  second variant was found, whether it is confirmed or assumed to be in trans
  with the VBC, and how it is classified.
- `notCountedReason` — why the observation does not count, when it does not.
  A case the curator recorded but did not count keeps its reason rather than
  being dropped, so a reader can see what was set aside and why.
- `sourceRecords` — the case record and, where a variant's classification was
  taken from another group, that `Statement` record.

The case record lists any other variants testing found (`additionalVariantExists`,
`additionalVariants`), but this data item does not carry their classification or
whether they could explain the phenotype. SM 4 Tables 1 and 2 use both: a
candidate VUS puts the proband on an `OPEN` case type, and a P/LP variant that
explains the phenotype sends the case to `CLN_ALT`, where an
`alternativeCauseObservation` records it. A proband placed on `OPEN` because of
a VUS has nothing on the line that says so. Copying `additionalVariants`, with
classifications, onto this item is proposed (see
[Known gaps](../../../reference/known-gaps.md)).

Cases are curated from published reports and clinical laboratory data. The
case record holds the individual as collected; the data item holds the
curator's judgment for this code. Unreported fields are left out.
