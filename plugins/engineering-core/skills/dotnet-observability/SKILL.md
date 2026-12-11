---
name: dotnet-observability
description: "Use for .NET telemetry and diagnostics. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Dotnet Observability

## Trigger and scope
Use for .NET telemetry and diagnostics. Avoid logging secrets or per-user metric labels.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use ILogger and Activity/OpenTelemetry.
2. propagate trace context.
3. define low-cardinality metrics and redact PII.
4. connect SLOs.

## Decision criteria and failure modes
Avoid logging secrets or per-user metric labels. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test correlation through HTTP and messaging; inspect telemetry under failures. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
