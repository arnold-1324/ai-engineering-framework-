---
name: load-testing
description: "Use for performance and capacity validation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Load Testing

## Trigger and scope
Use for performance and capacity validation. Do not load-test third-party or production systems without approval.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define realistic workload, ramp, concurrency, data mix and thresholds.
2. isolate test environment.
3. measure errors, p95/p99 and saturation.

## Decision criteria and failure modes
Do not load-test third-party or production systems without approval. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Repeat comparable runs, report tool/version and resource use. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
