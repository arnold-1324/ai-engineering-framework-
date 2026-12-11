---
name: secure-coding
description: "Use for security-sensitive code or general secure implementation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Secure Coding

## Trigger and scope
Use for security-sensitive code or general secure implementation. Never implement custom crypto or disable security checks.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Validate untrusted input.
2. parameterize SQL.
3. enforce authorization at resource boundary.
4. use safe libraries and explicit failure handling.
5. redact sensitive output.

## Decision criteria and failure modes
Never implement custom crypto or disable security checks. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test malicious inputs and authorization failures; inspect dependency risk. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
