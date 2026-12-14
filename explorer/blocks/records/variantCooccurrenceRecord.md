gnomAD's counts of pairs of rare variants found together in one person, for one gene and one pairing of variant types: how many pairs are in trans, in cis or unphased. When a proband with a biallelic disease carries the VBC and a second variant, these counts give the chance of seeing such a pair in the general population, which the curator weighs.

The record is a plain VA-Spec `DataItem` with `name` `variantCooccurrenceRecord`. It belongs to the gene, not to one variant, and holds the one gnomAD row a line used: two probands in the same gene with different pairings point to two records. Its `value` holds:

- `gene` — the gene;
- `dataset`, `version` and `individuals` — the dataset counted, its version, and how many individuals it holds;
- `alleleFrequencyCutoff` — the allele frequency below which variants were counted;
- `consequenceCombination` — the kinds of variant paired, as gnomAD names them;
- `combinationMatch` — `exact`, or `next most permissive` when gnomAD has no row for the exact pairing and SM 4's fallback was used;
- `inTrans`, `inCis` and `unphased` — the counts;
- `likelihood` — (in trans + unphased) ÷ individuals, as SM 4 defines it.

**Where it comes from.** gnomAD's variant co-occurrence data; `specifiedBy` names the method and `reportedIn` the source.

**What points to it.** The `affectedCaseObservation` data item on `CLN_AFF` lines for biallelic probands lists this record in `sourceRecords`, alongside the proband's `CaseObservation`.
