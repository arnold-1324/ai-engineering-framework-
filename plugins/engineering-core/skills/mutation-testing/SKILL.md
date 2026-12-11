---
name: mutation-testing
description: "Use for test-suite effectiveness evaluation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Mutation Testing

## Trigger and scope
Use for test-suite effectiveness evaluation. Avoid running full mutation suite for every minor change.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Target critical business logic.
2. select supported mutation tool.
3. classify killed/survived/equivalent mutants.
4. improve behavior assertions.

## Decision criteria and failure modes
Avoid running full mutation suite for every minor change. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Rerun relevant mutations and normal test suite. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
