---
name: module-federation
description: "Use for runtime composition of remote frontend bundles. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Module Federation

## Trigger and scope
Use for runtime composition of remote frontend bundles. Avoid dynamic remote loading from untrusted URLs.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Check bundler/plugin versions.
2. define host/remote entry contracts.
3. coordinate singleton React compatibility.
4. set remote origin allowlist and fallback.
5. version rollout.

## Decision criteria and failure modes
Avoid dynamic remote loading from untrusted URLs. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Build host and remotes; test incompatible shared deps and remote outage. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://react.dev/learn) (check target version before applying).
