---
name: domain-driven-design
description: "Use for complex business rules and bounded contexts. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Domain Driven Design

## Trigger and scope
Use for complex business rules and bounded contexts. Skip tactical DDD for uncomplicated CRUD.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map ubiquitous language and context boundaries.
2. model aggregates around invariants.
3. choose entities/value objects only where useful.
4. define domain events.

## Decision criteria and failure modes
Skip tactical DDD for uncomplicated CRUD. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test invariant enforcement and boundary contracts. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
