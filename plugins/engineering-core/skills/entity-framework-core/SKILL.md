---
name: entity-framework-core
description: "Use for EF Core data access and query tuning. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Entity Framework Core

## Trigger and scope
Use for EF Core data access and query tuning. Avoid blanket Include, generic repositories and in-memory provider for SQL semantics.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inspect generated SQL and query count.
2. project DTOs.
3. use AsNoTracking for reads.
4. prevent N+1.
5. paginate.
6. choose transaction boundaries and concurrency tokens.
7. index proven predicates.

## Decision criteria and failure modes
Avoid blanket Include, generic repositories and in-memory provider for SQL semantics. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run relational integration tests and compare query count/plan before and after. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
