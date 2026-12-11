---
name: python-performance
description: "Use for Python performance bottlenecks. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Python Performance

## Trigger and scope
Use for Python performance bottlenecks. Do not optimize syntax before algorithms and IO.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Profile with cProfile or appropriate sampling.
2. check allocations, algorithm complexity and IO.
3. vectorize where justified.
4. consider streaming for large data.

## Decision criteria and failure modes
Do not optimize syntax before algorithms and IO. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Compare repeated representative benchmarks and memory use. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
