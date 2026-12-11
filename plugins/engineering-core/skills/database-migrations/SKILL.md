---
name: database-migrations
description: "Use for safe data/schema evolution. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Database Migrations

## Trigger and scope
Use for safe data/schema evolution. Avoid destructive migration in same release as consumer switch.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Use expand-contract for breaking changes.
2. add backward-compatible schema, backfill in batches, verify and switch readers/writers before removal.
3. plan backup.

## Decision criteria and failure modes
Avoid destructive migration in same release as consumer switch. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Test migration on representative data, mixed versions and rollback. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
