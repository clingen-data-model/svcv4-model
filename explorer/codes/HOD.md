A `HOD` line is one of the two top lines of the classification. It combines the evidence observed in populations and in patients: how common the VBC is, what has been seen in affected and unaffected individuals, and how specifically the locus tracks with the MDE.

It holds three child lines, one per Evidence Concept of the Summary Table:

- `POP`, population observations: allele frequency and homozygote or hemizygote occurrences;
- `CLN`, clinical observations: affected, unaffected, alternative-cause, de novo and case-control evidence;
- `LOC`, locus specificity: phenotype specificity and co-segregation.

The `HOD` score is the result of combining these three; the specification sets how. `HOD` can point either way: `POP` evidence can only count against pathogenicity, while `CLN` and `LOC` can count for or against it. When reading a `HOD` line, look at which of the three children carry a score and which are ND (no evidence found) or NA (the code does not apply).
