---
name: python-engineering
description: "Use for Python application implementation and refactoring. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Python Engineering

## Trigger and scope
Use for Python application implementation and refactoring. Avoid metaprogramming and global mutable state.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Check supported Python and dependency manager.
2. use type hints at boundaries, explicit exceptions, context managers and dataclasses when useful.
3. isolate IO.

## Decision criteria and failure modes
Avoid metaprogramming and global mutable state. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run existing lint, type checks and pytest; test invalid inputs. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
