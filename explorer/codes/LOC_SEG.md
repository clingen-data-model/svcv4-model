A `LOC_SEG` line records whether the VBC co-segregates with the MDE across a family: affected relatives carry it and unaffected relatives do not, consistent with the family's mode of inheritance. Segregation that fails to fit counts against the VBC.

It reads the data item `segregationObservation`: the relatives, their affected status, and the cases observed. The mode of inheritance from the Proposition selects which relatives count and how. Its cells are:

- affected relatives who carry the VBC;
- unaffected relatives without the VBC, where penetrance is near complete;
- unaffected relatives who carry the VBC, for a recessive MDE;
- non-segregation: a relative whose genotype and affected status do not fit the VBC causing the MDE.

The rule sets how relatives are counted and the points. A co-segregating family supports pathogenicity; a non-segregating relative counts against it. Check the mode of inheritance and each relative's affected status, since these select the cell. The line is ND when no family data were found. The practice bundles also carry lines coded `LOC_SEG_AD_AFF_HET` and `LOC_SEG_AR_AFF_BIAL`, which the registry does not define.
