---
name: mlops
description: "Use for reproducible ML delivery and lifecycle. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Mlops

## Trigger and scope
Use for reproducible ML delivery and lifecycle. Avoid elaborate orchestration for one-off experiments.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Version data, model and code.
2. build repeatable training pipeline.
3. register validated artifacts.
4. automate promotion with evaluation gates.
5. define monitoring and rollback.

## Decision criteria and failure modes
Avoid elaborate orchestration for one-off experiments. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Reproduce a run from recorded inputs; test deployment and rollback. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
