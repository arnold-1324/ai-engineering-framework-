---
name: recommendation-systems
description: "Use for personalized or related item ranking. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Recommendation Systems

## Trigger and scope
Use for personalized or related item ranking. Avoid deep recommender without enough signal.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define objective and interaction data.
2. start popularity/content baseline.
3. prevent time leakage.
4. evaluate retrieval and ranking.
5. add exploration and fallback with privacy controls.

## Decision criteria and failure modes
Avoid deep recommender without enough signal. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Measure offline recall/NDCG and plan authorized online experiment. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
