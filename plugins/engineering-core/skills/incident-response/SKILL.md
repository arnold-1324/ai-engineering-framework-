---
name: incident-response
description: "Use for production incident diagnosis and recovery. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Incident Response

## Trigger and scope
Use for production incident diagnosis and recovery. Avoid destructive cleanup or blame before evidence preserved.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Establish impact and timeline.
2. preserve evidence.
3. mitigate safely and communicate.
4. validate recovery.
5. identify root cause and corrective actions.

## Decision criteria and failure modes
Avoid destructive cleanup or blame before evidence preserved. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Verify SLO recovery, record timeline and follow-up tests. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
