---
name: microservices-architecture
description: "Use for independently deployable service boundaries. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Microservices Architecture

## Trigger and scope
Use for independently deployable service boundaries. Do not split by technical layer or default to microservices.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Validate ownership, scaling and failure-isolation needs.
2. define bounded services, contracts, data ownership, timeouts and observability.
3. plan migration and rollback.

## Decision criteria and failure modes
Do not split by technical layer or default to microservices. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test service contracts, partial failures and rollout compatibility. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
