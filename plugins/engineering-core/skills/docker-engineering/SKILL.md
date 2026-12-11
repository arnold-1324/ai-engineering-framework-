---
name: docker-engineering
description: "Use for container build and runtime. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Docker Engineering

## Trigger and scope
Use for container build and runtime. Avoid embedding credentials or installing unnecessary tools.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use trusted pinned base and multi-stage build.
2. run nonroot, minimize context and layers.
3. use health/startup contracts and runtime secrets.

## Decision criteria and failure modes
Avoid embedding credentials or installing unnecessary tools. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Build image, scan and run startup/shutdown tests. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
