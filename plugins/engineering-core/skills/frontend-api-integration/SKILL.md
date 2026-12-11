---
name: frontend-api-integration
description: "Use for frontend network calls and API contracts. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Frontend Api Integration

## Trigger and scope
Use for frontend network calls and API contracts. Avoid fetching inside every presentational component.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use typed client contracts, request cancellation, explicit loading/error states, bounded retry and cache invalidation.
2. handle pagination and auth expiry.

## Decision criteria and failure modes
Avoid fetching inside every presentational component. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Mock server responses and test timeout, invalid payload and race conditions. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
