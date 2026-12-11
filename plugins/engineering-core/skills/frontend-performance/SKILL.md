---
name: frontend-performance
description: "Use for slow frontend rendering or loading. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Frontend Performance

## Trigger and scope
Use for slow frontend rendering or loading. Do not blanket memoize or optimize development-mode timing.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Profile React and network.
2. inspect bundle composition, LCP/INP and waterfall.
3. split routes and remove needless rerenders.
4. memoize measured hot paths.

## Decision criteria and failure modes
Do not blanket memoize or optimize development-mode timing. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare production build size and representative interactions. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
