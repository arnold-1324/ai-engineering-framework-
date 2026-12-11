---
name: modular-monolith
description: "Use for single deployment with multiple business capabilities. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Modular Monolith

## Trigger and scope
Use for single deployment with multiple business capabilities. Avoid separate services without independent scaling or ownership needs.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define feature boundaries, public contracts and data ownership.
2. keep transactions local.
3. prohibit cross-module internal access.
4. document extraction triggers.

## Decision criteria and failure modes
Avoid separate services without independent scaling or ownership needs. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test module isolation and critical end-to-end flows. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
