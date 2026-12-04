The lengths a short tandem repeat in a gene's coding sequence takes in a population database, and how often each is seen. An in-frame indel in such a repeat is judged partly by whether lengths like the VBC's occur in the general population, so a classification needs the observed lengths.

The record is a plain VA-Spec `DataItem` with `name` `repeatAlleleRecord`. It belongs to the repeat, not to one variant. Its `value` holds:

- `gene` and `transcript` — the gene, and the transcript the positions are given on;
- `repeatUnit`, `referenceRepeatUnits` and `cdsRange` — the repeated sequence, how many units the reference holds, and where the repeat lies in the coding sequence;
- `alleles` — each length seen, with its number of units, its gnomAD identifier and HGVS name, its allele count, allele number and homozygote count, and `vbc` marking the VBC's own length.

**Where it comes from.** gnomAD, read through its browser API; `specifiedBy` names the method and `reportedIn` the source.

**What points to it.** The `simpleSequenceRepeat` data item on a `CDS_PRD_INIT` line lists this record in `sourceRecords`; the curator's reading of the lengths sits there. `informativeVariant` data items on `CDS_INF` lines cite it too, for other lengths of the repeat that have been classified.
