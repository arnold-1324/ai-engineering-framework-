---
name: search-engineering
description: "Use for full-text, semantic or hybrid search. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Search Engineering

## Trigger and scope
Use for full-text, semantic or hybrid search. Avoid vector search or Elasticsearch for simple exact lookup.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define query intent and relevance metrics.
2. choose database FTS or search engine.
3. design index mapping, analyzers, filters, pagination and freshness.
4. compare lexical/semantic/hybrid.

## Decision criteria and failure modes
Avoid vector search or Elasticsearch for simple exact lookup. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Measure recall, NDCG, latency and ACL filtering on labeled queries. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://learn.microsoft.com/en-us/azure/architecture/patterns/) (check target version before applying).
