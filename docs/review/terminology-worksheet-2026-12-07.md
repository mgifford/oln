# Terminology worksheet — the five decisions

Dated 2026-12-07. This is a reading aid, not an approval. The records stay `pending` until a
person reads the sources and decides. Each decision releases the held
`fhir-openehr-shared-vocabulary` update once the terminology block is settled.

The packet in PR #75 lists 13 records. Eleven carry the terminology vocabulary; the two others
should be named when the packet is refreshed.

## The five decisions

### 1. CIEL licence — `ciel`

**Read:** the CIEL/OCL pages and the release files the record cites, then the term of use.
**Question:** is the CC BY 4.0 claim current, and does it cover the whole dictionary or carve out
third-party code sets?
**Done when:** the licence is confirmed with a URL and a date, or the record says it could not be
confirmed and marks the claim unverified.

### 2. OCL FHIR version — `ocl-open-concept-lab`, `ocl-terminology-toolkit`, `ocl-online-services`

**Read:** the OCL FHIR CapabilityStatement and its documentation.
**Question:** which FHIR version does OCL serve — R4, R5, or both — and is the terminology
service in the community edition or only in a paid plan?
**Done when:** the version and the plan boundary are recorded against a URL.

### 3. OCL and Snowstorm — `occ-terminology-architecture`, `terminology-server-comparison`

**Read:** both capability statements; then run the same five FHIR operations against a public
instance of each: `$lookup`, `$validate-code`, `$expand`, `$translate`, `$subsumes`.
**Question:** does the OCC terminology layer need both servers, or can one meet it? The record
currently calls "both are required" a hypothesis.
**Done when:** the operations are recorded per server, and `occ-terminology-architecture` moves
from `open` to `answered` or to `testing` with the next test named.

### 4. SNOMED content licences — `snomed-international`, `snomed-global-patient-set`,
`terminology-content-licensing`

**Read:** the GPS licence, the affiliate terms, and the national-extension rules.
**Question:** what may be redistributed, and under which licence, when the software is
Apache-2.0 but the content is not?
**Done when:** the record says plainly what OLN may and may not republish.

### 5. GDHF attendance — the GDHF records

**Read:** your own notes and photographs from 2–4 December.
**Question:** which sessions did you attend, and which are only agenda entries? The records label
agenda-derived sessions, but only you can confirm the boundary.
**Done when:** the attended list is corrected where needed. This is the one item no source can
settle.

## The records in the block

| Record | Sources | The question it still carries |
|---|---|---|
| `ciel` | 5 | licence currency and the carve-out |
| `terminology-content-licensing` | 11 | what may be redistributed |
| `snomed-international` | 4 | membership and affiliate terms |
| `snomed-global-patient-set` | 4 | GPS format and update cadence |
| `snomed-snowstorm` | 4 | exact operations and ECL support |
| `ocl-open-concept-lab` | 5 | DPG or paid hosting |
| `ocl-terminology-toolkit` | 5 | MCP server inside or outside the DPG |
| `ocl-online-services` | 4 | API quota and plan boundary |
| `occ-terminology-architecture` | 8 | one server or both |
| `terminology-server-comparison` | 8 | the five operations, side by side |
| `health-terminology-ecosystem` | 17 | the map itself; licence and integration columns |

## How to close a record

```sh
python3 scripts/oln.py approve <record-id> --reviewer "Mike Gifford" \
  --note "<which source you read and what it settled>"
python3 scripts/oln.py validate
```

Do not approve a record whose licence claim you have not read at source. If you decide to leave
one open, record that as a named deferral in the review queue — a decision not to decide is still
a decision, and it is what releases the held update.
