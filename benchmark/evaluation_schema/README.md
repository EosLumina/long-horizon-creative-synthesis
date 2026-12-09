# Adjudicated outcome records: genre-neutral core

A real study must record: task_family, commission/version digest, model/provider/snapshot, condition, document digest, revision stage, input evidence type (sources/specification/learning objectives/story bible/none), applicable rubric version, predeclared target obligations and still-valid protected obligations, independent reviewer IDs, first-pass blind assessments, source/continuity checks where relevant, evidence spans, adjudication reasons and dissent.

A target is marked `resolved`, `open`, or `uncertain`. A previously valid obligation is `preserved`, `regressed`, `justified_departure`, or `uncertain`. New material faults have IDs and preregistered task-specific severity (`minor`, `major`, `fundamental`); a hard veto is appropriate only for an explicit commission or safety-critical requirement. `incomplete` means a full deliverable was not returned and must not be silently omitted from analysis.

The calibration scorer takes a **human-supplied adjudicated record** and calculates separate indicators for all-target closure, observed regressions, new faults, and `clean_revision` under a conservative declared rule. It does not read prose, check factual correctness, validate human judgment, compute artistic merit, or certify successful long-horizon writing. Do not treat calibration scores as model outcomes.

When expanding the actual benchmark, add fields for omissions, extra opportunities, optional and inapplicable criteria, qualitative task-specific scores, inter-rater disagreement, and missing-data reasons; these are not captured by the limited v0.2 calibration JSON. Do not call the script a general evaluator until those are implemented and validated.
