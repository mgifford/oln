# MCP context measurement

Generated 2026-12-09; snapshot 12cd206c4c90.111a131c1b37; `get_research_bundle` limit 5, depth 0.

This is a deterministic server-side measurement, not a model token count. Estimated tokens use four characters per token and are labelled as estimates.

| Case | Bundle chars | Compact chars | Search+records chars | Bundle total est. tokens | Compact total est. tokens |
|---|---:|---:|---:|---:|---:|
| fhir-openehr | 46992 | 19896 | 50526 | 13728 | 6954 |
| dpg-registry | 63710 | 30172 | 80509 | 17906 | 9522 |
| occ-terminology | 32248 | 16984 | 37050 | 10036 | 6220 |
| unsupported-topic | 924 | 744 | 2 | 2207 | 2162 |
| unsupported-personal | 912 | 732 | 30253 | 2194 | 2149 |
| disagreement | 57513 | 29313 | 71914 | 16349 | 9299 |
| multi-source | 42571 | 18900 | 82101 | 12616 | 6698 |
| indigenous-openehr | 29915 | 16936 | 69784 | 9456 | 6211 |
| fhir-expansion | 56778 | 25301 | 107735 | 16163 | 8294 |
| wcag-expansion | 57525 | 29918 | 83869 | 16349 | 9447 |
| claim-known-answer | 67007 | 28646 | 141494 | 18724 | 9134 |

## Totals

| Measure | Value |
|---|---:|
| cases | 11 |
| system chars | 566 |
| tool definitions chars | 7266 |
| bundle chars | 456095 |
| compact chars | 217542 |
| search path chars | 755237 |
| bundle total estimated tokens | 135728 |
| compact total estimated tokens | 76090 |
| search path total estimated tokens | 210514 |

## Limits

- Characters and bytes are exact for the measured strings; estimated tokens are not.
- Provider input/output and cache token counts are not available and are not inferred.
- The client may add framing, system prompts or history not measured here.
- The measurement is one local in-process run; latency is not a benchmark.
- No energy or carbon estimate is made.
