# Retrieval quality — 13 representative tasks

Generated 2026-12-07; `get_research_bundle` limit 5, depth 0; local in-process MCP calls.

This is a deterministic retrieval report, not a relevance judgement. The anchor is the record a reviewer would expect for the task; finding it is a proxy for coverage, not proof that an answer is correct.

| Task | Bundle calls | Search + records calls | Bundle bytes | Search + records bytes | Anchor in bundle | Anchor in search |
|---|---:|---:|---:|---:|---|---|
| fhir-openehr | 1 | 6 | 26740 | 83907 | yes | yes |
| occ-terminology | 1 | 6 | 17771 | 37029 | yes | yes |
| indigenous-openehr | 1 | 6 | 25236 | 69792 | yes | yes |
| dpg-registry | 1 | 6 | 35139 | 90921 | yes | yes |
| ai-commons | 1 | 6 | 27349 | 92964 | yes | yes |
| gdhf-open-source | 1 | 6 | 21335 | 53309 | yes | yes |
| axe-tab | 1 | 6 | 22957 | 62995 | yes | yes |
| axe-version | 1 | 6 | 12706 | 33778 | yes | yes |
| who-smart | 1 | 6 | 38639 | 120965 | yes | yes |
| snomed-gps | 1 | 6 | 28828 | 117619 | yes | yes |
| sparked | 1 | 6 | 24239 | 61367 | yes | yes |
| bangladesh-fhir | 1 | 6 | 31739 | 78718 | yes | yes |
| openimis | 1 | 3 | 9640 | 21196 | yes | yes |

## Totals

| Measure | Bundle | Search + records |
|---|---:|---:|
| Calls | 13 | 75 |
| Bytes | 322318 | 924560 |
| Anchors found | 13 / 13 | 13 / 13 |

## Limits

- The query is the only input; topic, date and verification filters are not exercised.
- The anchor set was chosen for these tasks. A different reviewer could choose other anchors, and a found anchor says nothing about whether the returned claims support an answer.
- Calls are local in-process tool calls, not HTTP or model calls. Response bytes are the UTF-8 length of the compact JSON text.
- No human relevance judgement, keyboard walk or screen-reader review was part of this report.
