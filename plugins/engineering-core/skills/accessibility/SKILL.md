---
name: accessibility
description: "Use for accessible user interface design and audit. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Accessibility

## Trigger and scope
Use for accessible user interface design and audit. Do not substitute ARIA for native semantics.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use semantic HTML, labels, focus order, keyboard access and contrast.
2. announce dynamic changes.
3. check reduced motion and responsive behavior.

## Decision criteria and failure modes
Do not substitute ARIA for native semantics. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Run automated a11y checks plus manual keyboard/screen-reader checks when available. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
