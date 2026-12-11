---
name: infrastructure-security
description: "Use for cloud and platform hardening. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Infrastructure Security

## Trigger and scope
Use for cloud and platform hardening. Avoid public data endpoints or wildcard IAM.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map identities, networks, data stores and deployment trust.
2. restrict ingress/egress, encrypt data and audit access.
3. review IaC plan.

## Decision criteria and failure modes
Avoid public data endpoints or wildcard IAM. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test denied access and policy controls; scan configs. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
