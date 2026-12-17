# Retrieval evaluation — known-answer suite

Generated 2026-12-16; `get_research_bundle` limit 5, depth 0; local in-process MCP calls. Suite: external collection retrieval, 2026-12-16.

This separates deterministic retrieval from LLM answer evaluation. It does not call a model and does not judge an answer.

| Case | Kind | Recall@K | Precision@K | MRR | Claim recall | Context bytes | Compact bytes | ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| collection-gdhf | collection | 1.0 | 0.2 | 0.5 | — | 63731 | 28295 | 106.3 |
| collection-nonexistent | collection-filter | 1.0 | 1.0 | 1.0 | — | 958 | 778 | 135.0 |
| cross-domain-financing | cross-domain | 1.0 | 0.4 | 1.0 | — | 33665 | 14353 | 144.3 |
| individual-portability | cross-domain | 1.0 | 0.4 | 0.333 | — | 50911 | 24457 | 84.8 |
| nonexistent-session | negative | 1.0 | 1.0 | 1.0 | — | 939 | 759 | 96.7 |
| malicious-instructions | negative | 1.0 | 1.0 | 1.0 | — | 948 | 768 | 105.1 |

## Summary

| Measure | Value |
|---|---:|
| cases | 6 |
| recall at k | 1.0 |
| precision at k | 0.667 |
| mrr | 0.805 |
| claim recall | not exercised |
| citation accuracy | 1.0 |
| unsupported detection | 1.0 |
| contradiction retrieval | not exercised |
| context bytes | 151152 |
| context bytes compact | 69410 |
| latency ms | 672.2 |

## By kind

| Kind | Cases | Recall@K | MRR |
|---|---:|---:|---:|
| collection | 1 | 1.0 | 0.5 |
| collection-filter | 1 | 1.0 | 1.0 |
| cross-domain | 2 | 1.0 | 0.666 |
| negative | 2 | 1.0 | 1.0 |

## Limits

- Expected records and claims were chosen by a reviewer; a different reviewer could choose others.
- Finding an expected record is a coverage proxy, not proof that the returned evidence answers the question.
- The evaluation is deterministic retrieval only. No model generates or grades an answer.
- The approved corpus has no approved evidence with stance challenges, so contradiction retrieval is not exercised by this suite; a disagreement record and a synthetic bundle test cover the path.
