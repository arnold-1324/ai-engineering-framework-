---
name: llm-engineering
description: "Use for LLM application and prompt/model selection. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Llm Engineering

## Trigger and scope
Use for LLM application and prompt/model selection. Do not treat model output as trusted code or authorization.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define task and data boundary.
2. choose cheapest capable model.
3. constrain outputs with schema.
4. bound context and tool permissions.
5. evaluate prompt injection, hallucination and failure.

## Decision criteria and failure modes
Do not treat model output as trusted code or authorization. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Measure quality, tokens, latency and cost against baseline. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
