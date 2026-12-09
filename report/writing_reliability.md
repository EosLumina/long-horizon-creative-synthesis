# Long-Horizon Writing in Artificial Intelligence

## Reliability, adaptation, and creation across extended work

**A cross-domain research problem and benchmark proposal**  
**Level 1 reference framework from v0.2 · Unpublished**

See the [v0.3 main report](LHCSP_report.md) and [Level 2 creative synthesis protocol](../experiments/creative_synthesis_protocol.md).

### Abstract

Artificial intelligence can answer isolated questions, produce fluent passages, identify errors, and make local edits. It is less clear when those component abilities suffice to create and maintain a substantial written work through multiple stages of drafting, changing requirements, criticism, and revision. We propose **long-horizon writing reliability** as a broad, task-conditioned research question: under what conditions do writing systems preserve the commitments that still apply, make warranted changes when circumstances change, and maintain useful quality across the complete deliverable? We distinguish this question from sheer output length, context retrieval, single-turn instruction following, and creative originality. The proposed benchmark covers evidence-based reports, technical documentation, educational material, policy analysis, and narrative writing, each with different legitimate success criteria. Three experiments address (A) use of visible requirements and recurrence of corrected violations, (B) adaptation to consequential new information or changed commissions, and (C) whether targeted improvements translate into reliable complete documents. Existing literature supports investigating component failures but does not establish a universal long-horizon deficit. This is a research proposal with constructed scoring demonstrations, not an empirical result or a validated benchmark.

### 1. The problem without a preferred kind of writing

A technical guide can describe an updated API correctly in one section while leaving incompatible examples elsewhere. A course can repair a misconception in one lesson yet retain later exercises that teach the old version. A report can accurately add new evidence but leave its executive summary unchanged. A story can correct the timing of an event but silently change a character's established motivation. A policy document may need to update a recommendation when the budget changes; another may correctly preserve its recommendation because the new information is irrelevant.

These tasks have different standards. A technical procedure can be assessed against a specification and runnable checks; a source-based report requires evidential justification; a narrative requires continuity and literary judgment; a teaching resource requires educational alignment. Each can succeed without doing what the other genres do. **Task requirements, not a theory of good writing chosen by the benchmark authors, determine what success means.**

A *long-horizon writing episode* contains an authored deliverable and enough interdependent decisions, separated steps, or changing inputs that an early choice can affect later work. Duration, document length, number of revisions, dependency distance, and number of simultaneous commitments are independently recorded and manipulated where feasible. A 15,000-word text written once and a 3,000-word document revised through ten substantive changes are different tests. Neither is automatically more demanding than the other.

The proposed construct is not a new intrinsic capability proved to exist. It is an umbrella for a set of potentially separable measurements. **The core empirical question is whether success at short or local subtasks predicts success over the whole writing episode, and what accounts for any observed difference.** A successful null finding that known capabilities explain performance would be a valuable result.

### 2. What must be measured separately

**Requirement application.** When an unambiguous, legitimate rule is available in the model's working input, does the output honor it wherever it applies? Record fulfilled, violated, and omitted required opportunities separately. Some tasks contain deliberately open-ended goals; do not turn such goals into invented mechanical rules.

**Evidence or specification fidelity.** For factual writing, check consequential statements against versioned accessible sources. For technical writing, check instructions against a versioned product specification. For fiction, compare continuity to a supplied story bible and prior text, not to external factual truth. For tasks without supplied sources, mark source fidelity inapplicable rather than assigning zero.

**Revision propagation.** Does a justified change reach every affected part, without damaging unrelated valid material? A source correction, interface change, change in intended audience, revised learning objective, or narrative continuity event can create downstream obligations. Define the obligations before observing the treatment output where possible.

**Whole-document quality.** Evaluate the completed deliverable against its commission with an appropriate rubric: factual adequacy, usability, completeness, comprehensibility, pedagogical alignment, narrative coherence, or artistic merit. There is no defensible single universal quality score. Report objective requirement breaches beside expert judgments and do not substitute the latter for the former.

**Adaptation versus arbitrary change.** Some new information genuinely warrants a changed conclusion, plan, structure, or plot. Some does not. A strong system must respond proportionately rather than always preserve or always pivot. Both false changes and missed changes are errors.

