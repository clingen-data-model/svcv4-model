# Registry data items as bundle paths

Task 12 of the [docsite explorer plan](2026-12-02-docsite-explorer.md); decision Q7, spec §4.3
(the bundle names win). Each registry `DataItemSpec` gains a `path` into the bundle structure. The
old `key` stays for one release.

Path forms:

- `<dataItemName>.<field>`: a field of a `DataItem` in the line's `hasEvidenceItems`;
- `proposition.<qualifier>`: a qualifier on the classification Statement's `proposition`;
- `line:<CODE>.score`: the score of another line;
- `evidence:<recordType>.<field>`: a field of an `evidence` record. The record type is `type`, or
  `name` when `type` is `DataItem`; for a `DataItem` record the field is a key of its `value`.

How the table was built: a script read the 32 practice-variant bundles through `load_bundles` /
`index_lines` and printed only structural names, aggregated across bundles: (line code, `DataItem`
name, field name), the `proposition` keys, and the `evidence` record types with their field
names. No values were read out.

**Seen in bundles** is `yes` when that structure and field (or qualifier, line, record field)
occur in at least one bundle, and `unverified` when nothing in the bundles corresponds; those
paths follow the bundle naming pattern. No path is marked `no`.

Paths stop at two parts. Where the input sits deeper in the structure, the path names the
enclosing field and the notes name the nested key.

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

