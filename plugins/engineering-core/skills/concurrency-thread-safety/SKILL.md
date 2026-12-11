---
name: concurrency-thread-safety
description: "Use for shared mutable state or concurrency defects in .NET. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Concurrency Thread Safety

## Trigger and scope
Use for shared mutable state or concurrency defects in .NET. Avoid global locks without contention evidence.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Identify ownership and atomic operations.
2. choose immutability or minimal locks.
3. use concurrent collections appropriately.
4. avoid lock across await.
5. bound work.

## Decision criteria and failure modes
Avoid global locks without contention evidence. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Stress test race conditions, cancellation and invariants. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
