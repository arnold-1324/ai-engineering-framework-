---
name: gcp-databases
description: "Use for GCP managed database selection. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Databases

## Trigger and scope
Use for GCP managed database selection. Avoid Spanner or NoSQL without workload justification.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare Cloud SQL, AlloyDB, Spanner, Firestore, Bigtable and Memorystore by consistency, access patterns, volume, operations and cost.
2. plan backups and migration.

## Decision criteria and failure modes
Avoid Spanner or NoSQL without workload justification. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Benchmark representative queries and restore; verify current regional availability and pricing. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
