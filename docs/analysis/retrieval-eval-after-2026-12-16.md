# Retrieval evaluation — known-answer suite

Generated 2026-12-16; `get_research_bundle` limit 5, depth 0; local in-process MCP calls. Suite: known-answer retrieval, 2026-12-09.

This separates deterministic retrieval from LLM answer evaluation. It does not call a model and does not judge an answer.

| Case | Kind | Recall@K | Precision@K | MRR | Claim recall | Context bytes | Compact bytes | ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| fhir-openehr | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 47178 | 19928 | 69.6 |
| dpg-registry | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 38659 | 17714 | 69.3 |
| occ-terminology | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 32261 | 17020 | 92.2 |
| unsupported-topic | unsupported | 1.0 | 1.0 | 1.0 | — | 940 | 760 | 86.8 |
| unsupported-personal | unsupported | 1.0 | 1.0 | 1.0 | — | 928 | 748 | 57.7 |
| disagreement | conflicting | 1.0 | 0.2 | 1.0 | — | 57529 | 29351 | 111.3 |
| multi-source | multi-source | 1.0 | 0.4 | 1.0 | — | 42590 | 18932 | 78.4 |
| indigenous-openehr | multi-source | 1.0 | 0.4 | 1.0 | — | 29972 | 16960 | 84.2 |
| fhir-expansion | acronym | 1.0 | 0.2 | 0.5 | — | 56834 | 25333 | 105.1 |
| wcag-expansion | acronym | 1.0 | 0.2 | 0.25 | — | 57586 | 29952 | 139.4 |
| claim-known-answer | known-answer | 1.0 | 0.2 | 1.0 | 1.0 | 52414 | 22807 | 209.1 |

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
| context bytes | 416891 |
| context bytes compact | 199505 |
| latency ms | 1103.1 |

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
