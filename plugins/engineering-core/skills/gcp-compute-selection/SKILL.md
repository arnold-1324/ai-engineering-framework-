---
name: gcp-compute-selection
description: "Use for selecting GCP compute runtime. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Compute Selection

## Trigger and scope
Use for selecting GCP compute runtime. Do not choose GKE without Kubernetes-specific need.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare Cloud Run, GKE, Compute Engine and Cloud Run functions on workload shape, scaling, runtime constraints, networking and operational burden.

## Decision criteria and failure modes
Do not choose GKE without Kubernetes-specific need. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Validate current quotas, region, cost model and representative load. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
