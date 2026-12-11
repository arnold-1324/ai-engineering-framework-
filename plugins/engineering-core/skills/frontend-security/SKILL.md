---
name: frontend-security
description: "Use for browser attack surface and untrusted content. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Frontend Security

## Trigger and scope
Use for browser attack surface and untrusted content. Do not put credentials in browser bundles.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Avoid unsafe HTML.
2. sanitize necessary rich text.
3. use CSP, origin restrictions and CSRF protections.
4. audit dependencies and remote scripts.

## Decision criteria and failure modes
Do not put credentials in browser bundles. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test XSS payloads, unsafe URLs and cross-origin requests. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
