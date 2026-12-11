---
name: linq
description: "Use for LINQ queries and projections. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Linq

## Trigger and scope
Use for LINQ queries and projections. Avoid clever query chains that reduce readability.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Distinguish IQueryable from IEnumerable.
2. keep translatable filters/projections before materialization.
3. avoid multiple enumeration.
4. preserve null semantics.

## Decision criteria and failure modes
Avoid clever query chains that reduce readability. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Inspect generated SQL or execution count and test empty/duplicate cases. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
