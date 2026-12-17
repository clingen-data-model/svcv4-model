# Known gaps

This page is a single, organized place to track what this project knows is
missing — separate from [Spec coverage](spec-alignment.md), which tracks
coverage against the SVCv4 *source documents*. This page tracks concrete,
actionable gaps: specific fields, specific pages, specific follow-ups. It
exists to help decide **how** and **where** each gap gets addressed, not to
track SVCv4's own document-by-document completeness.

Nothing on this page is scheduled — it's a staging area for triage, not a
roadmap with dates.

## Model gaps

*Reviewed 2026-12-12 against the November 2026 SM review versions, the registry
(`src/svcv4_model/assessment.py`) and the practice variant set.*

### Code names

Settled 2026-12-14: the registry and the practice-set bundles use the review notebook's
names (for example `CLN_AFF_MONO_SPEC_EXCL`, `CLN_ALT_SAME_ONE`, `CLN_UAF_DOM_LOW`, one
`NUL_PRD_INIT` per family), and `validate_bundles.py` checks that every code a bundle uses
is registered.

| Gap | Area | Notes |
|---|---|---|
| Names the sources still differ on | Source material | The manuscript's summary table calls the CLN_ALT rows "Alt Cause (Variant)" and "(Gene)", where SM 4 Table 4 and the codes say same gene and other gene. The SMs write informative points as amounts on `NUL_INF`, `CDS_INF` and `SPL_INF`, with no PLP, VUS and BLB classes, and give the held prediction-plus-function totals and `SPL_PRD_INIT` no code. |
| `x_INF` class points | PFD | The `x_INF` classes are registered as case types; `NUL_INF`, `CDS_INF`, `SPL_INF`, `REG_INF` and `NCG_INF` carry the SM 19 schedule as group parameters (±1 per variant, ±1 once if any is P or B), not as per-class points. The SM 19 eligibility gates and the narrower path caps are params too. The reference scorer caps those paths in its branch tables, but does not apply the eligibility gates or drop P/LP variants on the benignity-only paths. |

### REG and NCG

| Gap | Area | Notes |
|---|---|---|
| REG and NCG in the code list | PFD | The manuscript names `REG`, `NCG` and their `_PRD`, `_FXN` and `_INF` as standard codes; the code list's held `_PRD_FXN` and `_PRD_INIT` nodes are its own and stay provisional. `REG_PRD_INIT` and `NCG_PRD_INIT` carry the SM 17 tables. No practice variant is in a promoter, UTR or RNA gene. The reference scorer (`reference_score_regulatory_noncoding`) reads both tables and the caps from the code list. |
| REG and NCG routing | PFD | `PFD_ROUTE_MAP` has `regulatory` (REG, and SPL when a splice effect is likely) and `non-coding gene` (NCG; NUL for a whole-gene deletion; SPL when a splice effect is likely), with SM 17's gates. The distal-element gates and the one-gene-only gate are recorded but do not stop routing; the PFD description states them. |
| REG and NCG data items | PFD | `REG_PRD_INIT` reads `regulatoryImpactPrediction.criterion` and `NCG_PRD_INIT` reads `criticalRegion.kind`; `regulatoryImpactPrediction` has no model or example yet. |
| REG / NCG held cap | PFD | SM 17 gives the held prediction-plus-function cap as +9.0 in one place and +10.0 in another; its text writes `NUL_PRD_` where the figures say `REG_PRD` / `NCG_PRD`. Raise with the authors. |

### Data shapes

