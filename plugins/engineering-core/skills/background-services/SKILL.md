---
name: background-services
description: "Use for .NET hosted workers and scheduled processing. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Background Services

## Trigger and scope
Use for .NET hosted workers and scheduled processing. Avoid fire-and-forget request tasks.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use BackgroundService with cancellation.
2. create scope per work unit.
3. bound queue and retries.
4. handle shutdown, idempotency and poison messages.

## Decision criteria and failure modes
Avoid fire-and-forget request tasks. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test restart, shutdown, duplicate work and backpressure. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
