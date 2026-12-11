---
name: exploratory-data-analysis
description: "Use for understanding dataset quality and distributions. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Exploratory Data Analysis

## Trigger and scope
Use for understanding dataset quality and distributions. Avoid fitting preprocessing or selecting features using held-out labels.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Profile missingness, duplicates, types, outliers, class imbalance and temporal coverage.
2. inspect slices.
3. distinguish observation from causal claims.

## Decision criteria and failure modes
Avoid fitting preprocessing or selecting features using held-out labels. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Produce reproducible summary statistics and dataset limitations. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
