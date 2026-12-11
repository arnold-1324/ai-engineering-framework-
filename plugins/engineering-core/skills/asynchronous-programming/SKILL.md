---
name: asynchronous-programming
description: "Use for async .NET IO and cancellation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Asynchronous Programming

## Trigger and scope
Use for async .NET IO and cancellation. Avoid unbounded Task.WhenAll and async void.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Propagate CancellationToken.
2. await IO rather than Task.Run.
3. avoid sync-over-async.
4. bound concurrency.
5. use separate DbContexts for parallel operations.

## Decision criteria and failure modes
Avoid unbounded Task.WhenAll and async void. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test cancellation, exception propagation and throughput under load. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
