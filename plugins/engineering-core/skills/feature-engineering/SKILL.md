---
name: feature-engineering
description: "Use for ML feature generation and transformation. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Feature Engineering

## Trigger and scope
Use for ML feature generation and transformation. Avoid features derived from unavailable future data.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define prediction timestamp and available data.
2. fit transforms on training only.
3. build reproducible pipeline.
4. check missing values, encoding and online/offline parity.

## Decision criteria and failure modes
Avoid features derived from unavailable future data. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test leakage, schema drift and feature consistency. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
