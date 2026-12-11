---
name: event-driven-architecture
description: "Use for asynchronous workflows and domain event integration. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Event Driven Architecture

## Trigger and scope
Use for asynchronous workflows and domain event integration. Do not use events for straightforward synchronous queries.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Choose event versus command.
2. define schema, ownership, correlation, delivery, ordering and idempotency.
3. use outbox if atomic persistence is needed.
4. bound retries and DLQ.

## Decision criteria and failure modes
Do not use events for straightforward synchronous queries. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Simulate duplicates, replay, ordering and downstream outage. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
