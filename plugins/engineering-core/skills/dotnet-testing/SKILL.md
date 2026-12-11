---
name: dotnet-testing
description: "Use for .NET unit and integration testing. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Dotnet Testing

## Trigger and scope
Use for .NET unit and integration testing. Avoid mocking implementation details.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use existing xUnit/NUnit/MSTest conventions.
2. test business rules and real HTTP/database boundaries where necessary.
3. isolate external dependencies.

## Decision criteria and failure modes
Avoid mocking implementation details. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run dotnet test and report exact failures; check regression reproducer. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
