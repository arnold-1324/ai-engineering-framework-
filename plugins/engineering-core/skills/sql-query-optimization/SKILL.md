---
name: sql-query-optimization
description: "Use for slow SQL queries or excessive database IO. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Sql Query Optimization

## Trigger and scope
Use for slow SQL queries or excessive database IO. Avoid hints or indexes without evidence.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Capture execution plan and representative parameters.
2. inspect scans, joins, cardinality and statistics.
3. rewrite sargable predicates.
4. add justified indexes.

## Decision criteria and failure modes
Avoid hints or indexes without evidence. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare plan, reads, latency and result equivalence. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
