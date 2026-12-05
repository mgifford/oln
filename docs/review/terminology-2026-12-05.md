# Clinical terminology review packet — 2026-12-05

Working notes for maintainer review. This is a reading aid, not a finding and not an
approval. All 13 records are `pending`, `verification: unverified`, and were drafted with AI
assistance. The public site and MCP cannot see them.

## Read first

1. `reports/clinical-terminology-interoperability-2026-12-04.md` — the synthesis and its limits.
2. `health-terminology-ecosystem` — the map of standards, servers and platforms.
3. `terminology-content-licensing` — software licence vs content licence.
4. `ciel` — the unresolved licence conflict.
5. `terminology-server-comparison` — OCL and Snowstorm, and the FHIR-version question.
6. `snomed-global-patient-set` — the practical free artefact.
7. The remaining component records.

The source pack is in `local/offline/` if it is still present; the records also name their
sources directly.

## The records

| Record | Sources | Claims | Evidence | The question I would settle |
|---|---:|---:|---:|---|
| `ciel` | 5 | 3 | 3 | Does the summary have to say “CC BY 4.0 according to DPGA” rather than “is licensed CC BY 4.0”, given the older OCL wiki non-commercial wording? |
| `ocl-open-concept-lab` | 5 | 3 | 3 | Is the split between initiative, toolkit and paid hosted service fair? |
| `ocl-online-services` | 4 | 3 | 3 | Are free public content, authenticated API and paid plans described without implying the free tier includes the paid service? |
| `ocl-terminology-toolkit` | 8 | 3 | 4 | MPL-2.0 applies to the software; does the record keep content licensing separate? |
| `snomed-international` | 4 | 3 | 3 | Are the 54 members and 50,000 affiliate licences current, and is “members-first governance” supported? |
| `snomed-global-patient-set` | 4 | 3 | 3 | CC BY-ND 4.0 is free but not open for derivatives; does the record make the exclusions (relationships, ECL, translations) unmissable? |
| `snomed-snowstorm` | 4 | 3 | 3 | Apache-2.0 server software vs SNOMED CT content; public endpoints returned 423 and were not tested. |
| `terminology-server-comparison` | 8 | 3 | 5 | The summary says OCL has FHIR R4B operations; a claim says the QA CapabilityStatement declares 4.0.1. State which artefact is which. Is “complementary, not interchangeable” the right conclusion? |
| `terminology-content-licensing` | 11 | 3 | 6 | Does the record avoid treating an open-source server as an open content licence? |
| `openehr` | 5 | 2 | 3 | Keep the information model separate from exchange (FHIR) and terminology (SNOMED/LOINC). |
| `ehrbase` | 3 | 2 | 2 | Apache-2.0 repository; not run. Is “implements openEHR” precise enough? |
| `health-terminology-ecosystem` | 17 | 4 | 9 | Check the LOINC/ICD/UCUM/openEHR/FHIR roles and the claim that meaning, model, exchange and application are separate. |
| `occ-terminology-architecture` | 8 | 4 | 5 | Is the OCC question answerable, or should it stay open? It has no `question_status`. |

## Five decisions that unblock the cluster

1. **CIEL licence.** The summary currently states CC BY 4.0 as settled; the verification note says
   the older non-commercial wording is unresolved. Decide whether the summary must carry the
   conflict, or whether the current authoritative sources settle it.
2. **OCL FHIR version.** The QA CapabilityStatement says 4.0.1, the IG says R4B, the 2023 post
   says R4. The record contains both R4B and 4.0.1 in different places. Make the artefact
   explicit or present the version as unresolved.
3. **OCL and Snowstorm.** “Complementary, not interchangeable” is the record's conclusion. Is
   the evidence strong enough to publish that, and is “no evidence of a direct production
   integration” correctly limited to what was searched?
4. **OCC terminology layer.** `occ-terminology-architecture` asks whether OCL, Snowstorm or both
   can meet OCC's needs. It should stay a question unless the evidence supports an answer.
5. **GDHF attendance.** Confirm the report and records do not claim OCL, CIEL, Snowstorm or
   SNOMED International attended GDHF 2026.

## Commands

```sh
python3 scripts/oln.py review
python3 scripts/oln.py updates
python3 scripts/oln.py approve <record-id> --reviewer "Mike Gifford" --note "<decision>"
python3 scripts/oln.py reject <record-id> --reviewer "Mike Gifford" --note "<reason>"
python3 scripts/oln.py validate
```

Do not approve all 13 in one step. If a record needs wording changes, stage them through
`knowledge/updates/<id>.json` after approval, or edit the pending record before approval.
`occ-terminology-architecture` needs a `question_status` decision as well.

## What “done” looks like

- Each of the 13 has a decision: approved, rejected, or explicitly deferred with a reason.
- The CIEL, OCL-version and OCL/Snowstorm questions have a recorded answer or remain explicitly
  open.
- `validate`, `build`, the tests and the public MCP snapshot pass.
- No record claims verification that its evidence does not support.
