---
name: legacy-modernization
description: "Use for incremental migration of legacy applications. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Legacy Modernization

## Trigger and scope
Use for incremental migration of legacy applications. Avoid big-bang rewrite or unsupported upgrades.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inventory runtime, dependencies and behavior.
2. identify seams.
3. capture characterization tests.
4. migrate small slices using strangler only when needed.
5. maintain rollback and compatibility.

## Decision criteria and failure modes
Avoid big-bang rewrite or unsupported upgrades. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare old/new outputs and deployment recovery. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
