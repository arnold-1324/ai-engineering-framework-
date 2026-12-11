---
name: gcp-observability
description: "Use for GCP workload logs metrics and traces. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Observability

## Trigger and scope
Use for GCP workload logs metrics and traces. Avoid high-cardinality labels and excessive logging.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use Cloud Logging, Monitoring and Trace.
2. define SLOs, alert policies, sampling and retention.
3. propagate context and redact sensitive fields.

## Decision criteria and failure modes
Avoid high-cardinality labels and excessive logging. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test alert routing, correlation and cost under load. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
