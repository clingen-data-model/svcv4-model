A `daft` holds the disease allele frequency threshold (DAFT) for the MDE: the
highest population frequency a pathogenic variant for this disease can be
expected to reach. It is the ceiling that `POP_FRQ` judges the VBC's
filtering allele frequency (`alleleFrequency`) against. The two values sit
side by side on the `POP_FRQ` line: `alleleFrequency` is what was observed for
the variant, `daft` is what the disease allows.

- `value` — the threshold, as an allele frequency.
- `sourceRecords` — a pointer to the record the threshold came from or was
  calculated from, usually an `epidemiologyRecord` in the bundle's `evidence`
  section.

The DAFT belongs to the disease, not to the variant, so one record can serve
every variant classified against the same MDE. A threshold curated by a
community group for the disease is preferred. Otherwise the Standards give
ways to derive one: a calculation from the disease's epidemiology (its
prevalence, the expected penetrance, and how much of the disease is due to
this gene and to any single variant), a binning approach, or a threshold read
from the frequencies of known pathogenic variants. The inheritance used in the
calculation is the Proposition's `modeOfInheritanceQualifier`.

The curator's judgment lies in choosing the method and its inputs; the
`epidemiologyRecord` keeps those inputs so the threshold can be recalculated
and checked. Inputs the curator could not establish are left out of the record
rather than filled with placeholders.
