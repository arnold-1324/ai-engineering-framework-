---
name: model-serving
description: "Use for deploying batch or online model inference. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Model Serving

## Trigger and scope
Use for deploying batch or online model inference. Avoid GPU serving without workload evidence.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define latency, throughput and freshness.
2. package versioned preprocessing/model together.
3. choose batch or online.
4. set resource limits, timeout, fallback and canary.

## Decision criteria and failure modes
Avoid GPU serving without workload evidence. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Load test p95 and verify model parity, rollout and rollback. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
