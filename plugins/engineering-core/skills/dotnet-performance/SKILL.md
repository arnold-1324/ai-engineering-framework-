---
name: dotnet-performance
description: "Use for measured .NET CPU memory or latency bottlenecks. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Dotnet Performance

## Trigger and scope
Use for measured .NET CPU memory or latency bottlenecks. Avoid premature pooling or unsafe optimizations.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Measure with tracing/profiling or BenchmarkDotNet.
2. isolate allocations, IO, GC and thread pool issues.
3. change hot path only.

## Decision criteria and failure modes
Avoid premature pooling or unsafe optimizations. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare representative warm runs and p95 latency, allocations and correctness. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
