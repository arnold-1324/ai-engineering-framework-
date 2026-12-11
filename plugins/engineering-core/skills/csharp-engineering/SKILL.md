---
name: csharp-engineering
description: "Use for C# implementation or refactoring. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Csharp Engineering

## Trigger and scope
Use for C# implementation or refactoring. Do not upgrade language/runtime unasked.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Check target framework and nullable settings.
2. use idiomatic types, records only for value semantics, explicit ownership/disposal and cancellation.
3. avoid allocation-heavy abstractions without evidence.

## Decision criteria and failure modes
Do not upgrade language/runtime unasked. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Build with warnings visible and run relevant tests. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
