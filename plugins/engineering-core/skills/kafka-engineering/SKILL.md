---
name: kafka-engineering
description: "Use for Kafka producer and consumer reliability. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Kafka Engineering

## Trigger and scope
Use for Kafka producer and consumer reliability. Do not promise exactly-once across external DB and Kafka without proof.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Choose partition key and schema.
2. configure consumer groups, bounded retries and DLQ.
3. persist idempotency and business effects atomically.
4. commit offsets after success.
5. use outbox for DB-to-event.

## Decision criteria and failure modes
Do not promise exactly-once across external DB and Kafka without proof. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test rebalances, duplicate delivery, crash between commit steps and lag. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
