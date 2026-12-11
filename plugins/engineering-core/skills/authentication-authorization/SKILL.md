---
name: authentication-authorization
description: "Use for access control in backend applications. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Authentication Authorization

## Trigger and scope
Use for access control in backend applications. Never trust client role checks.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Distinguish identity and permission.
2. enforce resource and tenant ownership server-side.
3. default deny.
4. use policies and explicit claims.
5. redact auth data.

## Decision criteria and failure modes
Never trust client role checks. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test unauthenticated, unauthorized, cross-tenant and privileged requests. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
