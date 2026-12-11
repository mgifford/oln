# Retrieval evaluation — known-answer suite

Generated 2026-12-09; `get_research_bundle` limit 5, depth 0; local in-process MCP calls. Suite: known-answer retrieval, 2026-12-09.

This separates deterministic retrieval from LLM answer evaluation. It does not call a model and does not judge an answer.

| Case | Kind | Recall@K | Precision@K | MRR | Claim recall | Context bytes | ms |
|---|---|---:|---:|---:|---:|---:|---:|
| fhir-openehr | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 19981 | 43.0 |
| dpg-registry | known-answer | 1.0 | 0.2 | 0.5 | 1.0 | 28015 | 39.5 |
| occ-terminology | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 17380 | 40.5 |
| unsupported-topic | unsupported | 1.0 | 1.0 | 1.0 | — | 427 | 40.0 |
| unsupported-personal | unsupported | 0.0 | 0.0 | 0.0 | — | 6842 | 39.7 |
| disagreement | conflicting | 1.0 | 0.2 | 1.0 | — | 34511 | 41.2 |
| multi-source | multi-source | 1.0 | 0.4 | 1.0 | — | 27426 | 39.8 |
| indigenous-openehr | multi-source | 1.0 | 0.4 | 1.0 | — | 24776 | 40.4 |
| fhir-expansion | acronym | 0.0 | 0.0 | 0.0 | — | 34100 | 39.9 |
| wcag-expansion | acronym | 0.0 | 0.0 | 0.0 | — | 37461 | 39.7 |
| claim-known-answer | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 32964 | 40.9 |

## Summary

| Measure | Value |
|---|---:|
| cases | 11 |
| recall at k | 0.727 |
| precision at k | 0.255 |
| mrr | 0.682 |
| claim recall | 1.0 |
| citation accuracy | 1.0 |
| unsupported detection | 0.5 |
| contradiction retrieval | None |
| context bytes | 263883 |
| latency ms | 444.6 |

## By kind

| Kind | Cases | Recall@K | MRR |
|---|---:|---:|---:|
| acronym | 2 | 0.0 | 0.0 |
| conflicting | 1 | 1.0 | 1.0 |
| known-answer | 4 | 1.0 | 0.875 |
| multi-source | 2 | 1.0 | 1.0 |
| unsupported | 2 | 0.5 | 0.5 |

## Limits

- Expected records and claims were chosen by a reviewer; a different reviewer could choose others.
- Finding an expected record is a coverage proxy, not proof that the returned evidence answers the question.
- The evaluation is deterministic retrieval only. No model generates or grades an answer.
- The approved corpus currently has no approved evidence with stance challenges, so contradiction retrieval is exercised only where a disagreement record exists.
