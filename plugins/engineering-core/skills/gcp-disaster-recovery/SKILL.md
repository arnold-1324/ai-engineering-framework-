---
name: gcp-disaster-recovery
description: "Use for GCP workload recovery planning. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Disaster Recovery

## Trigger and scope
Use for GCP workload recovery planning. Avoid multi-region by default without recovery need.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Set RTO/RPO by business impact.
2. map regional failure, backups, replication and dependencies.
3. document failover and restoration steps.

## Decision criteria and failure modes
Avoid multi-region by default without recovery need. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run authorized restore drill and measure recovery time/data loss. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
