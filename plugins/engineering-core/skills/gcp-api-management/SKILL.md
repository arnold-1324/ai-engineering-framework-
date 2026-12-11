---
name: gcp-api-management
description: "Use for GCP API gateway and lifecycle. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Api Management

## Trigger and scope
Use for GCP API gateway and lifecycle. Avoid Apigee solely to proxy one simple service.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare API Gateway, Apigee and native load balancing by consumer lifecycle, policies, analytics and cost.
2. configure auth, quotas and timeout budgets.

## Decision criteria and failure modes
Avoid Apigee solely to proxy one simple service. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test auth, routing, rate limits and backend failure. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
