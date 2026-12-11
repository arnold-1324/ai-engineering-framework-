---
name: high-level-system-design
description: "Use for design of system boundaries and topology. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# High Level System Design

## Trigger and scope
Use for design of system boundaries and topology. Avoid speculative scale or technology choices.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Derive workload and SLOs.
2. map components, ownership, data flows, trust boundaries and deployment.
3. compare modular monolith versus distributed options.
4. estimate capacity and failure modes.
5. record ADRs.

## Decision criteria and failure modes
Avoid speculative scale or technology choices. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Walk key flows and failure scenarios against acceptance criteria. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
