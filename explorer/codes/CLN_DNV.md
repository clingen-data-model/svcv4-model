A `CLN_DNV` line records affected individuals in whom the VBC occurred de novo, that is, it was inherited from neither parent. Such observations support pathogenicity, mainly under dominant or X-linked inheritance. A de novo proband is also counted under `CLN_AFF`, and only a proband who scores there can count here.

It reads the data item `deNovoCaseObservation`: whether parentage was confirmed, the phenotype specificity for the MDE, the de novo rate band, whether the VBC is in coding or adjacent intronic sequence, and the case each observation describes. Each individual is placed in one of 11 case types:

- by phenotype specificity (`SPEC`, specific, or `CONS`, consistent, the same as under `CLN_AFF`) and confirmed parentage (`CLN_DNV_SPEC_CONF`, `CLN_DNV_CONS_CONF`);
- by phenotype specificity with parentage not confirmed, split by how often the disease arises de novo: `CLN_DNV_SPEC_UNCONF_HIGH`, `_MID`, `_LOW` and `_NONE`, and `CLN_DNV_CONS_UNCONF_HIGH`, `_MID` and `_NONE`;
- a VBC outside the coding sequence and the adjacent intronic positions, where de novo events are common, by parentage alone (`CLN_DNV_NONCOD_CONF`, `CLN_DNV_NONCOD_UNCONF`).

Parents who were not tested give no points, however healthy. A proband whose phenotype is not consistent with the MDE has no case type here; it is recorded under `CLN_UAF`. The rule sets the points per case type.

The strength of a de novo observation depends on whether parentage was confirmed, on phenotype specificity and, when parentage is not confirmed, on the de novo rate, so those are the values to check. `CLN_DNV` is gated by `POP_FRQ`: when the VBC is too common, it is NA. It counts in full only when the VBC's exon is in all clinically relevant transcripts, half when it is in most. The mode of inheritance also limits it: a mitochondrial MDE has no de novo evidence, a recessive MDE uses only confirmed parentage and the consistent row, and an unconfirmed de novo under X-linked recessive inheritance counts only in a male. It stays in place when a case-control study is applied under `CLN_CCS`. It is ND when no de novo occurrence was found.
