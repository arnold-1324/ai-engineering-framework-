---
name: dependency-injection
description: "Use for service lifetimes and composition. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Dependency Injection

## Trigger and scope
Use for service lifetimes and composition. Avoid service locator and unnecessary interface per class.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inspect registrations and dependency graph.
2. use scoped DbContext.
3. avoid singleton capture.
4. use explicit scopes in workers.
5. favor constructor injection and built-in container.

## Decision criteria and failure modes
Avoid service locator and unnecessary interface per class. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Enable scope validation and test lifetime/disposal behavior. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
