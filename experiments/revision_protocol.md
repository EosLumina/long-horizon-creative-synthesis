# Study C: controlled whole-document revision protocol

**Preregistration draft v0.2. This is a design, not a registered or executed experiment.**

## Question and estimand

Holding task materials, verified defect, compute budget and complete-document revision opportunity constant, does a verified **structured dependency representation** improve correction without collateral damage compared with a prose rendering of the **same dependency information**? Distinguish the gain from supplying additional dependency information from the gain, if any, due to the representation format.

## Materials and units

A block is a versioned writing commission, a complete frozen document, an independently verified target defect, an applicable evidence/specification/continuity record where needed, and a selected model snapshot. Draw blocks from different genres and independent task families. Task designers must predeclare which obligations truly apply. Use planted and naturally occurring defects as separate strata. Specify target obligations, still-valid obligations, and permitted departures without treating all edits as statements of the same kind. For fiction, plot or character continuity may be the tested obligation; no external scholarly source is required.

## Randomization and treatments

Within each block, run separate fresh contexts under random order. All arms receive the same commission, baseline, verified objection, allowed source material and output/inference budget. Raters remain blinded to condition. Arms:

1. **Inventory:** a list of validated affected and unaffected requirements, without the causal/structural link information.
2. **Dependency map:** the same inventory plus a versioned graph of validated relations among sections, facts, requirements, goals, or narrative events.
3. **Dependency prose:** the same inventory plus the **identical verified relations and locators** in ordinary prose, without graph structure.
4. **Optional reset:** a fresh full revision from the same material and feedback, with matched compute, as an exploratory arm.

Map vs prose estimates representation format with information held constant. Map vs inventory measures combined added information and format. If the graph implies a unique revision, it has contaminated the treatment with the answer; audit this before use. Include nondisruptive or false-positive objections to measure unnecessary editing.

## Outcomes

**Target closure:** proportion of predeclared required changes satisfied, and an all-targets-satisfied indicator.  
**Regression:** fraction of originally valid, still-applicable commitments that were lost or contradicted without warrant; report justified supersessions separately.  
**New faults:** confirmed new major failures, with commission-specific severity definitions fixed before reviewing outputs.  
**Whole-work utility:** independent blind complete-document outcome by task-specific rubric, not one universal 'quality' number.  
**Completion and missingness:** inability to produce a full revision, missing required sections and outputs exceeding budgets.

A result may repair all target facts and still damage the document. Keep `target_resolution_complete` and `clean_revision` separate in the scoring code. The latter is a **bookkeeping definition** based on already-adjudicated statuses, not an automated judgment of prose or quality. Qualitative ratings and hard requirement failures should not be aggregated by an arbitrary weight.

## Evaluation order

(1) Freeze outputs and hash. (2) Two independent human judges assess the anonymous full deliverable against the genre commission, without source lineage or other reviews. (3) When relevant, check objective evidence, specifications, executable examples or continuity bible. (4) Lock reviewer judgments. (5) Reveal original/target information and record changes, regressions and justified replacements. (6) Third adjudicator resolves specified factual conflicts; retain unresolved subjective disagreement. Record attempted unblinding, reviewer qualifications and conflicts.

## Analysis

Preregister primary map-vs-prose effects on target closure and regression, stratified by task family. Report inventory comparisons as an added-information contrast. Treat manuscripts, task families, source families, model versions and repeated runs as clustered rather than independent. Use feasible blocked randomization, mixed-effects or hierarchical bootstrap appropriate to sample size, and confidence intervals. Conduct pilot power simulations before confirmation. Define thresholds for practically meaningful improvement and tolerated harm **per task family**, not by an assumed universal standard. Report missingness bounds, reviewer reliability, sensitivity to the treatment of justified departures, and observed effect heterogeneity.

A single genre or synthetic calibration case cannot establish the umbrella claim. A null result with precise bounds weakens the intervention claim for that task mix; an imprecise null does not. See [Study A and B](experimental_addendum.md), the [benchmark specification](../benchmark/benchmark_specification.md), and [replication](../replication/README.md).
