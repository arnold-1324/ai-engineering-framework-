---
name: caching-strategies
description: "Use for cache selection and invalidation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Caching Strategies

## Trigger and scope
Use for cache selection and invalidation. Avoid cache for cheap queries or correctness-critical stale reads.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Measure expensive reads and freshness tolerance.
2. compare cache-aside, read-through and write-through.
3. set TTL/jitter, key scope and invalidation.
4. handle stampede with per-key coalescing.

## Decision criteria and failure modes
Avoid cache for cheap queries or correctness-critical stale reads. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test stale data, concurrency, eviction and cache outage; compare hit rate/latency. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
