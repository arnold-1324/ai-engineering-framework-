---
name: package-dependency-management
description: "Use for .NET package updates and compatibility. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Package Dependency Management

## Trigger and scope
Use for .NET package updates and compatibility. Avoid dependency for trivial standard-library capability.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Inventory direct/transitive packages.
2. check target framework, security advisories, license and alternatives.
3. pin/lock as repository convention.
4. update minimal set.

## Decision criteria and failure modes
Avoid dependency for trivial standard-library capability. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Restore, build, test and inspect lockfile changes. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
