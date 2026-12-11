---
name: model-monitoring
description: "Use for monitoring model production degradation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Model Monitoring

## Trigger and scope
Use for monitoring model production degradation. Avoid automatic retraining on unverified data.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Track data schema, feature drift, prediction distribution, delayed labels and business metrics.
2. set actionable thresholds with owners.
3. define rollback/retraining triggers.

## Decision criteria and failure modes
Avoid automatic retraining on unverified data. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Replay known drift and test alert delivery and false positives. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
