The share of a disease's cases, for one gene, in which the causative variant arose de novo. When a de novo case's parentage has not been confirmed, how much it counts depends on how often the disease arises de novo at all, so a classification needs that rate and where it came from.

The record is a plain VA-Spec `DataItem` with `name` `deNovoRateRecord`. It belongs to the gene and disease, not to one variant. Its `value` holds:

- `condition` and `gene` — the disease (MDE) and gene the rate applies to;
- `phenotypeDefinition` — how the cohort the rate was measured in was defined;
- `deNovoRate` — the rate, as a value and as its SM 4 band (`band`), with the cohort size and the counts of de novo and inherited cases behind it.

**Where it comes from.** Published cohort studies of the disease, cited in `reportedIn`.

**What points to it.** The `deNovoCaseObservation` data item on a `CLN_DNV` line, for a case whose parentage is not confirmed, lists this record in `sourceRecords`. The person is a separate `CaseObservation` record. One rate record serves every de novo case of the disease in the gene.
