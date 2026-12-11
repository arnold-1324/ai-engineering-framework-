---
name: threat-modeling
description: "Use for new trust boundaries or sensitive system changes. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Threat Modeling

## Trigger and scope
Use for new trust boundaries or sensitive system changes. Avoid generic checklist without concrete system flow.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Map assets, actors, data flows and trust boundaries.
2. enumerate abuse cases (e.g. STRIDE).
3. prioritize by likelihood/impact.
4. assign controls and owners.

## Decision criteria and failure modes
Avoid generic checklist without concrete system flow. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Review attack paths and map each high risk to verification. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
