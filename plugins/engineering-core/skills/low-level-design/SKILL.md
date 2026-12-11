---
name: low-level-design
description: "Use for complex component implementation requiring precise contracts. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Low Level Design

## Trigger and scope
Use for complex component implementation requiring precise contracts. Skip detailed diagrams for trivial changes.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define responsibilities, interfaces, invariants, state transitions, transaction boundaries and failure paths.
2. specify only needed sequences and data structures.

## Decision criteria and failure modes
Skip detailed diagrams for trivial changes. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Trace edge cases and tests to each interface; check dependency direction. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
