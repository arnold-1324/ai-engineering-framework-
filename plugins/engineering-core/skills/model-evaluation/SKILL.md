---
name: model-evaluation
description: "Use for model quality, robustness and fairness evaluation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Model Evaluation

## Trigger and scope
Use for model quality, robustness and fairness evaluation. Do not tune on the final test set.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Choose task-appropriate metrics and decision thresholds.
2. isolate test set.
3. use temporal/group split where required.
4. compare baseline and slices.
5. quantify uncertainty.

## Decision criteria and failure modes
Do not tune on the final test set. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Record dataset version, confusion/error analysis and calibration where relevant. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
