---
name: terraform-infrastructure
description: "Use for infrastructure as code with Terraform. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Terraform Infrastructure

## Trigger and scope
Use for infrastructure as code with Terraform. Never commit state, credentials or auto-apply destructive plans.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use pinned providers, remote state with access controls, minimal modules and explicit variables.
2. run fmt/validate/plan.
3. review destructive changes.

## Decision criteria and failure modes
Never commit state, credentials or auto-apply destructive plans. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Inspect plan and policy; apply only with authorization; verify drift. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
