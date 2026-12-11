---
name: data-engineering
description: "Use for reliable data ingestion and transformation pipelines. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Data Engineering

## Trigger and scope
Use for reliable data ingestion and transformation pipelines. Avoid full refresh when incremental processing is justified.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define source schemas, lineage, incremental checkpoints and partitioning.
2. validate nulls, duplicates and late data.
3. make writes idempotent.
4. quarantine invalid rows.

## Decision criteria and failure modes
Avoid full refresh when incremental processing is justified. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test replay, schema drift, backfill and reconciliation. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
