---
name: typescript-engineering
description: "Use for TypeScript contracts and type safety. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Typescript Engineering

## Trigger and scope
Use for TypeScript contracts and type safety. Avoid any casts that hide invalid assumptions.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use strict settings as supported.
2. model discriminated unions and narrow unknown inputs.
3. validate runtime data.
4. keep types near ownership.

## Decision criteria and failure modes
Avoid any casts that hide invalid assumptions. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run tsc and tests for boundary values. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