| Gap | Area | Notes |
|---|---|---|
| DataItem `value` shapes have no model | Practice set | The 143 DataItem shapes in the bundles were written per variant; there is no model for them in `src/`. About 50 attributes are one-offs (keys shaped for one example, or a second name for something held elsewhere), e.g. tissue names inside pext keys. |
| Two splice-prediction shapes | Practice set | `splicePredictionRecord` items and SpliceAI prediction results hold the same facts in different shapes. |
| Other variants of interest | CLN | SM 4 Tables 1 and 2 put a proband with a candidate VUS on an `OPEN` case type; a P/LP variant that explains the phenotype is recorded under `CLN_ALT`. The code list now reads `affectedCaseObservation.additionalVariants`, each with its classification, on the `CLN_AFF` case types, but no practice bundle carries it yet, so a proband placed on `OPEN` because of a VUS has nothing on the line that says so. No practice variant needs the VUS route yet. |
| Cancer hotspot record | CLN | The hotspot rows need a record of the tumour-sample count and significance (proposed `cancerHotspotRecord`); none exists. Whether the award is once per VBC or once per affected proband is open with the authors, so the hotspot case types still count `affectedCaseObservation.case`. |
| Pending lookups | Practice set | 9 bundle values are placeholders awaiting lookup (allele number at the site). |
| Reasons missing on ND and NA lines | Practice set | Many ND and NA lines have no reason (e.g. all 14 POP_HMZ NA lines, 21 LOC_PHE ND lines, SPL NA lines), so "not eligible" can't be told from "nothing found". |
| Practice lines to recheck | Practice set | ACVRL1 `PRD_EXON_REL` scores 0 × 1.0 where the multiplier should be skipped (NA); DYSF `MIS_INF` scores 0.0 on a variant that doesn't qualify (ND); PKP2 is intronic but scored on NUL as well as SPL; RS1 `NUL_INF` counts stops in another exon. |

### Case model

| Gap | Area | Notes |
|---|---|---|
| Rule enforcement (`validate_case`) | Case model | Applicability-matrix rules are stored/documented, not enforced at validation time. Deferred since the Case model's initial design (PR #17). |
| Case aggregation & counting | Case model | Aggregating/counting multiple proband observations within a workflow. Deferred since PR #17. |
| SVCv4 point-mapping | Case model / Statement | Mapping aggregated case evidence to the SVCv4 point system, one workflow at a time. Deferred since PR #17. |
| Variant `classification` is a placeholder `str` | Case model | `AdditionalVariant.classification` and `CompoundHetVariant.classification` are free-text `str` (e.g. `"P"`/`"LP"`), not the `VariantClassification` enum. The CLN scorers normalize via `_classify`; typing these fields as `VariantClassification` would remove the string handling. |
| No `de_novo` field on `Case` | Case model | CLN_DNV requires a de-novo occurrence, but `Case` has no `de_novo` field (only `confirmed_parental_relationship`, which is parentage confirmation). `reference_score_cln_proband` **infers** de-novo from `relatives` — both parents present (`parent_of_proband=TRUE`) and both VBC-absent (`vbc_exists=FALSE`), with `confirmed_parental_relationship=TRUE`. A curator who doesn't capture the parents-are-VBC-negative relatives will silently under-score CLN_DNV. |
| No explicit affected-status field | Case model | The per-proband CLN combine infers "affected" from `pheno_specificity_for_mde ∈ {SPECIFIC, CONSISTENT}` (else the unaffected/CLN_UAF path). A genuinely affected proband recorded with only `INCONSISTENT`/absent phenotype specificity is routed to CLN_UAF. SM 4 L186's CLN_ALT "multiple genetic contributions" MDE exclusion is likewise not modeled (only the AR exclusion is enforced). |
| Non-segregation not explicitly captured | Case model | SM 5's LOC_PHE (and LOC_SEG) key off **non-segregation** events, but `CaseRelative` has no non-segregation flag. `reference_score_loc_phe` infers it (the two-case rule: affected + VBC-absent; or unaffected VBC-carrier at near-100% penetrance). Rule (b) is **not yet zygosity-gated**, so an unaffected **XLR** het carrier can trip it — the needed fields (`relative.sex`, `relative.vbc_zygosity`) *are* captured ("data available, not gated"); rule-(b) suppression stays `{AR}` per the settled design. Diagnostic yield is also a free-text `str` (`"90%"`) parsed to a percent — a leading `>` is treated as a floor; a bare proportion with no `%` below 1.0 (`"0.9"`) is scaled to a percent, but a `"1 in N"` ratio (parses to `1.0`) still misparses (curators should record a percent). |
| LOC_SEG Figure-2 entry gate not captured | Case model | SM 5 Figure 2 gates co-segregation scoring on **>1 locus** *and* a **phenocopy rate very low/zero**. The code list reads both (`segregationObservation.multipleLoci` on `LOC_SEG`, `phenocopyRateLow` and `ageMatchedPenetrance` on its cells), but the case model has no field for either. `reference_score_loc_seg` **assumes the gate is satisfied** and flags it in provenance. Two further reference-scorer choices are flagged for confirmation: unaffected non-AR co-segregants are counted only at near-100% penetrance (the AR `+0.4` is not penetrance-gated), and a **semidominant** non-segregation is **not** given the `−4.0` flip (only AD / AR-homozygous / X-linked are, per the SM 5 Figure 2 note). |
| Locus evidence on an allele with several variants | Case model | `LOC_PHE` and `LOC_SEG` evidence implicates a **locus/allele** — via a phenotype-to-gene match or via genetic linkage — not a specific variant. When an allele carries a single clinically relevant variant (the common case, and the only one this model currently represents), that distinction doesn't change anything in practice. When an allele carries more than one clinically relevant variant, the evidence must be apportioned across them rather than applied to just one — a case this model doesn't yet handle. |

