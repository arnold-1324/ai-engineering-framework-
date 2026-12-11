---
name: secrets-management
description: "Use for secret storage, use and rotation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Secrets Management

## Trigger and scope
Use for secret storage, use and rotation. Never commit secrets or print token values.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inventory secrets and access.
2. use environment injection or managed secret store with short-lived identities.
3. redact logs.
4. rotate exposed credentials.

## Decision criteria and failure modes
Never commit secrets or print token values. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Scan diff/history as authorized and test denied access/rotation. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
