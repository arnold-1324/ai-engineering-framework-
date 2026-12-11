---
name: api-contract-design
description: "Use for public API schema or contract evolution. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Api Contract Design

## Trigger and scope
Use for public API schema or contract evolution. Avoid breaking schema changes without migration.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define resource semantics, status codes, errors, pagination, idempotency and auth.
2. update OpenAPI.
3. assess version compatibility and consumer ownership.

## Decision criteria and failure modes
Avoid breaking schema changes without migration. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Diff contract and run positive/negative consumer tests. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
