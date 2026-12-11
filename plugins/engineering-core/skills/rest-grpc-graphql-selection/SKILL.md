---
name: rest-grpc-graphql-selection
description: "Use for choosing API protocol. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Rest Grpc Graphql Selection

## Trigger and scope
Use for choosing API protocol. Do not adopt multiple protocols speculatively.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare consumer needs, schema evolution, streaming, browser support, network overhead and tooling.
2. prefer REST for ordinary resource APIs.
3. justify gRPC or GraphQL by measured requirements.

## Decision criteria and failure modes
Do not adopt multiple protocols speculatively. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Prototype representative calls and assess auth, compatibility and latency. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/dotnet/architecture/) (check target version before applying).
