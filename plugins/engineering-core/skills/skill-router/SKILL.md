---
name: skill-router
description: "Use for selection of skills for a new or evolving task. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Skill Router

## Trigger and scope
Use for selection of skills for a new or evolving task. Do not load the entire catalog.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inspect changed paths and task intent.
2. run the routing script with task and paths.
3. treat matches as candidates.
4. select minimum sufficient skills and state why.
5. defer references and additional agents.

## Decision criteria and failure modes
Do not load the entire catalog. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Check required domains and risk are covered without unrelated skills. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
- Run `python scripts/route.py "TASK" --path PATH` from the framework root if available; otherwise choose from skill descriptions. Routing is advisory, not an execution permission.
