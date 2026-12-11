---
name: frontend-authentication
description: "Use for browser authentication and session flow. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Frontend Authentication

## Trigger and scope
Use for browser authentication and session flow. Never use UI guards as sole authorization.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Choose trusted OIDC flow or BFF.
2. secure cookies with CSRF controls where appropriate.
3. handle session expiry and logout.
4. enforce access on server.

## Decision criteria and failure modes
Never use UI guards as sole authorization. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test cross-origin, expired sessions and forbidden navigation. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
