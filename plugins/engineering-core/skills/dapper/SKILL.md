---
name: dapper
description: "Use for parameterized SQL access with Dapper. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Dapper

## Trigger and scope
Use for parameterized SQL access with Dapper. Do not replace EF Core without measurable benefit.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define typed parameters and projections.
2. manage connection lifetime and transaction scope.
3. use buffered/streaming modes deliberately.
4. enforce timeouts.

## Decision criteria and failure modes
Do not replace EF Core without measurable benefit. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test injection inputs, mapping, transaction rollback and actual database behavior. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
