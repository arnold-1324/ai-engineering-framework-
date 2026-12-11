---
name: capacity-planning
description: "Use for traffic resource and growth estimates. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Capacity Planning

## Trigger and scope
Use for traffic resource and growth estimates. Do not treat peak averages as burst limits.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Estimate peak RPS, request mix, service time, concurrency, storage and egress.
2. identify bottlenecks and headroom.
3. document assumptions and sensitivity.

## Decision criteria and failure modes
Do not treat peak averages as burst limits. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Validate with representative load and revise estimates. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
