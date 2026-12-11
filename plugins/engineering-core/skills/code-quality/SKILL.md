---
name: code-quality
description: "Use for review or implementation with readability concerns. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Code Quality

## Trigger and scope
Use for review or implementation with readability concerns. Avoid formatting churn and speculative refactors.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Read diff and existing conventions.
2. check cohesive functions, names, explicit contracts, error handling and dead code.
3. simplify locally and run native linters.

## Decision criteria and failure modes
Avoid formatting churn and speculative refactors. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run targeted build/tests and inspect diff for unrelated changes. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
