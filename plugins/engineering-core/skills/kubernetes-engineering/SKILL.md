---
name: kubernetes-engineering
description: "Use for Kubernetes deployment and operations. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Kubernetes Engineering

## Trigger and scope
Use for Kubernetes deployment and operations. Avoid privileged containers and cluster-wide permissions.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use appropriate workload types.
2. configure resources, probes, service accounts, network policy and rollout.
3. define disruption budgets only when justified.

## Decision criteria and failure modes
Avoid privileged containers and cluster-wide permissions. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Validate manifests, test readiness and rollout/rollback in approved cluster. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
