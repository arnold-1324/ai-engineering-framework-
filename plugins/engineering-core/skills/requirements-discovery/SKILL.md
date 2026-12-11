---
name: requirements-discovery
description: "Use for unclear business requirements or greenfield initiatives. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Requirements Discovery

## Trigger and scope
Use for unclear business requirements or greenfield initiatives. Do not reask facts already supplied.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map users, workflows, permissions, invariants, edge cases, integrations, traffic, data growth, latency, availability, consistency, RTO/RPO, tenancy, privacy, cost, retention and ownership.
2. prioritize unknowns.
3. ask grouped questions.
4. document reversible assumptions.

## Decision criteria and failure modes
Do not reask facts already supplied. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Validate acceptance criteria with examples and identify unresolved blockers. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
