---
name: redis-engineering
description: "Use for Redis cache and data structure use. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Redis Engineering

## Trigger and scope
Use for Redis cache and data structure use. Avoid KEYS on production and unbounded collections.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Choose data structures and bounded keys.
2. define TTL, eviction, memory and connection settings.
3. use atomic operations where needed.
4. design failure fallback.

## Decision criteria and failure modes
Avoid KEYS on production and unbounded collections. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test concurrent operations, expiry, eviction and Redis outage. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
