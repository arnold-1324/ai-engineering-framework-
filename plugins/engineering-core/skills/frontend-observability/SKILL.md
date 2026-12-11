---
name: frontend-observability
description: "Use for client telemetry and error monitoring. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Frontend Observability

## Trigger and scope
Use for client telemetry and error monitoring. Avoid capturing form values or full session secrets.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Capture route and component errors with release identity.
2. measure web vitals.
3. correlate requests without sensitive identifiers.
4. sample responsibly.

## Decision criteria and failure modes
Avoid capturing form values or full session secrets. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Verify source-map access controls and trace propagation. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
