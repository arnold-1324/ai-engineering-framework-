---
name: deep-learning
description: "Use for neural models justified by data and task. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Deep Learning

## Trigger and scope
Use for neural models justified by data and task. Avoid large neural models for ordinary tabular tasks without evidence.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare simple baselines.
2. choose architecture, batch size and hardware budget.
3. track seeds, loss, regularization and early stopping.
4. monitor overfit.

## Decision criteria and failure modes
Avoid large neural models for ordinary tabular tasks without evidence. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare held-out quality, resource use and stability across seeds. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
