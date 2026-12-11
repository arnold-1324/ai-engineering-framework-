---
name: react-engineering
description: "Use for React component and feature implementation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# React Engineering

## Trigger and scope
Use for React component and feature implementation. Avoid unnecessary effects, global state and memoization.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Read existing component conventions.
2. keep state local, derive values during render.
3. use effects only to synchronize external systems.
4. split by feature and semantic ownership.

## Decision criteria and failure modes
Avoid unnecessary effects, global state and memoization. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run build, lint and behavior tests including loading/error/empty states. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
