---
name: distributed-consistency
description: "Use for cross-service invariants and transactions. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Distributed Consistency

## Trigger and scope
Use for cross-service invariants and transactions. Avoid distributed locks/2PC without proven requirement.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Identify invariant owner and consistency needs.
2. prefer local atomic transaction.
3. use outbox and saga compensation for cross-service workflow.
4. define reconciliation.

## Decision criteria and failure modes
Avoid distributed locks/2PC without proven requirement. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test crash, duplicate, reordering and compensation failures. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
