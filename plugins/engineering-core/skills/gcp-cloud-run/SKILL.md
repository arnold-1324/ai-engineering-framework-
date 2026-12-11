---
name: gcp-cloud-run
description: "Use for Cloud Run services and jobs. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Cloud Run

## Trigger and scope
Use for Cloud Run services and jobs. Avoid provisioned minimum instances without SLO need.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Set container port, concurrency, min/max instances, timeout, CPU/memory and service identity.
2. configure ingress and connection pooling.
3. plan revision rollout.

## Decision criteria and failure modes
Avoid provisioned minimum instances without SLO need. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Build container, test startup, load and rollback; verify limits/pricing. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
