---
name: release-validation
description: "Use for pre-release quality and evidence gates. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Release Validation

## Trigger and scope
Use for pre-release quality and evidence gates. Never weaken tests or publish unverified artifacts as release.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Bind evidence to exact candidate revision.
2. verify builds, tests, schemas, security scan, independent review, smoke, baseline and holdout.
3. enforce score strictly >95.
4. block publication if missing.

## Decision criteria and failure modes
Never weaken tests or publish unverified artifacts as release. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run gate script, preserve failures and confirm no candidate drift. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
