`SVCV4` is the root of the code tree: the SVCv4 classification itself. It is not a separate evidence line. It is the VA-Spec `Statement`, whose `specifiedBy` names `svcv4:SVCV4:4.0`. The `Statement` holds the Proposition (this variant, this disease, these qualifiers) and gives the answer: a direction, a score that is the total of the SVCv4 points, and a class, coded in the `SVCv4` system (for example `likely_pathogenic`). The score maps to the class; the specification defines how. The gene-disease validity of the gene and the MDE limits the highest class the score can reach, and a VBC far more common than the disease allows may stop at `POP_FRQ`, with every other code NA.

Its `hasEvidenceLines` holds exactly two lines, one per evidence category of the Summary Table:

- `HOD`, human observational data: population, clinical and locus evidence;
- `PFD`, predictive and functional data: the variant-type families.

Every other line in the classification nests beneath one of these two.

Read it from the top down. The class is the result most readers need, and the score is the total behind it. To see where the points came from, open `HOD` and `PFD` and follow the lines that carry a score; lines marked ND, NA or NE, or assessed but not counted, add nothing to the total. A `Statement` may also stop at the Proposition, score and class without carrying the lines beneath; the deeper layers add detail without changing what is above them.
