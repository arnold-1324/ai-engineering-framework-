---
name: micro-frontend-architecture
description: "Use for independent frontend deployments or ownership. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Micro Frontend Architecture

## Trigger and scope
Use for independent frontend deployments or ownership. Do not split frontend without independent release needs.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare feature modules first.
2. define shell/remotes, route ownership, auth, shared contract and failure boundaries.
3. plan independent rollout and fallback.

## Decision criteria and failure modes
Do not split frontend without independent release needs. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test remote unavailable, version mismatch and cross-app navigation. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
