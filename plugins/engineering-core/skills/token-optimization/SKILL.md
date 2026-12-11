---
name: token-optimization
description: "Use for limited agent budget or excessive context. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Token Optimization

## Trigger and scope
Use for limited agent budget or excessive context. Avoid sacrificing verification to save tokens.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Measure provider usage including subagents and cached tokens.
2. use targeted reads, progressive skill loading, bounded output and compact summaries.
3. prefer deterministic tools.
4. enforce run budget.

## Decision criteria and failure modes
Avoid sacrificing verification to save tokens. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare matched tasks with baseline and correctness gates; report estimates separately. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
