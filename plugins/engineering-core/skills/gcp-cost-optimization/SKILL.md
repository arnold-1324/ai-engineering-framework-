---
name: gcp-cost-optimization
description: "Use for Google Cloud spending and resource efficiency. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Cost Optimization

## Trigger and scope
Use for Google Cloud spending and resource efficiency. Avoid claiming budget alerts cap spending.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inventory workload and billing drivers.
2. rightsize compute, concurrency, storage retention and query scans.
3. compare pricing and egress.
4. set budgets and alerts.

## Decision criteria and failure modes
Avoid claiming budget alerts cap spending. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare projected and observed spend normalized by workload. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
