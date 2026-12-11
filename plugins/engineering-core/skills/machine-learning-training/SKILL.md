---
name: machine-learning-training
description: "Use for training predictive models. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Machine Learning Training

## Trigger and scope
Use for training predictive models. Avoid complex model without baseline improvement.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define target metric, split and baseline.
2. choose model by data size/constraints.
3. fit preprocessing inside cross-validation.
4. tune using validation only.
5. track seeds and artifacts.

## Decision criteria and failure modes
Avoid complex model without baseline improvement. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Evaluate held-out set once and report uncertainty and slice performance. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
