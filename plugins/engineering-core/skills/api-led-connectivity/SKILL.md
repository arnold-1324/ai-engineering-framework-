---
name: api-led-connectivity
description: "Use for integration platform with system process or experience APIs. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Api Led Connectivity

## Trigger and scope
Use for integration platform with system process or experience APIs. Do not mandate three network tiers.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map consumers and systems.
2. separate system adapters, process orchestration and experience/BFF only for actual reuse or ownership.
3. define OpenAPI, auth, timeout budgets and error mapping.
4. eliminate duplicate business rules and hops.

## Decision criteria and failure modes
Do not mandate three network tiers. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Contract-test each boundary and measure composition latency/failure isolation. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
