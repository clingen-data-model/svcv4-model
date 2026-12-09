# Registry data items as bundle paths

Task 12 of the [docsite explorer plan](2026-12-02-docsite-explorer.md); decision Q7, spec §4.3
(the bundle names win). Each registry `DataItemSpec` gains a `path` into the bundle structure.
`key` stays as the data item's stable id.

Path forms:

- `<dataItemName>.<field>`: a field of a `DataItem` in the line's `hasEvidenceItems`;
- `proposition.<qualifier>`: a qualifier on the classification Statement's `proposition`;
- `line:<CODE>.score`: the score of another line;
- `evidence:<recordType>.<field>`: a field of an `evidence` record. The record type is `type`, or
  `name` when `type` is `DataItem`; for a `DataItem` record the field is a key of its `value`.

The DataItem and evidence forms may add one nested key as a third part
(`proteinConsequencePrediction.alternativeStart.present`).

The path on the pattern is its default. A code can override it with `ruleset(..., paths={key:
path})`, because one pattern can serve codes whose bundles record the input in different
structures. `data_item_path(node, di)` gives the path a node reads, and the explorer tree exports
that path for each node.

How the table was built: a script read the 32 practice-variant bundles through `load_bundles` /
`index_lines` and printed only structural names, aggregated across bundles: line codes and their
parent codes, `DataItem` names, field and nested key names, `proposition` keys, and `evidence`
record types with their field names. No values were read out.

**Seen in bundles** is `yes` when the path occurs on a line of that code or of its cells (the
lines beneath it in a bundle). For `proposition.` and `evidence:` paths, and for the target of a
`line:` path, it means the bundle that carries a line of that code also carries that qualifier,
record field or line. Otherwise the row is `unverified`; the notes say where in the bundles the
path does occur, if anywhere. No row is marked `no`. A code in the notes that the registry does
not define is marked *unverified-in-registry*.

## Population (POP)

