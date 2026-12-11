---
name: fastapi-backend
description: "Use for FastAPI endpoints and backend services. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Fastapi Backend

## Trigger and scope
Use for FastAPI endpoints and backend services. Do not block the event loop or create per-request pools.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use typed Pydantic schemas, dependencies and lifespan management.
2. choose async endpoints only for nonblocking IO.
3. validate payloads, pagination, auth and errors.

## Decision criteria and failure modes
Do not block the event loop or create per-request pools. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test HTTP contract, invalid data, permissions and shutdown. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
