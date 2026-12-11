---
name: aspnet-core-web-api
description: "Use for ASP.NET Core endpoint and middleware changes. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Aspnet Core Web Api

## Trigger and scope
Use for ASP.NET Core endpoint and middleware changes. Avoid generic repositories or mediator for simple CRUD.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Check runtime and existing conventions.
2. bind validated DTOs.
3. configure exception handling, routing, authentication then authorization.
4. use Problem Details, cancellation, bounded pagination and async IO.
5. maintain compatibility.

## Decision criteria and failure modes
Avoid generic repositories or mediator for simple CRUD. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run integration tests for success, invalid input, auth, cancellation and error response. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
