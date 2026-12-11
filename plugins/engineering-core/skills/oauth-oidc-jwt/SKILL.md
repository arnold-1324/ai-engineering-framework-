---
name: oauth-oidc-jwt
description: "Use for OAuth OIDC or JWT integration. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Oauth Oidc Jwt

## Trigger and scope
Use for OAuth OIDC or JWT integration. Do not invent cryptography or decode without validation.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use trusted provider libraries.
2. validate issuer, audience, expiry and algorithm.
3. use PKCE/state/nonce as applicable.
4. rotate keys and refresh tokens safely.

## Decision criteria and failure modes
Do not invent cryptography or decode without validation. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test expired/wrong audience tokens, replay and logout behavior. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
