---
name: design-pattern-selection
description: "Use for recurring design problem with candidate patterns. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Design Pattern Selection

## Trigger and scope
Use for recurring design problem with candidate patterns. Never add patterns for aesthetics.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Start with direct implementation.
2. consult pattern matrix only for relevant problem.
3. compare alternative and cost.
4. justify selected pattern and remove redundant abstractions.

## Decision criteria and failure modes
Never add patterns for aesthetics. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test behavior not pattern shape; verify actual simplification or isolation. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
- Read [pattern matrix](references/patterns.md) only for candidate patterns.
