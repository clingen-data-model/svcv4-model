One individual as a curator found them in the evidence: a proband or a relative, with the variant being classified (VBC) observed in them. Clinical and segregation evidence is built from these records, so a classification needs them to say which people were counted.

`CaseObservation` is proposed for VA-Spec and has no upstream schema yet. The record keeps what was observed about the person. It does not hold the curator's judgements; those are made on the data items that point to it, on each code's own leaf line. Its fields, grouped:

- **the person** — `subject`, a pointer to the variant in the bundle's `variants` section, usually the VBC; `age`, `sex`, `cohort`, and `reportedIn`, the publication or source;
- **phenotype** — `phenotypes`, the features found (HPO), and `excludedPhenotypes`, features looked for and found absent; `clinicalDiagnosis`, a diagnosis given, `suspectedDiagnosis`, one suspected but not established, and `excludedDiagnoses`, conditions ruled out (MONDO). SM 4 Table 1 turns on whether the proband meets the diagnostic criteria (specific) or only has features that fit (consistent);
- **family** — `familyId`, `members`, `familyHistory`, `consanguinityReported`, `confirmedParentalRelationship`;
- **testing** — `testing`, what testing was done;
- **genotype** — `vbcZygosity`, `compoundHetVariant`, `additionalVariantExists`, `additionalVariants`.

Fields the source did not report are left out of the record rather than filled with placeholders.

**Where it comes from.** Case reports and case series in the literature, or a laboratory's own case data. Each person is one record, kept once in `evidence` and keyed by its id.

**What points to it.** Data items name the record in `case` and list it in `sourceRecords`:

- `affectedCaseObservation` (`CLN_AFF`): phenotype specificity for the disease (SPECIFIC, CONSISTENT or INCONSISTENT), whether testing was thorough or limited and other causes were excluded, zygosity and any second allele;
- `deNovoCaseObservation` (`CLN_DNV`): whether parentage was confirmed, and phenotype specificity;
- the `CLN_AFF` and `CLN_DNV` case types also read the record's `sex` directly, which decides the table or case type under X-linked recessive inheritance;
- `unaffectedIndividualObservation` (`CLN_UAF`): age-matched penetrance and zygosity;
- `alternativeCauseObservation` (`CLN_ALT`): another variant that may explain the phenotype;
- `segregationObservation` (`LOC_SEG`): a relative's affected status and genotype;
- `locusPhenotypeSpecificity` (`LOC_PHE`): the proband's phenotype, matched against a `locusPhenotypeRecord`.

One record can serve several codes, without being copied.
