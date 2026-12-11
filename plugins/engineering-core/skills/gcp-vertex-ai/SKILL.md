---
name: gcp-vertex-ai
description: "Use for Vertex AI model and GenAI workloads. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Vertex Ai

## Trigger and scope
Use for Vertex AI model and GenAI workloads. Avoid deployment of billable GPUs without approval.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare managed endpoints, batch prediction and training.
2. verify current model availability, region and quotas.
3. define evaluation, IAM, data handling and budgets.

## Decision criteria and failure modes
Avoid deployment of billable GPUs without approval. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Measure quality, latency, cost and rollback with approved resources. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
