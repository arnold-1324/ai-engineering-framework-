---
name: site-reliability-engineering
description: "Use for reliability goals and operational readiness. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Site Reliability Engineering

## Trigger and scope
Use for reliability goals and operational readiness. Avoid alerting on every transient infrastructure metric.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define user SLIs/SLOs and error budget.
2. design alerts, health, capacity, toil reduction and runbooks.
3. plan graceful degradation.

## Decision criteria and failure modes
Avoid alerting on every transient infrastructure metric. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Exercise failure and verify alert/runbook against SLO. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
