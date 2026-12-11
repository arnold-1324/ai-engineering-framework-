---
name: messaging-and-streaming
description: "Use for asynchronous broker or streaming choices. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Messaging And Streaming

## Trigger and scope
Use for asynchronous broker or streaming choices. Avoid broker when direct call meets requirements.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare queue vs log vs pubsub.
2. define delivery, retention, ordering, ack, replay and backpressure.
3. design consumer contracts.

## Decision criteria and failure modes
Avoid broker when direct call meets requirements. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test lag, duplicate delivery, poison events and recovery. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
