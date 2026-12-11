---
name: gcp-messaging
description: "Use for GCP Pub/Sub and Cloud Tasks design. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Messaging

## Trigger and scope
Use for GCP Pub/Sub and Cloud Tasks design. Avoid assuming exactly-once end-to-end side effects.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Choose fanout events vs directed task execution.
2. configure retry, ack deadline, ordering where needed, DLQ and service identity.
3. dedupe at application boundary.

## Decision criteria and failure modes
Avoid assuming exactly-once end-to-end side effects. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test redelivery, poison messages, backlog and permissions. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
