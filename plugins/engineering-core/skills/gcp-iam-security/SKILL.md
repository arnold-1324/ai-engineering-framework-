---
name: gcp-iam-security
description: "Use for GCP identity and permission design. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Iam Security

## Trigger and scope
Use for GCP identity and permission design. Avoid service account keys and Owner grants.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inventory principals and resource hierarchy.
2. grant narrow predefined/custom roles.
3. use workload identity and short-lived credentials.
4. separate deployment and runtime identity.

## Decision criteria and failure modes
Avoid service account keys and Owner grants. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test denied cross-project access and audit IAM changes. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
