---
name: database-indexing
description: "Use for database index selection. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Database Indexing

## Trigger and scope
Use for database index selection. Avoid indexing every column.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inspect actual predicates, joins, sort and selectivity.
2. choose composite order and included columns as engine supports.
3. consider write and storage overhead.

## Decision criteria and failure modes
Avoid indexing every column. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare plans and write/read performance; check redundant indexes. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
