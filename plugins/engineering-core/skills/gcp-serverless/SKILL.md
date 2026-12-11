---
name: gcp-serverless
description: "Use for event or request driven GCP serverless work. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Serverless

## Trigger and scope
Use for event or request driven GCP serverless work. Avoid long-running work in request handler.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare Cloud Run functions, services and jobs.
2. define trigger, timeout, concurrency, retries, idempotency and identity.
3. use Cloud Tasks when controlled retries needed.

## Decision criteria and failure modes
Avoid long-running work in request handler. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test duplicate events, cold start, timeout and DLQ/failure handling. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
