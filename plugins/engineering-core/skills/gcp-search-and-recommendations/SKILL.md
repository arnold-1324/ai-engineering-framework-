---
name: gcp-search-and-recommendations
description: "Use for GCP managed search or recommendation selection. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Gcp Search And Recommendations

## Trigger and scope
Use for GCP managed search or recommendation selection. Avoid recommendation engine before data and objective exist.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Compare current Vertex AI Search/commerce offerings, Elasticsearch or simpler database search.
2. validate catalog schema, ACL, relevance and event quality.
3. verify current names and pricing.

## Decision criteria and failure modes
Avoid recommendation engine before data and objective exist. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Measure recall/NDCG or business metrics, freshness and latency against baseline. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://cloud.google.com/architecture/framework) (check target version before applying).
