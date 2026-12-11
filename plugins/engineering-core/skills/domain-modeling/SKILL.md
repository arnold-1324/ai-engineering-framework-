---
name: domain-modeling
description: "Use for domain entities and invariant implementation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Domain Modeling

## Trigger and scope
Use for domain entities and invariant implementation. Avoid anemic wrappers or elaborate aggregates for CRUD.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Identify business identities and state transitions.
2. encapsulate invariants with value types where useful.
3. keep persistence details out when necessary.

## Decision criteria and failure modes
Avoid anemic wrappers or elaborate aggregates for CRUD. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test valid/invalid transitions and concurrency conflicts. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
