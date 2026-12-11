---
name: frontend-state-management
description: "Use for complex React state and server data. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Frontend State Management

## Trigger and scope
Use for complex React state and server data. Avoid global store for local input.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Classify local, URL, server and shared client state.
2. use cache/query library only as needed.
3. minimize global state.
4. derive rather than duplicate state.

## Decision criteria and failure modes
Avoid global store for local input. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test stale responses, navigation, invalidation and concurrent mutations. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
