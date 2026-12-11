---
name: api-security
description: "Use for API abuse and access-control review. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Api Security

## Trigger and scope
Use for API abuse and access-control review. Avoid trusting gateway checks as sole object authorization.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map endpoint authorization and object ownership.
2. enforce schemas, body limits, quotas, rate limits and safe error handling.
3. protect tokens and webhooks.

## Decision criteria and failure modes
Avoid trusting gateway checks as sole object authorization. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test BOLA/IDOR, invalid auth, rate limits and oversized requests. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
