How often the variant was seen in a population cohort, as reported by a population database such as gnomAD. Population evidence compares this frequency with how common a pathogenic variant for the disease could be, so a classification needs the observed counts and where they came from.

`CohortAlleleFrequencyStudyResult` is a VA-Spec class. Its fields record what the database reports; nothing in it is a curator's judgement:

- `focus` — a pointer to the variant in the bundle's `variants` section;
- `focusCount` — how many times the variant's allele was seen in the cohort;
- `locusCount` — how many alleles at that position were looked at;
- `alleleFrequency` — the frequency of the allele in the cohort;
- `cohort` — the cohort, as a `StudyGroup` with a name;
- `sourceDataSet` — the dataset and release the result was read from;
- `subCohortFrequency` — results for subcohorts, such as genetic ancestry groups, when the bundle carries them.

VA-Spec also allows `ancillaryResults` and `qualityMeasures` for further values. Values the database does not give are left out.

**What points to it.** The `alleleFrequency` data item on a `POP_FRQ` line lists this record in `sourceRecords`. Its `faf`, the filtering allele frequency, is a value derived from the population data, not the raw `alleleFrequency` above; the data item records it and cites the record it came from. Under `POP_HMZ`, the `homozygoteTally` data item, which counts homozygous and hemizygous individuals in the database, cites this record as well.

The threshold the frequency is compared against, the DAFT, does not come from this record. It comes from the disease's `epidemiologyRecord`.
