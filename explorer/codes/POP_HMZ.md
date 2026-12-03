A `POP_HMZ` line records homozygous or hemizygous occurrences of the VBC in a population database. If the MDE is penetrant and severe enough that affected people are not expected among the database's samples, finding the VBC there in homozygous or hemizygous form is evidence of benignity.

It reads one data item, `homozygoteTally`, which holds the homozygote count, the hemizygote observations, and a gate, `affectedExpectedInDatabase`: whether affected individuals would be expected in that database; the code counts only when they would not be. The mode of inheritance from the Proposition selects which part of the rule applies:

- a dominant MDE, where homozygous occurrences count;
- a semidominant, recessive or X-linked MDE, where homozygous (or, for X-linked, hemizygous) occurrences count.

The rule sets how many occurrences count and the points for each. `POP_HMZ` can only count against pathogenicity. It scores nothing when the gate does not hold. It is distinct from `CLN_UAF`: `POP_HMZ` uses database counts, while `CLN_UAF` needs explicit clinical details about each unaffected individual.
