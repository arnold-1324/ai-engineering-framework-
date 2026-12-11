---
name: automated-testing
description: "Use for test strategy for code changes. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Automated Testing

## Trigger and scope
Use for test strategy for code changes. Avoid coverage percentage as sole quality signal.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map acceptance criteria to smallest useful unit/integration/E2E coverage.
2. add regression test before fix where possible.
3. use deterministic fixtures.

## Decision criteria and failure modes
Avoid coverage percentage as sole quality signal. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run actual tests and preserve outputs/exit codes. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
