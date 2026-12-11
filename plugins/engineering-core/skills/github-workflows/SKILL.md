---
name: github-workflows
description: "Use for GitHub Actions workflow design. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Github Workflows

## Trigger and scope
Use for GitHub Actions workflow design. Avoid pull_request_target with untrusted checkout.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use read-only default permissions.
2. set job-specific rights, pinned action refs, safe event triggers and quoted inputs.
3. prevent PR secret exposure.

## Decision criteria and failure modes
Avoid pull_request_target with untrusted checkout. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Validate YAML and test PR/push execution and failure paths. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
