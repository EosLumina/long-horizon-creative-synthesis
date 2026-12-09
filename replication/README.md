# Reproducing the three synthetic reliability fixtures

Python 3.10+; no external packages needed. From package root:

```bash
python3 replication/score_revision.py benchmark/calibration/technical/judgments.json
python3 replication/score_revision.py benchmark/calibration/education/judgments.json
python3 replication/score_revision.py benchmark/calibration/narrative/judgments.json
python3 replication/test_calibration.py
```

The three `.json` files contain **manually declared judgments**. The script checks those labels and computes separate `target_resolution_complete` and `clean_revision` indicators plus preservation and new-fault summaries. A version fixing every target but removing two independent required features is **not** counted as a clean revision. It cannot determine whether the assigned judgments are defensible or whether a human would find the complete work useful.

The test utility verifies these outputs against `calibration_expected.json`, including failure of `clean_revision` in collateral-regression cases. It is a software unit test, not evidence that an AI model can reliably revise technical, educational, or creative writing.

A future full benchmark must provide versioned briefs, neutral task inputs, all prompts and complete model outputs, allocation logs, budgets, source/continuity checks, blinded individual judgments, adjudication history and inferential analysis. Such a benchmark has **not** been built.
