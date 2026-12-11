---
name: nosql-data-modeling
description: "Use for document or key-value store data design. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Nosql Data Modeling

## Trigger and scope
Use for document or key-value store data design. Avoid joins simulated by excessive client queries.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Start with query/access patterns, partition key and consistency requirements.
2. model bounded documents.
3. plan indexes, atomicity and migration.

## Decision criteria and failure modes
Avoid joins simulated by excessive client queries. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test hot partitions, document size, consistency and cost. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
