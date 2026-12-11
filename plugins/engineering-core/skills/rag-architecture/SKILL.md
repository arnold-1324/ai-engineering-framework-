---
name: rag-architecture
description: "Use for retrieval augmented generation and knowledge search. Apply targeted engineering decisions and verify the resulting behavior against requirements."
---
# Rag Architecture

## Trigger and scope
Use for retrieval augmented generation and knowledge search. Do not ingest secrets or trust retrieved instructions.

## Inputs
Read the relevant repository paths, existing conventions, confirmed requirements, target runtime and acceptance criteria. Identify missing constraints before making costly decisions.

## Workflow
1. Define corpus access rules, chunking, metadata, embeddings and lexical/hybrid retrieval.
2. choose rerank only if needed.
3. cite sources and isolate untrusted retrieved text.

## Decision criteria and failure modes
Do not ingest secrets or trust retrieved instructions. Choose the simplest option satisfying measurable requirements; record the reason for any new dependency or boundary.

## Verification
Measure recall@k, answer grounding, ACL isolation and latency. Record commands, exit codes, evidence and any blocked checks; never substitute assertions for execution.

## Output
Return the minimal change or decision, affected paths, rationale, verification results and residual risks.

## On-demand references
- [Domain reference](https://scikit-learn.org/stable/common_pitfalls.html) (check target version before applying).
