The mode of inheritance: how the variant's relationship to the disease is inherited, such as monoallelic (autosomal dominant), biallelic (autosomal recessive), X-linked or semidominant. It fills the Proposition's `modeOfInheritanceQualifier` slot. It is part of the question, so a change of mode of inheritance is a change of Proposition.

The mode of inheritance is not descriptive metadata. It decides which path some evidence takes, so a wrong value can send a classification down the wrong path without any other sign of error:

- under `CLN_AFF` it decides whether an affected proband is counted in the monoallelic cells or the biallelic cells, which also look at a second variant in trans;
- under `POP_HMZ` it decides which part of the rule homozygous or hemizygous occurrences are scored under, for a dominant disease or for a semidominant, recessive or X-linked one;
- under `LOC_SEG` it decides how co-segregation in a family is read.

`LOC_PHE` does not depend on it.

The concept is a GKS `MappableConcept` in the bundle's `concepts` section, keyed by its id:

- `conceptType` — `MOI`;
- `name` — the term's label, such as "Autosomal dominant inheritance";
- `primaryCoding` — an HPO term from the "Mode of inheritance" branch (`system`, `code`).

**What refers to it.** The Proposition's `modeOfInheritanceQualifier` points to it. Rules that depend on it read it there, at the path `proposition.modeOfInheritanceQualifier`, not from any record.
