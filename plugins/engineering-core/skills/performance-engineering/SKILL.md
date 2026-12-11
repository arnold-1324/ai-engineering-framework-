---
name: performance-engineering
description: "Use for system latency throughput and resource improvement. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Performance Engineering

## Trigger and scope
Use for system latency throughput and resource improvement. Avoid premature caching or micro-optimizations.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define baseline and target.
2. profile across client, API, database and queue.
3. prioritize bottleneck.
4. change one factor.
5. preserve correctness.

## Decision criteria and failure modes
Avoid premature caching or micro-optimizations. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare repeated p50/p95/p99, throughput, error rate and resource use. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
