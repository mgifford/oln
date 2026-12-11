# Retrieval evaluation — known-answer suite

Generated 2026-12-09; `get_research_bundle` limit 5, depth 0; local in-process MCP calls. Suite: known-answer retrieval, 2026-12-09.

This separates deterministic retrieval from LLM answer evaluation. It does not call a model and does not judge an answer.

| Case | Kind | Recall@K | Precision@K | MRR | Claim recall | Context bytes | Compact bytes | ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| fhir-openehr | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 46995 | 19912 | 53.9 |
| dpg-registry | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 63714 | 30184 | 59.8 |
| occ-terminology | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 32248 | 17004 | 67.9 |
| unsupported-topic | unsupported | 1.0 | 1.0 | 1.0 | — | 924 | 744 | 71.3 |
| unsupported-personal | unsupported | 1.0 | 1.0 | 1.0 | — | 912 | 732 | 43.8 |
| disagreement | conflicting | 1.0 | 0.2 | 1.0 | — | 57513 | 29335 | 83.2 |
| multi-source | multi-source | 1.0 | 0.4 | 1.0 | — | 42574 | 18916 | 61.8 |
| indigenous-openehr | multi-source | 1.0 | 0.4 | 1.0 | — | 29919 | 16944 | 57.2 |
| fhir-expansion | acronym | 1.0 | 0.2 | 0.5 | — | 56781 | 25317 | 70.8 |
| wcag-expansion | acronym | 1.0 | 0.2 | 0.25 | — | 57533 | 29936 | 85.3 |
| claim-known-answer | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 67012 | 28664 | 76.8 |

## Summary

| Measure | Value |
|---|---:|
| cases | 11 |
| recall at k | 1.0 |
| precision at k | 0.382 |
| mrr | 0.886 |
| claim recall | 1.0 |
| citation accuracy | 1.0 |
| unsupported detection | 1.0 |
| contradiction retrieval | not exercised |
| context bytes | 456125 |
| context bytes compact | 217688 |
| latency ms | 731.8 |

## By kind

| Kind | Cases | Recall@K | MRR |
|---|---:|---:|---:|
| acronym | 2 | 1.0 | 0.375 |
| conflicting | 1 | 1.0 | 1.0 |
| known-answer | 4 | 1.0 | 1.0 |
| multi-source | 2 | 1.0 | 1.0 |
| unsupported | 2 | 1.0 | 1.0 |

## Limits

- Expected records and claims were chosen by a reviewer; a different reviewer could choose others.
- Finding an expected record is a coverage proxy, not proof that the returned evidence answers the question.
- The evaluation is deterministic retrieval only. No model generates or grades an answer.
- The approved corpus has no approved evidence with stance challenges, so contradiction retrieval is not exercised by this suite; a disagreement record and a synthetic bundle test cover the path.
