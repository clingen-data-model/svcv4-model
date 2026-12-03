# Model reference

!!! warning "Advisory — not yet final"

    The SVCv4 Standards have not yet been finalized and are still changing to
    varying degrees. This reference, generated from the data model, **tracks**
    the Standards authored by the SVCv4 Working Group and changes along with them
    — it is not itself the Standard. Treat it as advisory for now. New to SVCv4?
    Start with [Start here](../start/index.md) and
    [Foundations](../foundations/index.md).

Auto-generated from the [Pydantic data model][src]. Each class shows
its fields with their types, defaults, and descriptions.

[src]: https://github.com/clingen-data-model/svcv4-model/tree/main/src/svcv4_model

---

::: svcv4_model.Statement

---

::: svcv4_model.Proposition

---

::: svcv4_model.Predicate

---

::: svcv4_model.DataItem

---

::: svcv4_model.Method

---

::: svcv4_model.VBC

---

::: svcv4_model.MDE

---

::: svcv4_model.VariantPathogenicityClassification

---

::: svcv4_model.Case

---

::: svcv4_model.CaseTesting

---

::: svcv4_model.CaseRelative

---

::: svcv4_model.CompoundHetVariant

---

::: svcv4_model.WorkflowParameters

---

::: svcv4_model.PopulationEvidence

---

::: svcv4_model.DaftCalculatorInputs

---

::: svcv4_model.MechanismExonRelevanceEvidence

---

::: svcv4_model.InformativeVariantsEvidence

---

::: svcv4_model.FunctionalAssayEvidence

---

::: svcv4_model.ProteinFunctionalAssay

---

::: svcv4_model.AnimalModelEvidence

---

::: svcv4_model.CaseControlStudyEvidence

---

::: svcv4_model.PfdCodeAssessment

---

::: svcv4_model.PfdPredictiveEvidence

---

::: svcv4_model.MissenseAminoAcidAssessment

---

::: svcv4_model.MissensePredictiveEvidence

---

::: svcv4_model.MissenseSpliceAssessment

---

::: svcv4_model.SplicePredictiveEvidence

---

::: svcv4_model.MissenseAssessment

---

::: svcv4_model.NonsenseAssessment

---

::: svcv4_model.NonsensePredictiveEvidence

---

::: svcv4_model.FrameshiftAssessment

---

::: svcv4_model.FrameshiftPredictiveEvidence

---

::: svcv4_model.InframeIndelAssessment

---

::: svcv4_model.InframeIndelPredictiveEvidence

---

::: svcv4_model.CanonicalSpliceAssessment

---

::: svcv4_model.IntronicSynonymousAssessment

---

::: svcv4_model.ExonDeletionAssessment

---

::: svcv4_model.ExonDeletionPredictiveEvidence

---

::: svcv4_model.ExonDuplicationAssessment

---

::: svcv4_model.ExonDuplicationPredictiveEvidence

---

::: svcv4_model.StartLostAssessment

---

::: svcv4_model.StartLostPredictiveEvidence

---

::: svcv4_model.StopLostAssessment

---

::: svcv4_model.StopLostPredictiveEvidence

---

::: svcv4_model.CriticalAminoAcidEvidence

---

## Enums

The value sets used by the classes above. `Predicate` and
`VariantPathogenicityClassification` are listed with the classes.

::: svcv4_model.AgeMatchedPenetrance
    options:
      heading_level: 3

::: svcv4_model.AgeQualifier
    options:
      heading_level: 3

::: svcv4_model.AgeUnit
    options:
      heading_level: 3

::: svcv4_model.AminoAcidRelation
    options:
      heading_level: 3

::: svcv4_model.AnimalModelType
    options:
      heading_level: 3

::: svcv4_model.CoOccurrenceLikelihood
    options:
      heading_level: 3

::: svcv4_model.CriticalityKind
    options:
      heading_level: 3

::: svcv4_model.DaftMethod
    options:
      heading_level: 3

::: svcv4_model.ExonDeletionOutcome
    options:
      heading_level: 3

::: svcv4_model.ExonDuplicationOutcome
    options:
      heading_level: 3

::: svcv4_model.ExonRelevance
    options:
      heading_level: 3

::: svcv4_model.FrameshiftPredictionOutcome
    options:
      heading_level: 3

::: svcv4_model.GenccMechanism
    options:
      heading_level: 3

::: svcv4_model.GeneDiseaseValidity
    options:
      heading_level: 3

::: svcv4_model.InframeIndelBranch
    options:
      heading_level: 3

::: svcv4_model.MOI
    options:
      heading_level: 3

::: svcv4_model.ManeStatus
    options:
      heading_level: 3

::: svcv4_model.MissenseInfCategory
    options:
      heading_level: 3

::: svcv4_model.MissensePredictor
    options:
      heading_level: 3

::: svcv4_model.MissenseSelectedPath
    options:
      heading_level: 3

::: svcv4_model.MolecularConsequence
    options:
      heading_level: 3

::: svcv4_model.MolecularMechanism
    options:
      heading_level: 3

::: svcv4_model.NonsensePredictionOutcome
    options:
      heading_level: 3

::: svcv4_model.PfdParentCode
    options:
      heading_level: 3

::: svcv4_model.Phase
    options:
      heading_level: 3

::: svcv4_model.PhaseConfidence
    options:
      heading_level: 3

::: svcv4_model.PhenoSeverity
    options:
      heading_level: 3

::: svcv4_model.PhenoSpecificity
    options:
      heading_level: 3

::: svcv4_model.PhenotypeReplication
    options:
      heading_level: 3

::: svcv4_model.ProteinAssayType
    options:
      heading_level: 3

::: svcv4_model.Sex
    options:
      heading_level: 3

::: svcv4_model.SimilarityBasis
    options:
      heading_level: 3

::: svcv4_model.SpliceAssayResult
    options:
      heading_level: 3

::: svcv4_model.SplicePredictionOutcome
    options:
      heading_level: 3

::: svcv4_model.SplicePredictor
    options:
      heading_level: 3

::: svcv4_model.StartLostOutcome
    options:
      heading_level: 3

::: svcv4_model.StopLostInterference
    options:
      heading_level: 3

::: svcv4_model.StopLostOutcome
    options:
      heading_level: 3

::: svcv4_model.TriState
    options:
      heading_level: 3

::: svcv4_model.VariantClassification
    options:
      heading_level: 3

::: svcv4_model.Workflow
    options:
      heading_level: 3

::: svcv4_model.Zygosity
    options:
      heading_level: 3
