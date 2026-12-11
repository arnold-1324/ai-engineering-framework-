---
name: gcp-solutions-architecture
description: "Use for Google Cloud workload design. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Solutions Architecture

## Trigger and scope
Use for Google Cloud workload design. Avoid defaulting to expensive services or deploying without approval.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map SLOs, regional/data residency constraints, ownership and budget.
2. compare Cloud Run, GKE, Compute Engine and managed data/messaging.
3. define IAM, networking and recovery.
4. verify current docs/pricing.

## Decision criteria and failure modes
Avoid defaulting to expensive services or deploying without approval. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Produce cost assumptions, architecture trade-offs and deployment/rollback plan. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
