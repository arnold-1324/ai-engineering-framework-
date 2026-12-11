---
name: contract-testing
description: "Use for API and event compatibility across consumers. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Contract Testing

## Trigger and scope
Use for API and event compatibility across consumers. Avoid consumer tests tied to private implementation.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Identify producer/consumer versions and required schema semantics.
2. write contract checks for success/error and backward compatibility.
3. test changes before release.

## Decision criteria and failure modes
Avoid consumer tests tied to private implementation. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run both sides against versioned contracts and report breaking changes. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
