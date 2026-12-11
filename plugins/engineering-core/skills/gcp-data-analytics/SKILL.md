---
name: gcp-data-analytics
description: "Use for BigQuery and Dataflow workloads. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Data Analytics

## Trigger and scope
Use for BigQuery and Dataflow workloads. Avoid streaming pipeline for occasional batch report.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map batch/stream latency and volume.
2. use partitioning/clustering and bytes-scanned limits in BigQuery.
3. choose Dataflow for justified processing.
4. define lineage and service identity.

## Decision criteria and failure modes
Avoid streaming pipeline for occasional batch report. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Validate data quality, replay and query cost. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
