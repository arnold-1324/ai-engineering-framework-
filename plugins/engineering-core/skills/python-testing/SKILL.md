---
name: python-testing
description: "Use for Python test coverage and regression verification. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Python Testing

## Trigger and scope
Use for Python test coverage and regression verification. Avoid mocking the function under test.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use pytest fixtures and parametrization.
2. test boundaries and error paths.
3. isolate network calls and seed nondeterministic inputs.

## Decision criteria and failure modes
Avoid mocking the function under test. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run pytest with exact exit status; use coverage to find missing behavior. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
