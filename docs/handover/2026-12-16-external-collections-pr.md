# Prepare a pull request: external knowledge collections

## Title

Connect OLN to external knowledge collections, with GDHF as the first example

## Summary

- Adds a generic external-collection registry (`config/collections.json`) and discovery
  (`core/collections.py`) with conditional HTTP, robots checking, change detection, duplicate
  candidates and reports. No crawler, no transcript or PDF download.
- Registers the GDHF Knowledge Hub and documents what it actually publishes: 94 entries in
  `window.KH_ENTRIES`, fragment-based session ids, 92 transcript links, no API/feed/MCP and no
  licence statement.
- Adds a second collection using configuration alone: the Open Source Accessibility GitHub
  organization, read through the existing `json` adapter. Discovery observed eight repositories
  and the framework repository's MIT licence was checked.
- Makes collection membership derived from events or explicit ids, so existing approved GDHF
  records needed no edit.
- Extends the record schema minimally: optional `collections`, `upstream.ai_involved` and
  `conference-summary` evidence.
- Adds generic `/collections/` pages, `collections.json`, a weekly discovery workflow and MCP
  support (`list_collections`, collection filters, `oln://collections.json`).
- Adds pending knowledge for review: one collection overview, six GDHF sessions, nine
  standards records, twelve research questions, two syntheses and two staged source updates.
- Adds an audit, an integration guide, retrieval evaluation results and human review item 20.

## Why

OLN should connect to independently maintained collections without mirroring them or
introducing a domain-specific subsystem. GDHF provides a substantial health example; the
mechanism is configuration-driven and reusable for other domains.

## Verification

- `python3 -m unittest discover -s tests -b` — 656 tests, OK.
- `python3 scripts/oln.py validate` — 0 errors, 2 pre-existing warnings.
- `python3 scripts/oln.py build` and `python3 scripts/check_discovery.py` — OK.
- Remote Worker: `npm run typecheck`, `npm test` — 115 tests, OK.
- Axe on the two new collection pages — 0 violations in light, 320px, dark and
  forced-colours modes.
- New synthesis reports pass `check-reports` with 0 errors and warnings.
- Retrieval metrics for the existing suite are unchanged; the new collection suite passes
  its collection-filter and negative cases.

## Review notes

- On 2026-12-16 the maintainer directed batch publication. All 29 new records and the 17
  records that were already pending are now public with `needs_review: true`; the full source,
  evidence and licence checks are not done. The two collection metadata entries remain
  pending, and the two source additions are staged.
- GDHF licence and transcript reuse remain unverified. Keep linking only until a person
  confirms terms.
- The restricted Bangkok Statement draft was not used or indexed.
- The deployed Worker still serves the older 15-tool contract and needs a site deploy, Worker
  redeploy, `npm run verify` and a refreshed deployed-tool snapshot.
- Full `check-reports` still has pre-existing failures in older reports; the two new reports
  are clean.

## Files to start with

- [Repository and GDHF audit](../../docs/audit/2026-12-16-external-knowledge-collections-audit.md)
- [Integration guide](../../docs/EXTERNAL-COLLECTIONS.md)
- [GDHF discovery report](../../reports/collections/gdhf-knowledge-hub.md)
- [Second collection discovery report](../../reports/collections/open-source-accessibility.md)
- [Handover report](../../docs/handover/2026-12-16-external-collections.md)
- [Human review item](../../docs/HUMAN-TODO.md)