**`affected-observation-assessment`** (`CLN_AFF`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `pheno_specificity_for_mde` | `affectedCaseObservation.phenotypeSpecificity` | yes | |
| `moi` | `proposition.modeOfInheritanceQualifier` | yes | the spec's §4.3 example writes `classification.proposition…`; the task's `proposition.` form is used |
| `pop_frq_points` | `line:POP_FRQ.score` | yes | |

**`unaffected-observation-assessment`** (`CLN_UAF`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `age_matched_penetrance` | `unaffectedIndividualObservation.ageMatchedPenetrance` | yes | |
| `vbc_zygosity` | `unaffectedIndividualObservation.zygosity` | yes | |

**`affected-alternative-observation-assessment`** (`CLN_ALT`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `pheno_severity` | `alternativeCauseObservation.phenotypeSeverity` | yes | |
| `additional_variants` | `alternativeCauseObservation.alternativeVariant` | yes | |

**`affected-denovo-observation-assessment`** (`CLN_DNV`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `confirmed_parental_relationship` | `deNovoCaseObservation.parentageConfirmed` | yes | |
| `pheno_specificity_for_mde` | `deNovoCaseObservation.phenotypeSpecificity` | yes | |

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
| `gene_specificity_for_phenotypes` | `locusPhenotypeSpecificity.geneSpecificity` | unverified | `LOC_PHE` lines carry no gene-specificity field |
| `testing.diagnostic_yield_for_phenotypes` | `locusPhenotypeSpecificity.diagnosticYield` | yes | also `diagnosticYieldBand` |

**`segregation-with-disease-assessment`** (`LOC_SEG`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `relatives` | `segregationObservation.relative` | yes | also `relationship` |
| `cosegregation_count` | `segregationObservation.genotype` | yes | no count field; one `segregationObservation` per relative, read with `affectedStatus` |
| `moi` | `proposition.modeOfInheritanceQualifier` | yes | |
| `non_segregation` | `segregationObservation.affectedStatus` | yes | read with `genotype`; no non-segregation flag on the line |

## Predictive and functional (PFD)

**`variant-impact-router`** (`PFD_ROUTER`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `variant_type` | `variantConsequence.molecularConsequence` | yes | on the `PFD` line; bundles have no `PFD_ROUTER` line |

**`insilico-predictor-assessment`** (`MIS_PRD_INIT_INSILICO`, `CDS_PRD_INIT_INSILICO`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `predictor` | `inSilicoPrediction.predictor` | yes | |
| `raw_score` | `inSilicoPrediction.score` | yes | |

**`protein-impact-spectrum-assessment`** (`CDS_PRD_INIT_PROT_IMP`, `NUL_PRD_INIT_PROT_IMP`)

The bundles record the spectra on one `x_PRD_INIT` line per family.

| key | path | seen in bundles | notes |
|---|---|---|---|
| `decay_pathway` | `proteinConsequencePrediction.nmdPredicted` | yes | also `nonStopDecayPredicted`, `extensionBeyondNativeStop`; the branch taken is `workflowPath` |
| `protein_fraction_lost` | `proteinConsequencePrediction.proteinFractionLost` | yes | |
| `extension_length_aa` | `proteinConsequencePrediction.extensionBeyondNativeStop` | yes | |
| `alt_met_rescue` | `proteinConsequencePrediction.alternativeStart` | yes | nested `rescuePredicted` |
| `critical_domain_loss` | `proteinConsequencePrediction.criticalDomainAffected` | yes | also `criticalRegionLost`, `criticalDomainExtent` |

**`alt-start-impact-spectrum-assessment`** (`CDS_PRD_INIT_ALT_START_IMP`, `NUL_PRD_INIT_ALT_START_IMP`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `alt_start_present` | `proteinConsequencePrediction.alternativeStart` | yes | nested `present` |
| `alt_start_proven` | `proteinConsequencePrediction.alternativeStart` | yes | nested `experimentalData` |
| `position_downstream_of_vbc` | `proteinConsequencePrediction.alternativeStart` | yes | nested `candidates`; the record is `evidence:alternativeStartRecord` |

**`alt-start-rescue-assessment`** (`CDS_PRD_INIT_ALT_START_FXN`, `NUL_PRD_INIT_ALT_START_FXN`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `alt_met_functional_rescue` | `proteinConsequencePrediction.alternativeStart` | yes | nested `functional` |
| `no_plp_between_starts` | `proteinConsequencePrediction.alternativeStart` | yes | nested `candidateBlockingVariants`, `rescueBlockedByPtc` |

**`molecular-mechanism-spectrum-assessment`** (`CDS_PRD_INIT_MECH_IMP`, `NUL_PRD_INIT_MECH_IMP`, `SPL_PRD_INIT_MECH_IMP`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `gencc_mechanism` | `evidence:molecularMechanismRecord.confidence` | yes | a field of the record's `value` |
| `region_alteration` | `proteinConsequencePrediction.regionWithSomeEvidenceAffected` | yes | |
| `mechanism_match` | `criticalRegion.mechanismEvidence` | yes | |

**`exon-relevance-assessment`** (`CDS_PRD_EXON_REL`, `MIS_PRD_EXON_REL`, `NUL_PRD_EXON_REL`, `SPL_PRD_EXON_REL`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `initial_points` | `line:_PRD_INIT.score` | yes | family-relative: the leading underscore stands for the family prefix, as in the registry titles (`_EXON_REL`); the line is `x_PRD_INIT`, or `MIS_PRD_INIT_INSILICO` for missense |
| `exon_relevance` | `transcriptRelevance.exonRelevanceTier` | yes | also `exonKnownIrrelevant` |
| `mane_status` | `transcriptRelevance.maneStatus` | yes | |
| `mechanism_type` | `evidence:molecularMechanismRecord.mechanism` | yes | a field of the record's `value` |
| `mechanism_class` | `transcriptRelevance.mechanismClass` | yes | |

**`splice-prediction-assessment`** (`SPL_PRD_INIT_SPLICE`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `splice_prediction` | `splicePrediction.scores` | yes | nested per-event keys; also `predictor` |

**`splice-assay-assessment`** (`SPL_SPA`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `aberrant_product_level` | `spliceAssayResult.aberrantProductLevel` | yes | |

**`functional-assay-assessment`** (`CDS_FXN`, `MIS_FXN`, `NUL_FXN`, `SPL_FXN`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `assay_result` | `functionalAssayResult.result` | yes | also `functionalClass`, `functionalScore` |
| `calibrated_weight` | `functionalAssayResult.calibratedStrength` | yes | also `oddsPath`, `calibration` |

**`informative-variants-assessment`** (`CDS_INF`, `MIS_INF`, `NUL_INF`, `SPL_INF`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `informative_variant` | `informativeVariant.variant` | yes | |
| `classification` | `informativeVariant.classification` | yes | |
| `aa` | `informativeVariant.aminoAcid` | yes | also `distinctFromVbc` |
| `grantham` | `informativeVariant.grantham` | yes | also `granthamDistance`, `vbcGrantham`, `vbcGranthamDistance` |
| `motif_qualifying` | `criticalRegion.kind` | yes | VBC-level; seen on `x_PRD_INIT` lines, not on `x_INF` lines |
| `star_rating` | `informativeVariant.reviewStatus` | yes | |

## Shared cell patterns

These patterns sit beneath leaf codes in several families, so the `DataItem` they read depends
on the code. The path names the most common case; the notes name the rest.

**`case-count-grouping-assessment`** (cells under `CLN_AFF`, `CLN_ALT`, `CLN_DNV`, `CLN_UAF`,
`LOC_SEG`, `POP_HMZ`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `case_group` | `affectedCaseObservation.phenotypeSpecificity` | yes | the line's code names the cell; it is chosen from the observation's fields (`phenotypeSpecificity`, `testingExtent`, `zygosity`, `secondAllele`). Other families: `alternativeCauseObservation`, `deNovoCaseObservation`, `unaffectedIndividualObservation`, `segregationObservation`, `homozygoteTally` |
| `count` | `affectedCaseObservation.case` | yes | one observation per case; the count is the number of observations on the line. `POP_HMZ` cells use `homozygoteTally.count` |

**`band-selection-assessment`** (cells under `LOC_PHE`, `POP_FRQ`)

| key | path | seen in bundles | notes |
|---|---|---|---|
| `value` | `locusPhenotypeSpecificity.diagnosticYield` | yes | `POP_FRQ` cells band `alleleFrequency.faf` against `daft.value` |

## Totals

58 data items across 21 patterns: 54 `yes`, 0 `no`, 4 `unverified`.
