---
name: gcp-gke
description: "Use for GKE workloads with justified Kubernetes needs. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Gke

## Trigger and scope
Use for GKE workloads with justified Kubernetes needs. Avoid cluster creation for simple stateless API.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Choose Autopilot vs Standard.
2. define resource requests/limits, probes, workload identity, networking and autoscaling.
3. plan node/pod disruption and upgrades.

## Decision criteria and failure modes
Avoid cluster creation for simple stateless API. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Validate manifests, rollout, load and recovery in authorized environment. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