## Documentation / content gaps

| Gap | Area | Notes |
|---|---|---|
| POP scoring computation | POP | POP_FRQ/POP_HMZ evidence *inputs* are now modeled (`PopulationEvidence`); what remains is the point computation (FAF-vs-DAFT fold-change and the POP_HMZ tally — deferred with the other rule/method enforcement) plus the DAFT binning lookup grids and pathogenic-variants list, not yet modeled structurally. See [Rules as documented: POP](rules/pop.md). |
| Full PFD modeling | PFD | The four shared sub-modules (SM 7/18/19/20), the variant-agnostic scaffold (`PfdCodeAssessment`), the **complete Missense workflow** (`MissenseAminoAcidAssessment`, `MissenseSpliceAssessment`, `MissenseAssessment`), the **Nonsense workflow** (`NonsenseAssessment`, three branches), the **Frameshift workflow** (`FrameshiftAssessment`, five branches → `NUL_`/`CDS_`), the **In-Frame InDel workflow** (`InframeIndelAssessment`, two branches → `CDS_`), the **Canonical Splice workflow** (`CanonicalSpliceAssessment`, five color paths → `SPL_`), the **Intronic & Synonymous workflow** (`IntronicSynonymousAssessment`, five splice paths → `SPL_`, reusing the shared `Splice*` vocabulary), the **Exon Deletion workflow** (`ExonDeletionAssessment`, six branches → `NUL_`/`CDS_`), the **Exon Duplication/Gain workflow** (`ExonDuplicationAssessment`, six scored branches + whole gene by triplosensitivity → `NUL_`/`CDS_`), the **Start-Lost workflow** (`StartLostAssessment`, three branches → `NUL_`/`CDS_`), and the **Stop-Lost workflow** (`StopLostAssessment`, two branches → `NUL_`/`CDS_`) are now modeled (inputs only). the **Regulatory and Non-coding RNA Gene workflow** (`RegulatoryNoncodingAssessment`, four paths → `REG_`/`NCG_`, or `NUL_` for a whole RNA gene deletion; SM 17). What remains: the multiplier/scoring computation. See [Rules as documented: PFD](rules/pfd.md) and the [variant-type pathways](../explore/pathways/index.md). |
| Workflow decision-tree diagrams | Documentation assets | The official "Workflow Images" Drive folder (linked from the SVCv4 Pilot Launch announcement) is currently empty. Dozens of named figures are referenced throughout the supplements (missense/nonsense/frameshift/splice flow diagrams, the DAFT derivation diagrams, etc.) — need to follow up with the SVCv4 Working Group (Alicia Byrne / Steven Harrison) for official, releasable versions before embedding any. |
| Practice-variant targets differ from cell scores | Practice Variant Set | For some practice variants, the illustrative target scores in the source material differ from the cell scores the documented rules give. The notes that reconciled the two lived on the scoring-map pages and were retired with them. Open. |

## Working Group follow-ups (suspected source issues)

