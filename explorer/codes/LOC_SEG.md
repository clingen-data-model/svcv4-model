A `LOC_SEG` line records whether the VBC co-segregates with the MDE across a family: affected relatives carry it and unaffected relatives do not, consistent with the family's mode of inheritance. Segregation that fails to fit counts against the VBC.

It reads the data item `segregationObservation`: the relatives, their affected status and genotype, and the cases observed. Each genotyped relative is placed in one of 13 case types. The mode of inheritance from the Proposition selects the group:

- dominant (`LOC_SEG_AD_*`): an affected heterozygous relative, or an unaffected relative without the VBC;
- recessive (`LOC_SEG_AR_*`): an affected relative with both copies (homozygous or compound heterozygous), or an unaffected relative without both;
- semidominant (`LOC_SEG_SD_*`): a severely affected relative with both copies, an affected heterozygous relative, or an unaffected relative without the VBC;
- X-linked (`LOC_SEG_XL_*`): a severely affected hemizygous male, a severely affected female with both copies, an affected heterozygous female, or an unaffected male without the VBC;
- non-segregation: an affected relative without the VBC (`LOC_SEG_NONSEG_AFF`), or an unaffected relative who carries it where penetrance is near complete (`LOC_SEG_NONSEG_UNAFF`).

An affected relative counts only when phenocopies of the MDE are rare, and an unaffected one only when age-matched penetrance is near complete. The proband is counted under the `CLN` codes, never here.

The rule sets how relatives are counted, the points and the cap. A co-segregating family supports pathogenicity; a single non-segregating relative outweighs the rest and, for most modes of inheritance, counts against it. Check the mode of inheritance and each relative's affected status and genotype, since these select the case type. The line is ND when no family data were found.
