A `CLN_AFF` line records affected probands who carry the VBC: observations that the variant is seen in unrelated people who have the MDE.

Each proband is placed in one of 19 case types, which sit directly under `CLN_AFF`. The mode of inheritance in the Proposition, and for X-linked recessive disease the proband's sex, decides whether the monoallelic (`CLN_AFF_MONO_*`) or the biallelic (`CLN_AFF_BIAL_*`) case types apply:

- monoallelic case types cross phenotype specificity for the MDE (`SPEC`, specific, or `CONS`, consistent) with whether other causes are excluded (`EXCL`) or another cause is still possible (`OPEN`). Two further rows, `CLN_AFF_MONO_HOT_MANY` and `CLN_AFF_MONO_HOT_FEW`, count a variant reported in a cancer hotspot database, by how often it is reported;
- biallelic case types cross whether other causes are excluded with the second allele: confirmed in trans with a P/LP variant (`CTP`), assumed in trans with a P/LP variant (`ATP`), or confirmed in trans with a VUS (`CTV`). When other causes are excluded, the likelihood of the two variants occurring together splits the row (`RARE` or `UNCM`). Further case types cover a homozygous VBC (`HOM`) and a VBC with no second variant that counts (`NON`), each by `EXCL` or `OPEN`.

Other causes are excluded only when all three hold: every gene relevant to the MDE was tested, a non-genetic cause is unlikely, and no other variant of interest was found. If any is missing, another cause is still possible. Testing extent alone does not decide it.

Each case-type line holds `affectedCaseObservation` data items, which carry the phenotype specificity, the testing, the second allele, and point to the case records they describe. The rule sets the points per case type, and `CLN_AFF` is the sum of its case-type lines.

A proband whose disease another P/LP variant explains is recorded under `CLN_ALT`, not here, and one whose phenotype is not consistent with the MDE under `CLN_UAF`. `CLN_AFF` is gated by `POP_FRQ`: when the VBC is too common, the line is NA. It is ND when no affected probands were found. In practice, look at which case types hold probands, since phenotype specificity, the exclusion of other causes and the second allele change how much each proband counts.
