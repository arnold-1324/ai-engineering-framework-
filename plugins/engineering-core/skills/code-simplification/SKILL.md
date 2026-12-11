---
name: code-simplification
description: "Use for overengineered or duplicated application code. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Code Simplification

## Trigger and scope
Use for overengineered or duplicated application code. Do not collapse distinct business rules just because syntax looks similar.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Identify behavior and call sites.
2. remove unused layers, branches and dependencies.
3. prefer standard library.
4. preserve public contracts.

## Decision criteria and failure modes
Do not collapse distinct business rules just because syntax looks similar. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run regression tests and compare complexity/diff. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
