---
name: frontend-testing
description: "Use for React UI behavior verification. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Frontend Testing

## Trigger and scope
Use for React UI behavior verification. Avoid brittle snapshots of implementation details.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use existing test runner and user-oriented queries.
2. test interaction and async states.
3. add E2E for critical journeys.
4. control fixtures.

## Decision criteria and failure modes
Avoid brittle snapshots of implementation details. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run relevant unit/integration/E2E tests and inspect failures. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
