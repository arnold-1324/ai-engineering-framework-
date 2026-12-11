---
name: gcp-storage
description: "Use for Cloud Storage object lifecycle and security. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Storage

## Trigger and scope
Use for Cloud Storage object lifecycle and security. Avoid public buckets or indefinite retention by default.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Choose bucket location/class.
2. enforce uniform access, lifecycle and retention requirements.
3. use signed URLs narrowly.
4. design resumable uploads and integrity checks.

## Decision criteria and failure modes
Avoid public buckets or indefinite retention by default. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test access, expiry, checksum and recovery. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