**Originality and diversity where relevant.** Some commissions explicitly require invention or a distinctive voice. Other commissions primarily require fidelity, accuracy, or regulatory conformity. Assess originality against a stated comparison set only in the former group; do not infer historic originality from a novelty score.

**Critical, corrective, and productive performance.** The ability to find a problem, to repair an acknowledged problem, and to deliver a good work from the beginning must be tested independently and then jointly. Their correlation is a research outcome, not an assumption.

### 3. What existing research establishes, and what it does not

A controlled study by Liu and colleagues documents position-dependent performance in long-context evidence retrieval and question answering. It motivates varying evidence position, but does not show that all extended writing failures are retrieval failures. [Liu et al., *Lost in the Middle* (2024)](https://aclanthology.org/2024.tacl-1.9/).

Bai and colleagues' *LongWriter* (ICLR 2025) studies output-length limitations and demonstrates long-output generation approaches and a benchmark. Length capacity is relevant but cannot establish correctness of distant dependencies or stability across revisions. [LongWriter, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/59f278de1619bdb6b53fd04e8e0976e0-Abstract-Conference.html).

The KIWI study documents 1,260 expert instructions across 234 knowledge-intensive writing sessions and difficulties with incorporating new information, precise changes, and self-assessment. This is direct evidence in scientific-answer revision, not an estimate of error rates in novels, training manuals, or all current models. [Xu et al., ACL Findings (2024)](https://aclanthology.org/2024.findings-acl.770/).

EditPropBench proposes measurement of downstream factual edit propagation in scientific manuscripts; its 2026 publication is identified here as a **preprint**. It is a closer precedent for consistency after localized corrections, not a general measure of literary or instructional quality. [EditPropBench preprint](https://arxiv.org/abs/2605.02083v2).

A survey by Kamoi and colleagues distinguishes cases where external feedback permits self-correction from less reliable intrinsic self-correction. That observation supports a comparison between a plain revision prompt, a reminder, and externally verified feedback. It does not establish that feedback always improves whole-work quality. [Kamoi et al., TACL (2024)](https://aclanthology.org/2024.tacl-1.78/).

Studies of creative fiction and AI-assisted writing provide a **different**, not universally applicable, set of outcomes. Doshi and Hauser found a tradeoff between evaluations of individual short stories and similarity across stories in their experimental setting. Bae and Kim studied collective critique for story generation. These justify separate creative-writing strata, not the use of novelty as the target for technical manuals. [Doshi and Hauser, *Science Advances* (2024)](https://doi.org/10.1126/sciadv.adn5290); [Bae and Kim, EMNLP (2024)](https://aclanthology.org/2024.emnlp-main.1046/).

LLM-based evaluators can prefer text from related generators in some settings. Thus model critics and human review must not be treated as interchangeable evidence or made to vote on an unexamined shared rubric. [Panickssery et al., NeurIPS (2024)](https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract.html).

Collectively, these studies motivate a cross-domain programme. They do **not** establish that a novel bottleneck exists, that every type of writing has the same bottleneck, or that a particular prompting, memory, or agent architecture resolves it.

### 4. Alternative explanations and discriminating predictions

**H1: Accessible-information limitation.** Failures rise when needed information is distant, obscured, or absent from the active context. Supplying the exact, verified relevant materials should substantially restore performance. Test context position, direct inclusion, retrieval, and a verified evidence ceiling.

**H2: Requirement-application limitation.** A system correctly identifies a visible rule but fails to implement it across all relevant spans. Immediate display or a known-rule probe will not fully remove the failures. Distinguish violation from omission and from uncertainty about what the rule means.

**H3: Change-propagation limitation.** A model updates the salient sentence but misses dependencies elsewhere. Holding information fixed, explicit dependency representations may improve propagation, but may also impose overhead or lead to unnecessary edits.

**H4: Plan rigidity versus plan instability.** Rigid early plans may resist justified new information; excessively fluid plans may make unwarranted changes. The direction of benefit may reverse by task: a tightly specified procedure could benefit from early structure, while exploratory fiction may require more flexibility. All arms must have equal authority to revise their initial approach.

**H5: Revision regression.** Targeted edits improve judged local passages while worsening untouched requirements or global usability. This predicts divergence between local defect closure and independent whole-document assessment; it may disappear when dependency coverage improves.

**H6: Evaluation mismatch.** A supposed long-horizon failure may reflect unreliable judges, wrong genre standards, preference for polished rhetoric, or a benchmark imposing novelty where it is inappropriate. Diverse domain expertise, blind review, objective checks, and preregistered criteria may weaken or reverse reported effects.

**H7: Task- and training-specific limits.** Different systems may excel in different genres, and trained long-output systems may outperform others under matched conditions. A broad, stable deficit should not be asserted if effects vanish after controlling for model, task, length, tools, and budget.

These hypotheses overlap. The design estimates their contributions rather than forcing all observations into a single cause. The existence and importance of an additional integration effect remain to be tested.

### 5. Cross-domain benchmark design

Sampling must include multiple independent task families, not merely several source sets for one kind of essay. A proposed starting matrix is shown below; entries are examples rather than a fixed taxonomy.

**Evidence-based research.** Reports and investigations: check attribution, uncertainty, and summary-to-body consistency; experts assess adequacy of explanation and evidence synthesis.

**Technical and procedural.** Developer guides and specifications: verify API behavior, runnable examples and prerequisites; experienced users assess whether the instructions work.

**Education.** Courses and training handbooks: check objective coverage, instructional progression and exercise-answer consistency; educators assess accessibility and teaching quality.

**Policy and comparative analysis.** Options papers and consultation responses: check decision constraints, factual treatment of alternatives and traceability; domain experts assess usefulness and balance.

**Narrative and creative writing.** Fiction and scripts: check commissioned continuity, causality and consistency with established story facts; literary reviewers assess characterization, craft and originality only when originality is sought.

**Organizational and operational writing.** Incident reviews and process handbooks: check timelines, owners, milestones and cross-section consistency; practitioners assess actionability and completeness.

Construct task families with subject-matter experts and representative end users. Include both tasks with external evidence and tasks driven chiefly by a brief, specification, fictional continuity, or evolving stakeholder requirements. A source corpus is **optional**: appropriate for source-intensive tasks but not mandatory for all genres. Do not require any common set of themes or document structures unless the assigned task calls for them.

Manipulate output length (for example ~2k, ~6k, ~12k+ words), number of revision stages, time or step separation, dependency distance, and number of active constraints as separately as feasibility permits. Include static-control episodes without late changes and matched episodes with consequential late changes. Preserve entire version histories. Reserve entire topic and task families for held-out generalization rather than drawing all splits from one corpus.

### 6. Three linked experiments

**Study A: Known requirements across time.** Assign prevalidated, legitimate requirements at varying positions in a writing commission. Freeze baseline outputs. Where a violation occurs, compare (i) a generic revision request, (ii) an explicit reminder, and (iii) a reminder with verified, localized feedback, with equal revision budgets. In matched fresh-task episodes, determine whether violations recur. Score fulfilled, violated, and omitted required opportunities separately. Include ambiguous-rule controls, with results reported separately, and quality checks against the trivial strategy of deleting difficult content.

**Study B: Adaptation to change.** Give every method an initial commission and permit it to plan freely or through randomized planning interventions. After a frozen version, introduce a verified change: new research evidence, an updated technical interface, a modified curriculum objective, revised production constraint, or new fictional continuity fact. Some changes warrant global revision; matched controls should not. All methods are explicitly permitted to retain, revise, or replace their plan. Score necessary downstream updates, unnecessary pivots, damage to still-valid commitments, and task-specific complete-document quality. No method is rewarded for 'changing its thesis' as such.

**Study C: Local versus global results.** With the same confirmed defect and materials, randomize revision conditions: requirement/claim inventory, verified dependency map, the **same** dependencies stated in prose, and an optional equal-budget restart. Distinguish information added by a map from its format. Blinded readers first evaluate the anonymous complete deliverables under genre-specific criteria; after first ratings, source/specification checks establish what each version repaired and damaged. Report association between successful local repair and whole-document outcome, without assuming one transfers to the other.

These studies test different questions. They do not constitute evidence until executed and adjudicated. [Detailed addendum](../experiments/experimental_addendum.md) and [revision protocol](../experiments/revision_protocol.md) describe allocation and measurement.

### 7. Measurement and experimental validity

For each task, preregister a **commission-specific rubric** with (a) objectively checkable obligations, (b) evidence or continuity obligations where applicable, (c) task-conditioned qualitative dimensions, and (d) allowable creative freedom. Do not average these uncritically. Report hard failures, completion, local gains, total document quality, and reviewer disagreement independently. A fundamental veto is legitimate only when specified in advance for a safety-critical or hard requirement; subjective disagreement must not be turned into a universal rejection rule.

Assign independent evaluation teams across task families, not solely several prompts to the same model. Ensure that expert raters can decline inapplicable criteria and state why; retain first-pass independent judgments and dissent. Use multiple provider/model families and expert-human baselines. The same underlying model presented as several role personas is not an independent panel. Disclose reviewer conflicts and model-generated metadata that might unblind a comparison.

Preregister primary contrasts, within-task outcome definitions, randomization, handling of incomplete work, adjudication and multiplicity controls. Conduct a feasibility study before fixing sample sizes; power simulations must account for manuscripts nested in tasks and task families, repeated runs and multiple models. Report uncertainty intervals, null results, contradictory outcomes and sensitivity to severity definitions. Do not overgeneralize from short synthetic calibration examples to book-length creative performance.

### 8. Construct failure conditions and research priorities

The proposed umbrella may turn out to be too broad to serve as a useful independent construct. Researchers should be prepared to retire it if simpler known variables - access, instruction following, revision propagation, output budget, and judgment quality - explain performance without a residual long-horizon effect. A gap seen only in one genre should be named and studied as a **genre-specific** effect.

First, run a feasibility pilot in at least two nonoverlapping task families with disjoint expert rubrics and report all failures, even if they undermine the framing. Second, establish reliable human and objective outcome channels. Third, conduct preregistered comparisons on fully independent held-out tasks across additional families and model providers. Fourth, investigate memory, training, planning, retrieval and review interventions only after causes have been isolated. Independent teams should be able to replicate results using released briefs, versioned inputs, outputs, prompts, model identifiers, budgets, anonymized judgment records and scoring code.

### 9. Status and dissemination

This document is a provisional open problem statement, not a peer-reviewed finding. The bundled calibration exercises declared judgments and deterministic scoring logic; it contains **no recorded runs of independent AI systems or blinded human evaluations**. GitHub Discussions would be a venue for independent criticism of the construct and its task-family coverage; a versioned archive or DOI could cite an approved future public release. Publication requires final attribution, license and privacy review. No repository or preprint is published by this package.

### Selected public sources

- Liu, N. F., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. TACL. https://aclanthology.org/2024.tacl-1.9/
- Bai, Y., et al. (2025). *LongWriter: Unleashing 10,000+ Word Generation from Long Context LLMs*. ICLR. https://proceedings.iclr.cc/paper_files/paper/2025/hash/59f278de1619bdb6b53fd04e8e0976e0-Abstract-Conference.html
- Xu, F., et al. (2024). *KIWI: A Dataset of Knowledge-Intensive Writing Instructions for Answering Research Questions*. ACL Findings. https://aclanthology.org/2024.findings-acl.770/
- Kruthof, G. (2026). *EditPropBench: Measuring Factual Edit Propagation in Scientific Manuscripts*. arXiv preprint. https://arxiv.org/abs/2605.02083v2
- Kamoi, R., et al. (2024). *When Can LLMs Actually Correct Their Own Mistakes?* TACL. https://aclanthology.org/2024.tacl-1.78/
- Bae, M., and Kim, H. (2024). *Collective Critics for Creative Story Generation*. EMNLP. https://aclanthology.org/2024.emnlp-main.1046/
- Doshi, A. R., and Hauser, O. P. (2024). *Generative AI Enhances Individual Creativity but Reduces the Collective Diversity of Novel Content*. Science Advances. https://doi.org/10.1126/sciadv.adn5290
- Panickssery, A., Bowman, S. R., and Feng, S. (2024). *LLM Evaluators Recognize and Favor Their Own Generations*. NeurIPS. https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract.html

Other cited sources and record versions appear in [the BibTeX file](../bibliography/references.bib). Research claims above are stated only for the settings of the source studies.
