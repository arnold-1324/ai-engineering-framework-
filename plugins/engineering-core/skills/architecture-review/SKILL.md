---
name: architecture-review
description: "Use for review of proposed or existing architecture. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Architecture Review

## Trigger and scope
Use for review of proposed or existing architecture. Do not treat architecture preferences as defects.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map requirements to decisions.
2. challenge boundaries, complexity, failure modes, privacy, cost and operability.
3. prioritize findings by evidence and impact.

## Decision criteria and failure modes
Do not treat architecture preferences as defects. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Return file/decision references, severity, remediation and unverified assumptions. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
