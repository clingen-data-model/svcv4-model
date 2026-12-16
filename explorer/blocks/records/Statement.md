Another group's classification of a variant, cited as evidence: for example an expert group's classification of a different variant at the same position, as summarized from ClinVar. A classification draws on such records when other variants inform the one being classified.

The record is a VA-Spec `Statement`, the same class as the bundle's own classification, but it sits in the `evidence` section and is not the answer the bundle gives. Its fields:

- `proposition` — the question that group answered: the variant they classified (`subject`) and the disease (`object`), with any qualifiers;
- `classification` — their result, such as Pathogenic, Likely Pathogenic, Uncertain Significance, Likely Benign or Benign;
- `direction` and `strength` — the direction and strength the source states;
- `specifiedBy` — the method or guidelines the group followed;
- `contributions` — who made the classification and when;
- `reportedIn` — where it was published, such as the ClinVar record;
- `quality` — the review the classification went through, such as its ClinVar review status;
- `description` and `extensions` — the source's summary and any further details it gives.

Only what the source reports is kept; other fields are left out.

**Where it comes from.** A public classification by another group, usually read from ClinVar.

**What points to it.** The `informativeVariant` data item on the informative-variant codes (`MIS_INF`, `NUL_INF`, `CDS_INF`, `SPL_INF`) lists this record in `sourceRecords`, and can also cite a `ComputationalVariantFunctionalImpactAnalysisResult` for predictions about the informative variant. The curator records on the data item what the rule reads: `variant`, the informative variant; `classification`, its class as cited; `reviewStatus`; and, for missense, `aminoAcid` (whether it changes the same amino acid as the VBC) and `granthamDistance`. The `variantConsequence` data item on the `PFD` line can cite ClinVar submissions for `rescuePredicted`, where they bear on an alternative start.

Records in `evidence` never point into the bundle's own `classification`, so a cited `Statement` does not depend on the conclusion it is used for.
