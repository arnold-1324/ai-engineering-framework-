---
name: api-resilience
description: "Use for outbound HTTP dependency failures. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Api Resilience

## Trigger and scope
Use for outbound HTTP dependency failures. Do not retry non-idempotent writes blindly.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Set end-to-end timeout and per-hop budgets.
2. use HttpClientFactory and bounded jitter retries for safe operations.
3. add circuit breaker/bulkhead only as needed.

## Decision criteria and failure modes
Do not retry non-idempotent writes blindly. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Inject timeout, 429 and 5xx; test cancellation and retry amplification. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
