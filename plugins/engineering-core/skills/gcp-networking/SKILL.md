---
name: gcp-networking
description: "Use for GCP network design and connectivity. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Networking

## Trigger and scope
Use for GCP network design and connectivity. Avoid public database endpoints and broad ingress.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map VPCs, subnets, ingress/egress, private access and DNS.
2. choose load balancer, NAT or PSC when justified.
3. restrict firewall and routes.

## Decision criteria and failure modes
Avoid public database endpoints and broad ingress. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test permitted/denied paths, DNS and regional failover. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
