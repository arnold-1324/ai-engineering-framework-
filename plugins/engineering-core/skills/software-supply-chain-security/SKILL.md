---
name: software-supply-chain-security
description: "Use for build and dependency provenance. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Software Supply Chain Security

## Trigger and scope
Use for build and dependency provenance. Do not execute unreviewed remote scripts.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Pin dependencies and CI actions to reviewed immutable revisions where feasible.
2. use lockfiles, SBOM, artifact provenance and least-privilege runners.

## Decision criteria and failure modes
Do not execute unreviewed remote scripts. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Verify signatures/checksums and scan build inputs. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://owasp.org/www-project-top-ten/) (check target version before applying).
