---
name: relational-database-design
description: "Use for relational schema and transactions. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Relational Database Design

## Trigger and scope
Use for relational schema and transactions. Avoid denormalization without measured need.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map entities and constraints.
2. normalize for invariants.
3. choose primary/foreign keys, uniqueness and nullability.
4. define isolation and access paths.

## Decision criteria and failure modes
Avoid denormalization without measured need. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test integrity, concurrent updates and representative query plans. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
