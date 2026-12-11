---
name: ci-cd-engineering
description: "Use for automated build test and delivery. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Ci Cd Engineering

## Trigger and scope
Use for automated build test and delivery. Avoid deployment on unverified builds.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define deterministic stages, least privilege, artifact promotion, environment approval and rollback.
2. pin tools/dependencies.
3. separate untrusted PR execution from secrets.

## Decision criteria and failure modes
Avoid deployment on unverified builds. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run workflow checks and verify failure prevents deployment. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
