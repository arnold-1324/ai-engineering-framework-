---
name: experiment-reproducibility
description: "Use for repeatable experiments and comparisons. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Experiment Reproducibility

## Trigger and scope
Use for repeatable experiments and comparisons. Never overwrite failed runs or cherry-pick seeds.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Record code commit, dataset hash, environment, dependencies, seeds, split and parameters.
2. store metric definitions and raw results.

## Decision criteria and failure modes
Never overwrite failed runs or cherry-pick seeds. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Rerun from clean environment and compare tolerance. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