**`population-frequency-assessment`** (`POP_FRQ`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `faf` | `alleleFrequency.faf` | yes | |
| `daft` | `daft.value` | yes | |

**`population-observation-homo-hemizygote-assessment`** (`POP_HMZ`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `homozygote_count` | `homozygoteTally.count` | yes | one tally per line |
| `hemizygote_count` | `homozygoteTally.observations` | yes | no separate hemizygote count; each observation's `zygosity` (with `karyotypicSex`) tells them apart |
| `moi` | `proposition.modeOfInheritanceQualifier` | yes | |
| `hmz_eligible` | `homozygoteTally.affectedExpectedInDatabase` | yes | the inverse sense; also `ageMatchedPenetranceNearComplete` |

## Clinical (CLN)

2026-12-03 (Q4): the counting codes `CLN_AFF`, `CLN_UAF`, `CLN_ALT`, `CLN_DNV` and `LOC_SEG` are
rollups; each sums its case-type cells under a cap. They keep only the gates that apply to them as
a whole. The fields their cells read moved to the cells (Shared cell patterns, below):
`pheno_specificity_for_mde` (`CLN_AFF`, `CLN_DNV`) and `age_matched_penetrance` (`CLN_UAF`) were
already the cells' `case_group`; `vbc_zygosity`, `pheno_severity`, `additional_variants` and
`confirmed_parental_relationship` are now the cells' own data items. `CLN_UAF`, `CLN_ALT` and
`CLN_DNV` list no data items of their own.

**`affected-observation-assessment`** (`CLN_AFF`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `moi` | `proposition.modeOfInheritanceQualifier` | yes | picks the monoallelic or biallelic cells |
| `pop_frq_points` | `line:POP_FRQ.score` | yes | |

**`case-control-observation-assessment`** (`CLN_CCS`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `odds_ratio` | `caseControlStudyResult.oddsRatio` | unverified | no `CLN_CCS` line in the bundles; name follows `functionalAssayResult`, `spliceAssayResult` |
| `case_count` | `caseControlStudyResult.caseCount` | unverified | as above |
| `control_count` | `caseControlStudyResult.controlCount` | unverified | as above |

## Locus (LOC)

**`specific-phenotype-assessment`** (`LOC_PHE`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `gene_specificity_for_phenotypes` | `locusPhenotypeSpecificity.geneSpecificity` | unverified | `LOC_PHE` lines carry no gene-specificity field and none that stands in for it (their fields: `case`, `diagnosticYield`, `diagnosticYieldBand`, `nonSegregationObserved`, `notCountedReason`); needs a modeling choice |
| `testing.diagnostic_yield_for_phenotypes` | `locusPhenotypeSpecificity.diagnosticYield` | yes | also `diagnosticYieldBand` |

**`segregation-with-disease-assessment`** (`LOC_SEG`)

2026-12-03 (Q4): `relatives` and `cosegregation_count` moved to the `LOC_SEG_*` cells (the
latter was already their `count`); the gates stay on `LOC_SEG`.

| key | path | seen in bundles | notes |
|---|---|---|---|
| `moi` | `proposition.modeOfInheritanceQualifier` | yes | |
| `non_segregation` | `segregationObservation.affectedStatus` | yes | read with `genotype`; no non-segregation flag on the line |

## Predictive and functional (PFD)

The bundles carry no line for the spectrum codes (`x_PRD_INIT_<spectrum>`). Each family records
its spectrum inputs on one `x_PRD_INIT` line instead, so those rows are `unverified` and the notes
name that line.

**`predictive-functional-data-assessment`** (`PFD`)

2026-12-03: `PFD_ROUTER` and its `variant-impact-router` pattern (one row, `variant_type`,
unverified) were folded into `PFD`, which now reads `variantConsequence` on its own line. The
gate rows are the facts the pathway pages branch on; which of them an item carries depends on its
entry type (`PFD`'s `entry_gates` param).

| key | path | seen in bundles | notes |
|---|---|---|---|
| `entry_workflows` | `variantConsequence.entryWorkflows` | yes | role `router`; the route map's key |
| `molecular_consequence` | `variantConsequence.molecularConsequence` | yes | |
| `frame_preserved` | `variantConsequence.framePreserved` | yes | gate |
| `met1_affected` | `variantConsequence.met1Affected` | yes | gate |
| `nmd_predicted` | `variantConsequence.nmdPredicted` | yes | gate |
| `non_stop_decay_predicted` | `variantConsequence.nonStopDecayPredicted` | yes | gate; backfilled 2026-12-03 from the family line's `proteinConsequencePrediction` |
| `rescue_predicted` | `variantConsequence.rescuePredicted` | yes | gate; backfilled 2026-12-03 from the family line (`alternativeStart`, workflow path) |
| `whole_gene` | `variantConsequence.wholeGene` | yes | gate |
| `first_coding_exon_deleted` | `variantConsequence.firstCodingExonDeleted` | yes | gate |
| `molecularly_tandem` | `variantConsequence.molecularlyTandem` | unverified | gate; no exon-duplication bundle |
| `includes_terminal_exon_or_utr` | `variantConsequence.includesTerminalExonOrUtr` | unverified | gate; no exon-duplication bundle |
| `intron_position` | `variantConsequence.intronPosition` | yes | gate |
| `canonical_dinucleotide` | `variantConsequence.canonicalDinucleotide` | yes | gate |
| `splice_impact_predicted` | `variantConsequence.spliceImpactPredicted` | yes | gate |

**`insilico-predictor-assessment`** (`MIS_PRD_INIT_INSILICO`, `CDS_PRD_INIT_INSILICO`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `predictor` | `inSilicoPrediction.predictor` | yes | seen on `MIS_PRD_INIT_INSILICO` |
| `raw_score` | `inSilicoPrediction.score` | yes | seen on `MIS_PRD_INIT_INSILICO` |

**`protein-impact-spectrum-assessment`** (`CDS_PRD_INIT_PROT_IMP`, `NUL_PRD_INIT_PROT_IMP`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `decay_pathway` | `proteinConsequencePrediction.workflowPath` | unverified | the field that records the branch taken (`candidatePaths` lists the options, each with `workflowPath` and `selected`); inputs behind it are `nmdPredicted`, `nonStopDecayPredicted`, `extensionBeyondNativeStop`. Seen on `CDS_PRD_INIT`, `NUL_PRD_INIT`, `SPL_PRD_INIT` (unverified-in-registry) |
| `protein_fraction_lost` | `proteinConsequencePrediction.proteinFractionLost` | unverified | seen on `CDS_PRD_INIT` (unverified-in-registry) |
| `extension_length_aa` | `proteinConsequencePrediction.extensionBeyondNativeStop` | unverified | seen on `CDS_PRD_INIT` (unverified-in-registry) |
| `alt_met_rescue` | `proteinConsequencePrediction.alternativeStart.rescuePredicted` | unverified | seen on `NUL_PRD_INIT` (unverified-in-registry) |
| `critical_domain_loss` | `proteinConsequencePrediction.criticalDomainAffected` | unverified | also `criticalRegionLost`, `criticalDomainExtent`. Seen on `CDS_PRD_INIT`, `SPL_PRD_INIT` (unverified-in-registry) |

**`alt-start-impact-spectrum-assessment`** (`CDS_PRD_INIT_ALT_START_IMP`, `NUL_PRD_INIT_ALT_START_IMP`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `alt_start_present` | `proteinConsequencePrediction.alternativeStart.present` | unverified | seen on `CDS_PRD_INIT`, `NUL_PRD_INIT` (unverified-in-registry) |
| `alt_start_proven` | `proteinConsequencePrediction.alternativeStart.experimentalData` | unverified | seen on `CDS_PRD_INIT` (unverified-in-registry) |
| `position_downstream_of_vbc` | `proteinConsequencePrediction.alternativeStart.candidates` | unverified | seen on `CDS_PRD_INIT` (unverified-in-registry); the record is `evidence:alternativeStartRecord` |

**`alt-start-rescue-assessment`** (`CDS_PRD_INIT_ALT_START_FXN`, `NUL_PRD_INIT_ALT_START_FXN`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `alt_met_functional_rescue` | `proteinConsequencePrediction.alternativeStart.functional` | unverified | seen on `NUL_PRD_INIT` (unverified-in-registry) |
| `no_plp_between_starts` | `proteinConsequencePrediction.alternativeStart.candidateBlockingVariants` | unverified | also `rescueBlockedByPtc`. Seen on `CDS_PRD_INIT` (unverified-in-registry) |

**`molecular-mechanism-spectrum-assessment`** (`CDS_PRD_INIT_MECH_IMP`, `NUL_PRD_INIT_MECH_IMP`, `SPL_PRD_INIT_MECH_IMP`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `gencc_mechanism` | `evidence:molecularMechanismRecord.confidence` | unverified | a field of the record's `value`; the record is in bundles with `NUL_PRD_INIT` (unverified-in-registry) |
| `region_alteration` | `proteinConsequencePrediction.regionWithSomeEvidenceAffected` | unverified | seen on `SPL_PRD_INIT` (unverified-in-registry) |
| `mechanism_match` | `criticalRegion.mechanismEvidence` | unverified | seen on `SPL_PRD_INIT` (unverified-in-registry) |

**`exon-relevance-assessment`** (`CDS_PRD_EXON_REL`, `MIS_PRD_EXON_REL`, `NUL_PRD_EXON_REL`, `SPL_PRD_EXON_REL`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `initial_points` | `line:MIS_PRD_INIT_INSILICO.score` | yes | pattern default; every exon-relevance code overrides it (rows below) |
| `exon_relevance` | `transcriptRelevance.exonRelevanceTier` | yes | also `exonKnownIrrelevant` |
| `mane_status` | `transcriptRelevance.maneStatus` | yes | |
| `mechanism_type` | `evidence:molecularMechanismRecord.mechanism` | yes | a field of the record's `value`; in bundles with `NUL_PRD_EXON_REL` |
| `mechanism_class` | `transcriptRelevance.mechanismClass` | yes | |
| `initial_points` | `line:MIS_PRD_INIT_INSILICO.score` | yes | override on `MIS_PRD_EXON_REL` |
| `initial_points` | `line:NUL_PRD_INIT.score` | yes | override on `NUL_PRD_EXON_REL`; `NUL_PRD_INIT` is unverified-in-registry |
| `initial_points` | `line:CDS_PRD_INIT.score` | yes | override on `CDS_PRD_EXON_REL`; `CDS_PRD_INIT` is unverified-in-registry |
| `initial_points` | `line:SPL_PRD_INIT.score` | yes | override on `SPL_PRD_EXON_REL`; `SPL_PRD_INIT` is unverified-in-registry |

**`splice-prediction-assessment`** (`SPL_PRD_INIT_SPLICE`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `splice_prediction` | `splicePrediction.scores` | unverified | nested keys differ by predictor, so the path stops at `scores`; also `predictor`. Seen on `SPL_PRD_INIT` (unverified-in-registry) |

**`splice-assay-assessment`** (`SPL_SPA`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `aberrant_product_level` | `spliceAssayResult.aberrantProductLevel` | yes | |

**`functional-assay-assessment`** (`CDS_FXN`, `MIS_FXN`, `NUL_FXN`, `SPL_FXN`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `assay_result` | `functionalAssayResult.result` | yes | seen on `MIS_FXN`; also `functionalClass`, `functionalScore` |
| `calibrated_weight` | `functionalAssayResult.calibratedStrength` | yes | seen on `MIS_FXN`; also `oddsPath`, `calibration` |

**`informative-variants-assessment`** (`CDS_INF`, `MIS_INF`, `NUL_INF`, `SPL_INF`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `informative_variant` | `informativeVariant.variant` | yes | |
| `classification` | `informativeVariant.classification` | yes | |
| `aa` | `informativeVariant.aminoAcid` | yes | seen under `MIS_INF`; also `distinctFromVbc` |
| `grantham` | `informativeVariant.grantham` | yes | seen under `MIS_INF`; also `granthamDistance`, `vbcGrantham`, `vbcGranthamDistance` |
| `motif_qualifying` | `criticalRegion.kind` | unverified | VBC-level; seen on `CDS_PRD_INIT`, `SPL_PRD_INIT` (unverified-in-registry), not under `x_INF`; waits on the open motif question |
| `star_rating` | `informativeVariant.reviewStatus` | yes | |

## Shared cell patterns

These patterns sit beneath leaf codes in several families. The pattern default serves one family;
the other families' cells override it.

**`case-count-grouping-assessment`** (cells under `CLN_AFF`, `CLN_ALT`, `CLN_DNV`, `CLN_UAF`,
`LOC_SEG`; since Q4 the cells sit directly under their counting code: the `CLN_AFF` subtotals
were removed on 2026-12-03 and the `CLN_ALTV` / `CLN_ALTG` subtotals on 2026-12-09)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `case_group` | `affectedCaseObservation.phenotypeSpecificity` | yes | default, used by the `CLN_AFF_MONO_*` and `CLN_AFF_BIAL_*` cells; the line's code names the cell, chosen from the observation's fields (`phenotypeSpecificity`, `testingExtent`, `zygosity`, `secondAllele`) |
| `count` | `affectedCaseObservation.case` | yes | default, as above; one observation per case, the count is the number on the line |
| `case_group` | `deNovoCaseObservation.phenotypeSpecificity` | yes | override on the `CLN_DNV_*` cells; also `parentageConfirmed` |
| `count` | `deNovoCaseObservation.case` | yes | override on the `CLN_DNV_*` cells |
| `case_group` | `unaffectedIndividualObservation.ageMatchedPenetrance` | yes | override on the `CLN_UAF_*` cells; also `zygosity`, `secondAlleleFound` |
| `count` | `unaffectedIndividualObservation.case` | yes | override on the `CLN_UAF_*` cells |
| `case_group` | `alternativeCauseObservation.expectedIfBothContribute` | yes | override on the `CLN_ALT` cells (`CLN_ALTV_*`, `CLN_ALTG_*`); also `alternativeVariant.geneRelation`, `recessiveDisease` |
| `count` | `alternativeCauseObservation.case` | yes | override on the `CLN_ALT` cells (`CLN_ALTV_*`, `CLN_ALTG_*`) |
| `case_group` | `segregationObservation.affectedStatus` | unverified | override on the `LOC_SEG_*` cells; bundles use other cell codes (`LOC_SEG_AD_AFF_HET`, `LOC_SEG_AR_AFF_BIAL`, unverified-in-registry), where it is seen; also `genotype` |
| `count` | `segregationObservation.case` | unverified | override on the `LOC_SEG_*` cells; seen on the same unverified-in-registry cells. Both rows wait on the `LOC_SEG` cell names (Q5) |

Since Q4 (2026-12-03), some cells also read fields of their own (`ruleset(..., data_items=...)`),
listed before on their counting code:

| key | path | seen in bundles | notes |
|---|---|---|---|
| `vbc_zygosity` | `unaffectedIndividualObservation.zygosity` | yes | on the `CLN_UAF_*` cells |
| `pheno_severity` | `alternativeCauseObservation.phenotypeSeverity` | yes | on the `CLN_ALT` cells (`CLN_ALTV_*`, `CLN_ALTG_*`) |
| `additional_variants` | `alternativeCauseObservation.alternativeVariant` | yes | on the `CLN_ALT` cells (`CLN_ALTV_*`, `CLN_ALTG_*`) |
| `confirmed_parental_relationship` | `deNovoCaseObservation.parentageConfirmed` | yes | on the `CLN_DNV_*` cells |
| `relatives` | `segregationObservation.relative` | unverified | on the `LOC_SEG_*` cells; seen on the unverified-in-registry cells; also `relationship` |

2026-12-03: the band subcodes under `POP_FRQ`, `POP_HMZ` and `LOC_PHE` were removed per the
leaf-code decision, with the `band-selection-assessment` pattern and the `POP_HMZ` overrides that
only they used. Those three codes read their inputs on their own lines, through the paths in the
Population and Locus tables above; the bands are rules (Reference › Rules as documented).

## Totals

18 patterns with data items: 61 pattern defaults, 12 per-code override rows and 5 rows of the
cells' own data items, 78 rows in all. 54 `yes`, 0 `no`, 24 `unverified`.

2026-12-03 (Q4): before the counting codes became rollups, 21 patterns with data items: 70 pattern
defaults and 12 per-code override rows, 82 rows in all. 59 `yes`, 0 `no`, 23 `unverified`.

2026-12-09 re-check: each `unverified` row was checked again against the 32 bundles (field names
only, on lines of the row's codes and the lines beneath them). No row could be marked `yes` and no
path was changed. The 24 rows fall in four groups:

- **No bundle exercises it (5):** the three `CLN_CCS` rows (no `CLN_CCS` line) and the two
  `PFD` gates `molecularly_tandem` and `includes_terminal_exon_or_utr` (no exon duplication).
- **Spectrum codes with no lines (14):** the rows of `protein-impact-spectrum-assessment` (5),
  `alt-start-impact-spectrum-assessment` (3), `alt-start-rescue-assessment` (2),
  `molecular-mechanism-spectrum-assessment` (3) and `splice-prediction-assessment` (1). Every
  field these paths name is present on the `CDS_PRD_INIT`, `NUL_PRD_INIT` or `SPL_PRD_INIT` lines
  given in the notes (and `molecularMechanismRecord.confidence` on the record), but those codes
  are not in the registry and the registry's spectrum codes have no lines. Whether the bundles'
  `x_PRD_INIT` lines stand for the spectrum codes, or the registry gains `x_PRD_INIT`, is a
  modeling choice.
- **Field absent, no equivalent (1):** `LOC_PHE` `gene_specificity_for_phenotypes`; a modeling
  choice.
- **Waiting on open questions (4):** `motif_qualifying` (the motif value) and the three `LOC_SEG`
  cell rows (Q5).

(2026-12-03, `PFD_ROUTER` folded into `PFD`: was 57 defaults, 69 rows; 47 `yes`, 0 `no`,
22 `unverified`.)

## Follow-up: bundle line codes not in the registry

`CDS_INF_BLB`, `CDS_PRD_INIT`, `LOC_SEG_AD_AFF_HET`, `LOC_SEG_AR_AFF_BIAL`, `MIS_INF_OTHER`,
`MIS_INF_PLP_DIST_AA`, `MIS_INF_PLP_SAME_AA`, `NUL_INF_PLP`, `NUL_PRD_INIT`, `SPL_INF_BLB`,
`SPL_INF_PLP`, `SPL_PRD_INIT`.
