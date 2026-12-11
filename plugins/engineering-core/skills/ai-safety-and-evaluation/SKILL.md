---
name: ai-safety-and-evaluation
description: "Use for AI system misuse and reliability review. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Ai Safety And Evaluation

## Trigger and scope
Use for AI system misuse and reliability review. Do not claim safety from prompt instructions alone.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define trust boundaries and threat model.
2. test injection, unsafe output, data exfiltration, tool misuse and adversarial input.
3. constrain actions and validate outputs.

## Decision criteria and failure modes
Do not claim safety from prompt instructions alone. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run positive and negative evaluations with recorded versions and findings. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
