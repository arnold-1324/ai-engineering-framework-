---
name: clean-architecture
description: "Use for dependency direction or boundary problems. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Clean Architecture

## Trigger and scope
Use for dependency direction or boundary problems. Avoid mandatory layers, generic repositories and wrappers.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Identify domain rules and volatile infrastructure.
2. isolate business logic from transport and persistence when warranted.
3. use framework-native composition.
4. enforce dependency direction.

## Decision criteria and failure modes
Avoid mandatory layers, generic repositories and wrappers. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test core logic without infrastructure and check references. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/guide/) (check target version before applying).
