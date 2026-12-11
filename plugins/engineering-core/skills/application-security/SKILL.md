---
name: application-security
description: "Use for application-wide security review. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Application Security

## Trigger and scope
Use for application-wide security review. Do not test production or external targets without permission.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inspect auth, input/output encoding, session, SSRF, file handling, access control and supply chain.
2. rank reproducible findings with remediation.

## Decision criteria and failure modes
Do not test production or external targets without permission. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run targeted negative tests and available scanners; distinguish unverified issues. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
