---
name: design-system-integration
description: "Use for reusable UI components and tokens. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Design System Integration

## Trigger and scope
Use for reusable UI components and tokens. Avoid duplicating components or inventing tokens unnecessarily.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inspect existing components and tokens.
2. reuse primitives.
3. document variants and accessible behavior.
4. isolate domain styling.

## Decision criteria and failure modes
Avoid duplicating components or inventing tokens unnecessarily. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test variants and visual regressions across themes. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
