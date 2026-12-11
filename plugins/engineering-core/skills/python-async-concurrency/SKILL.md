---
name: python-async-concurrency
description: "Use for Python concurrent IO and CPU work. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Python Async Concurrency

## Trigger and scope
Use for Python concurrent IO and CPU work. Avoid synchronous network calls inside async functions.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Distinguish IO from CPU tasks.
2. use structured asyncio concurrency, timeouts, semaphore bounds and cancellation.
3. use processes or workers for CPU-heavy operations.

## Decision criteria and failure modes
Avoid synchronous network calls inside async functions. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test cancellation, overload and resource cleanup. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