Open questions surfaced while building the reference scorer where the Supplementary
Material is ambiguous or appears internally inconsistent. The reference scorer encodes
each **faithfully to the documented rule** and flags the assumption in its `provenance`;
these are candidates to raise with the SVCv4 Working Group for confirmation.

| Item | Source | Notes |
|---|---|---|
| Splice open questions | SM 6, 11, 12 | SpliceAI scores of exactly 0.1 and 0.2 fall in no band; the code list treats them as indeterminate. The lower-orange in-frame predictor award differs between text and figures (SM 6 up to +2.0 or +0.5; SM 11 +0.5 or +1.0); the code list uses the figures. No SM path takes `SPL_SPA` or the held `SPL_PRD` + `SPL_SPA` below −2 / −3, though Table 3 floors both at −6. SM 6 violet dropped the controlled-experiment limit on splice assays; the other blue and violet paths keep it. All with the authors. |
| Functional assay open questions | SM 20 | How an assay without benign controls is coded (`x_FXN_NA`, or no line); which OddsPath-to-points conversion and rounding apply, and which MaveMD calibration when several exist; whether `SPL_FXN` on a missense splice path must assay the mis-spliced product. All with the authors. |
| SM 4 CLN_CCS benign value | SM 4 | SM 4 assigns a case-control OR `>5.0` the pathogenic value `CLN_CCS_+4.0`, and notes an OR "near to, or less than 1.0 should be evidence of benignity" — but gives **no CLN_CCS benign point value**. The reference scorer records `0.0` for a low OR and flags the benignity direction in provenance. SM 4 Figure 1 also sends an OR of 5.0 or less to a statistician for lesser points, and manuscript Table 3 leaves the cap to be set; the code list has no range for `CLN_CCS`. Open with the authors. |
| SM 5 LOC_PHE bands | SM 5 | Figure 1 gives every band (`<33% or unknown→0`, `33–50→+1`, `51–67→+2`, `68–81→+3`, `≥82→+4`); only the prose's ">83%" example disagrees (Q29). With no yield data, Figure 1 gives 0.0 and the prose allows ND (Q28); the code list keeps Figure 1 until the authors answer. |
| NUL / CDS initial points and caps | SM 13, SM 14 | Four questions are with the authors; the registry keeps the current values. SM 13 Figure 8 (violet) opens with `−1.0` and `0.0` rows but outputs `CDS_PRD` `0.0` to `+6.0`; SM 13 Figure 17 and SM 15 Figure 8 have a `0.0` row (no functional data) where the text gives `−1.0` only; a whole-gene duplication with no triplosensitivity evidence is both `CDS_PRD_0.0` and `CDS_PRD_NA` in SM 14 (the model keeps `WHOLE_GENE`); SM 14 blue and violet floor the parent at `−1.0` while their informative variants reach `−8.0`. |
| Elongating frameshift: which path is kept | SM 9 | SM 9 says to score the violet and lower green paths and keep the more pathogenic, never adding them (RUNX1: violet +4.0, lower green +2.0). Whether the rule makes that comparison from the facts on the line or the analyst makes it, and whether the losing path is recorded, is open with the authors (Q182). The practice data record the kept path only. |
| REG_PRD floor | SM 17, manuscript Table 3 | Table 3 gives `REG_PRD` −1 to +6, and the code list follows it, but no SM 17 Figure 4 row is negative. Is a −1 row intended? The reference scorer holds `REG_PRD` at 0 or above until the authors answer. |
| Mitochondrial nonsense and frameshift | SM 22 | With no NMD in mtDNA, the code list does not ask `nmdPredicted` for a mitochondrial VBC. Does an mtDNA nonsense or frameshift VBC route to `CDS` or `NUL`? |
| SM 6 start-lost cross-reference | SM 6 | SM 6 sends a missense VBC at Met1 to the start-lost diagram but cites SM 16; start lost is SM 15. |
| Global sum clamp unspecified | SM 1 / GA4GH spec | SM 1 defines **Pathogenic** as open-ended (`≥ +10.0`) and **Benign** as `≤ −4.0`, but the GA4GH JSON `scale` (`svc-v4-ga4gh-spec.md`) gives `maximum: 10.0` / `minimum: −8.0`. No supplement states whether the **summed** point total is clamped. `reference_classify` does not clamp (faithful to SM 1), and the cross-code combine (`reference_combine_case`) sums the family totals **unclamped** — the settled reference-scorer choice. A candidate to confirm with the working group. |
| SM 3 Figure 1: the ≥15× stop and CLN per bin | SM 3 | At 15× the DAFT or more, unless another source classified the VBC P/LP, Figure 1 gives POP_FRQ −6.0 and every other code NA; the prose makes this optional. At −3.0, case-control and confirmed de novo evidence may be applied with caution. The code list carries the stop on `SVCV4` (`high_frequency_stop`, optional, Q2/Q3 open); the reference scorer has no stop and keeps its POP_FRQ gate (CLN_AFF and CLN_DNV NA unless POP_FRQ is 0.0 or −1.0). |
| SM 3: a set-aside FAF is NA, ND or NE | SM 3 | SM 3 sets the FAF aside where the AF is not robust (low allele number, e.g. a gnomAD low-complexity-region flag; complex SVs; indels near 50 bp). Which coded result POP_FRQ then takes is open with the authors (P19/Q153). |
| SM 5 LOC_SEG floor | SM 5, Table 3 | A non-segregation scores LOC_SEG −4.0 (Figure 2), but Table 3 and the SM 5 text give 0 to +4. The code list keeps −4.0 to +4.0 (open, Q173). |
| AD + AR merged into a semidominant MDE | SM 3, 21 | SM 21 allows dominant and recessive disease to be merged into one semidominant MDE. Who decides, and whether an in-trans deletion of one gene or less uses the compound-heterozygous rows, is open with the authors (N4/N5). |
| NE in the practice bundles | Manuscript | The manuscript adds NE (not evaluated) beside NA and ND; the validator and explorer accept it. Whether published bundles should carry NE lines is open with the authors (N3). |
| SM 2 reversed code prefix | SM 2 | SM 2 maps PS1 to `PRD_MIS_` (the model's `MIS_PRD_`). It reads as an author typo; the model uses the `MIS_` prefix. To report to the authors. |
| SM 4 CLN open questions | SM 3, 4 | Open with the authors, with the code list unchanged: whether CLN_AFF and confirmed CLN_DNV probands may score at POP_FRQ −3.0; whether CLN_UAF and CLN_ALT score when POP_FRQ is −3.0 or −6.0 (SM 4 Figure 1 zeroes all CLN codes; SM 3 allows benign evidence); whether Y-linked MDEs are in scope for Table 1 and CLN_DNV; which bin takes a de novo rate between 49% and 50%, or between 9% and 10%; whether SM 18 exon weighting applies to CLN_DNV on top of the transcript gate; and whether SM 4's "practical cap" of +10.0 caps CLN or only marks where counting may stop. |
| SM 4 Figure 1 (CLN flow) is image-only | SM 4 | SM 4 Figure 1 authoritatively encodes the CLN branch structure — the CLN_CCS-vs-individual-counting decision, the exact **POP_FRQ gate** (award CLN pathogenic codes only when POP_FRQ is 0.0/−1.0), and the "CLN_DNV could still be added" exception. The prose (L10/L25/L27) gives thresholds but not the full branch logic. These are Inc 3c concerns; per-proband routing (Inc 3a) is fully in SM 4 *text*. A candidate to confirm with the working group. |
| SM 5 LOC_PHE non-segregation under AR | SM 5 | SM 5's "Note Regarding Non-segregation in AR" argues an AR non-segregation may reflect *another causative locus* rather than benignity (the BBS example) — so whether a rule-(a) non-segregation should **zero LOC_PHE at all under AR** is under-specified (SM 5's only worked LOC_PHE non-seg example, TSC2, is dominant). The reference scorer zeroes conservatively and flags the caveat in provenance; this may over-negate. A candidate to raise with the working group. |

## How to use this page

When picking up one of these: move the detail into a proper spec (see
`docs/superpowers/specs/` for the convention this project uses) before
implementing, and remove or update the row here once it's underway. This page
should stay short enough to scan, not become its own backlog-management
system.
