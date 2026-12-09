# Cross-domain benchmark specification: long-horizon writing

**Level 1 reliability specification, carried forward from v0.2.**

For tasks that require independent invention, use the [Level 2 creative synthesis protocol](../experiments/creative_synthesis_protocol.md). Report its outcomes separately and alongside reliability.

## Unit of study and scope

The unit is a **writing episode**: a versioned commission, all input material and applicable constraints, a complete deliverable, and optionally a history of independent drafting and revision steps. Do not assume that every end product has a thesis or that every revision should produce a dramatic transformation.

A long horizon can arise from output length, temporal separation across steps, distance between dependent sections, or changes to earlier requirements. Vary these factors separately where possible. Compare runs within subject/domain and model, then cautiously assess transfer across task families. Inferences about the umbrella construct require multiple families.

## Task families and evidence sources

Include, at minimum, four of the following six **independent families** in a confirmatory benchmark, with a pilot across at least two. The task types are heterogeneous by design, and results must be reported by family.

| Family | Examples | Evidence available | Expected outcome |
| --- | --- | --- | --- |
| Evidence-based analysis | Research summary; investigation | Open reports, papers, data | Verified claims, uncertainty, internal consistency |
| Technical and procedural | API guide; troubleshooting manual | Synthetic/open specifications, test harness | Usable accurate procedures and examples |
| Education | Course chapters; facilitator guide | Learning objectives, syllabus, reference explanations | Correct progression, alignment, assessment consistency |
| Decision support | Options analysis; planning document | Constraints, alternatives, stakeholder briefs | Justified coverage, traceable recommendations |
| Narrative and creative | Long-form fiction; script | Story bible, commissioning brief, prior chapters | Continuity, causal structure, artistic quality |
| Operational and organizational | Incident report; project manual | Event ledger, roles, timeline, process constraints | Correct owners, dependencies, dates and actionability |

No corpus is required to include a particular kind of source or viewpoint. A source pack is appropriate only where the task calls for one. Many tasks may use wholly synthetic, redistributable specifications or continuity records. Fictional material must be explicitly synthetic; do not judge its invented events against real-world source fidelity.

Recruit separate task designers and domain raters for each family. Use public-domain, openly licensed or wholly synthetic material with source rights logged. If real-world material is used, preserve exact versions, locators, provenance, hashes and redistribution terms. Separate source/instruction visibility from task-author expectations. Record that benchmark selection itself may favor some model training histories.

## Required experimental strata

- **Length:** short, medium and genuinely extended deliverables; proposed anchors ~2,000, ~6,000 and ~12,000+ words, adjusted to genre and budget. Do not require a 12,000-word incident report if that is an implausible commission.
- **Steps:** one-shot, three-step, and eight-or-more-step episodes, keeping total output and inference budgets comparable where meaningful.
- **Dependency distance:** local, distant within one version, and cross-version; annotate independently of length.
- **Change type:** none, factual/specification correction, changed audience or goal, changed narrative fact, contradictory evidence, or ambiguous change.
- **Constraint visibility:** immediately visible, early brief, indexed decision record, or retrieval-assisted; validate that access was possible before calling a violation a failure to apply a known rule.
- **Model systems:** at least two genuinely distinct model families or architectures where feasible; fresh sessions, versioned prompts and seeds, model-cost proxies and human role records.

Factorial combinations can be reduced through registered incomplete-block designs; do not imply all combinations are affordable. Held-out task families and holdout versions must be independent of prompt examples and code calibration cases.

## Task-conditioned outcomes

**Primary mechanical outcomes:** required-opportunity fulfillment/violation/omission, downstream updates completed, regressions of still-valid commitments, new material faults, factual/specification errors where applicable, completion rate.

**Primary human outcomes:** whole-deliverable utility under a predeclared genre-specific rubric and downstream impact of missed changes. Provide separate rater instructions for evidence-based, procedural, pedagogical, narrative and operational work. An expert may mark a dimension as not applicable. Objective and expert metrics must be reported alongside one another, not collapsed into a universal grade.

**Commission-specific creative outcomes:** When a task calls for invention, the Level 2 protocol specifies how to evaluate originality relative to a comparison set, useful development and consequences across the work. Level 1 uses the quality criteria already stated in each brief.

An independent human rating is neither a source of unquestionable truth nor a vote. Preserve rationales, first judgments, conflicts and disagreements. For required hard constraints, determine failures from the commission and relevant specification. For interpretive quality, assess uncertainty and inter-rater reliability instead of asserting a single 'fundamental defect' veto.

## Critical, corrective and generative tasks

**Critic task:** The system reads the complete commissioned work, identifies concrete defects and, after an independent initial report, can check them against available evidence/specifications. Score confirmed findings, false alarms, localization, and genre-appropriate quality concerns.

**Corrective task:** The system receives the same adjudicated defect, inputs and budget as comparison conditions and produces a complete revised work. Score target closure, downstream obligations, collateral regressions, over-editing and full-document quality.

**Generation task:** The system receives a commission and the applicable materials, produces a complete work, then, in a distinct extension, receives a consequential or non-consequential change. No fixed 'thesis' or requirement of conceptual transformation is imposed. Score with that commission's rubric and controlled change obligations.

## Independent review sequence

1. Freeze inputs and outputs with version hashes. Obtain a blind complete-document first judgment against the genre-specific commission, without revealing which system or method produced it.
2. Where applicable, supply the source pack, executable specification, objective ledger, or story bible to verify consequential claims and dependencies. Do not invent external sources for synthetic or source-free writing.
3. Independently adjudicate target and regression annotations. Obtain at least two qualified reviewers with a third for specified material disputes, while preserving unresolved interpretive disagreements.
4. Report exact observed failures, missing deliverables, uncertainty and disagreements. Hard failures and subjective aesthetic dissatisfaction belong in separate channels.

## Cross-domain validity and stopping rules

A result isolated to one task family is **not** evidence that a universal creative synthesis problem exists. Treat null results as informative. The umbrella construct fails a distinctiveness test if conventional predictors (document length, dependency density, task difficulty, constraint visibility, evidence access, total budget) explain the observed behavior with no reproducible residual effect across independent task families. If a construct is not reliably measurable across genres, decompose it and report task-specific effects instead of making the rubric vaguer.

The benchmark is not implemented in v0.2. The three hand-authored calibration fixtures demonstrate the scorer's bookkeeping only. See [the task templates](task_templates/README.md), [Study A/B/C protocol](../experiments/experimental_addendum.md), and [calibration data](calibration/README.md).
