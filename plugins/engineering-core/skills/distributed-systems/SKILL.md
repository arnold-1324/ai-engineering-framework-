---
name: distributed-systems
description: "Use for cross-node coordination and consistency decisions. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Distributed Systems

## Trigger and scope
Use for cross-node coordination and consistency decisions. Do not promise exactly-once across arbitrary systems.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Identify failure model, consistency and availability requirements.
2. design timeouts, backpressure, idempotency and recovery.
3. avoid shared mutable state.
4. quantify network costs.

## Decision criteria and failure modes
Do not promise exactly-once across arbitrary systems. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Inject partition, retry and crash; verify recovery and invariants. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
