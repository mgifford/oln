# Handover: federated external knowledge collections, GDHF first integration

Date: 2026-12-16. Branch state: working tree, nothing committed, pushed, approved, deployed or
merged. One concurrent session was active in this checkout; its files were not touched.

## What was added

**Generic collection mechanism**

- [`config/collections.json`](../../config/collections.json): two registry entries:
  `gdhf-knowledge-hub` (publisher, topics, event, access, reuse, refresh and limitations) and
  `open-source-accessibility` (a config-only JSON-adapter reuse test).
- [`core/collections.py`](../../core/collections.py): registry validation, two adapters
  (`json`, `js-array`), conditional HTTP with ETag/Last-Modified, bounded retries, robots
  checking, content and field hashes, change detection, duplicate candidates, state and
  Markdown report. No crawler, no transcript or PDF download.
- [`scripts/oln.py`](../../core/cli.py): `collections` and `discover-collection` commands.
- [`.github/workflows/collection-check.yml`](../../.github/workflows/collection-check.yml):
  weekly discovery, one issue for changes or errors, no pull request, closes when clear.
- Discovery state and report: [`reports/collections/gdhf-knowledge-hub.json`](../../reports/collections/gdhf-knowledge-hub.json)
  and [`.md`](../../reports/collections/gdhf-knowledge-hub.md); and
  [`reports/collections/open-source-accessibility.json`](../../reports/collections/open-source-accessibility.json)
  and [`.md`](../../reports/collections/open-source-accessibility.md).

**Record schema and provenance**

- Optional `collections` field on records; membership also inherited from a collection's
  `events`. No approved record was edited to join a collection.
- Optional `upstream.ai_involved` (`yes`, `no`, `unknown`).
- Evidence type `conference-summary` for organizer summaries of transcripts.
- Staged source additions for two approved GDHF records that match Hub entries:
  `gdhf-2026-ohs-foundation-session` and `gdhf-2026-open-models-panel`.

**Website**

- Generic `/collections/` index and one page per collection, generated from existing
  templates.
- Records show collection membership; event pages link to a collection that names the event;
  Explore and `llms.txt` link to collections.
- `collections.json` is published at the site root; `discovery.json` and `snapshot.json`
  consumers can find it.
- No GDHF microsite, no extra JavaScript, no external assets.

**MCP**

- One new read-only tool, `list_collections`.
- Optional `collection` filter on `search_records`, `list_records` and
  `get_research_bundle`.
- New resource `oln://collections.json`.
- Shared contract, local Python server and remote Worker updated together; parity fixtures
  regenerated. The deployed Worker still serves the older contract and needs a redeploy.
  Nothing was deployed.

**Documentation**

- [Repository and GDHF audit](../audit/2026-12-16-external-knowledge-collections-audit.md).
- [Integration guide](../EXTERNAL-COLLECTIONS.md).
- [MCP guide](../MCP.md), `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `docs/STATUS.md` and
  `docs/HUMAN-TODO.md` item 20 updated.
- Two synthesis reports: [individual-centred data governance](../../reports/individual-centred-data-governance-2026-12-16.md)
  and [cross-domain connections from GDHF](../../reports/cross-domain-connections-gdhf-2026-12-16.md),
  both passing `check-reports` with zero errors and zero warnings.
- Retrieval reports: [comparison](../analysis/retrieval-eval-comparison-2026-12-16.md),
  [collection suite](../analysis/retrieval-eval-collections-2026-12-16.md) and
  [existing suite rerun](../analysis/retrieval-eval-after-2026-12-16.md).

## What was reused

Source positions, stable source ids, the review gate, pending records, staged updates, events,
topic pages, the static build, the graph and typed relations, the MCP contract and its
parity fixtures, the source-check workflow pattern, deterministic report checks, retrieval
evaluation, and the existing GDHF records. Existing `upstream`, `assisted_by`, `evidence`,
`verification`, `review_history` and `relations` carry provenance; no new record type was
introduced. GDHF membership is derived from the existing `gdhf-2026` event, so the 24
approved GDHF records appear in the collection without editing them.

## Deliberately not duplicated

- Not a copy of the 94 organizer summaries, takeaways or open questions.
- Not the transcripts, recordings or PDFs.
- Not the GDHF programme agenda, DPG registry, health standards data or an upstream MCP
  service.
- Not a new database, search engine, graph, MCP server, hosted service or GDHF website
  section.
- Not a health-specific authorization framework. The individual-centred data governance
  thread is domain-independent questions plus standards records.
- Not a runtime call from OLN MCP to GDHF. OLN answers from its reviewed snapshot.
- Not the restricted draft Bangkok Statement. No text was extracted, published, committed to
  the repository or included in the collection state or reports. The Hub entry for that
  session was deliberately not used to add content about the draft.
- Not all 92 proposed upstream entries. Discovery proposes; the change adds a small set of
  higher-value session records and a collection overview for human review.

## Public resources discovered

`https://www.gdhf.digital/knowledge-hub` publishes session metadata in
`js/knowledge-hub-data.js` as `window.KH_ENTRIES`. On 2026-12-16 it held 94 entries, with 92
transcript links and no recording links. Entry ids are stable within the collection and are
linked by fragment (`#s-<id>`). No individual session page paths, per-entry modification
dates, documented JSON API, feed, JSON-LD or verified MCP service were found. The sitemap
lists site pages, not sessions; `llms.txt` lists pages. `robots.txt` allows crawling except
`/_partials/`. No licence or reuse statement was found; the response sent
`content-signal: search=yes, ai-input=yes, ai-train=no`. The Hub labels entries as summarised
from automatic transcripts.

Two entries matched existing approved records by title; these are the staged source updates.
The discovery report lists 92 entries with no existing OLN match as proposed new records. Only
six session records were added in this change, plus the collection overview.

### Second-collection reuse test

`open-source-accessibility` registers the public GitHub organization for the Open Source
Accessibility community. Configuration was the only change to the mechanism: the existing
`json` adapter reads `https://api.github.com/orgs/open-source-accessibility/repos?per_page=100`
with the fields `id`, `name`, `pushed_at`, `html_url`, `description` and `topics`. Discovery
observed eight repositories on 2026-12-16. The GitHub API publishes no robots file; the
discovery request checks the configured URL and treats HTTP 404 as no directives. The framework
repository's MIT `LICENSE` was read. One record,
`open-source-accessibility-framework`, is associated with the collection and was published as
Needs review; the other seven repositories are indexed metadata, not OLN records. This demonstrates the mechanism outside
digital health without a second substantial integration. The collection does not paginate
beyond the configured 100 repositories.

Standards pages checked for the research thread: FHIR R5 Consent (Trial Use, maturity 2),
AuditEvent (Trial Use, maturity 4), Provenance (Trial Use, maturity 4), SMART App Launch
2.2.0, IHE PCF 1.1.0, ODRL 2.2 (Recommendation 2018), W3C Verifiable Credentials 2.0
(Recommendation 2025), Solid Protocol 0.11.0 (Draft Community Group Report), WHO GDHCN, and
existing records for openEHR, WHO SMART Guidelines and the International Patient Summary. The
OECD privacy pages returned HTTP 403 to the audit client; no record was created from memory.

## Knowledge incorporated

On 2026-12-16 the maintainer directed a batch publication. All 29 new records and the 17
records that were already pending were published as **Needs review** (`needs_review: true`).
The source, evidence, licence, attribution and AI-processing checks are still not done on any
of them. The two collection metadata entries remain `pending`, and the two staged source
updates were not applied.

- One collection overview: `gdhf-knowledge-hub-overview`.
- One open-source accessibility project: `open-source-accessibility-framework`.
- Six GDHF 2026 session records: `gdhf-2026-data-sovereignty-panel`,
  `gdhf-2026-who-pays-digital-health`, `gdhf-2026-malawi-digital-health-ownership`,
  `gdhf-2026-people-centred-ai-government`, `gdhf-2026-fhir-adoption-lmics`,
  `gdhf-2026-digital-health-wallets`.
- Nine standards records: `fhir-consent`, `fhir-audit-event`, `fhir-provenance`,
  `smart-app-launch`, `ihe-privacy-consent-on-fhir`, `odrl-information-model`,
  `w3c-verifiable-credentials-2`, `solid-protocol`,
  `who-global-digital-health-certification-network`.
- Twelve research questions under the `individual-data-*` prefix, including the central
  `individual-data-governance-lifetime`.
- Two staged source updates (not applied).

Each GDHF session record links to the organizer entry and transcript, states that the
transcript was not read, uses `conference-summary` evidence with a limitation, and keeps the
record's own summary distinct from the organizer's.

## Excluded and why

- **Bangkok Statement restricted draft**: not public, marked not for citation. Excluded by
  direction; only its independently public context is already in existing records.
- **Organizer summaries, takeaways, questions, transcripts**: licence unconfirmed; linked, not
  copied.
- **The other 86+ unadded Hub entries**: discovery proposes them, but adding every entry would
  mirror the collection and exceed the smallest coherent change.
- **OECD Privacy Guidelines**: official pages returned HTTP 403; omitted rather than described
  from memory.
- **Upstream MCP**: none was found, so none was probed as a dependency and none was exposed.
- **Approval, publication, deployment, Worker redeploy**: owner decisions, not agent actions.

## Assumptions

- GDHF keeps the metadata array at the configured URL and variable name; the adapter is
  configuration, not GDHF code.
- The fragment id is stable enough for association and change detection; it is not assumed to
  be a permanent identifier policy.
- A record with `event: gdhf-2026` belongs to the collection; an explicit `collections` value
  can add or override membership.
- Discovery storing titles, dates, links, selected metadata and hashes is acceptable indexing;
  no organizer summary text is stored.
- The knowledge Hub's own terms and `content-signal` are not permissions. Reuse remains
  unverified.

## Unverified

- Licence and transcript reuse for GDHF. Repository licences for the Open Source
  Accessibility organization are verified only for the framework repository; the collection
  licence status remains unverified.
- Accuracy, completeness and coverage of the 94 organizer entries and the automatic
  transcripts; OLN read neither the transcripts nor the sessions.
- Whether AI was used upstream to produce the organizer summaries (`upstream.ai_involved:
  unknown`).
- Implementation evidence for the standards; records cite specification pages only.
- The new standards and session claims, evidence approval and proposed relationships.
- Accessibility of the external GDHF Knowledge Hub.
- The GitHub API repository list beyond its configured first 100 entries and future rate
  limits.
- Whether OECD's current privacy guidance is reachable and what it says.
- The deployed remote MCP contract and snapshot: still older than this build.

## Tests and verification

Passed on 2026-12-16:

- `python3 -m unittest discover -s tests -b`: **656 tests, OK** (20 new collection tests).
- `python3 scripts/oln.py validate`: **0 errors, 2 pre-existing warnings**; 200 records
  checked.
- `python3 scripts/oln.py build`: wrote site; 155 approved record pages, 204 sitemap URLs.
- `python3 scripts/check_discovery.py`: OK.
- `python3 scripts/oln.py doctor`: 201 records (201 approved, all new/pending records
  published as Needs review), 2 staged updates.
- `python3 scripts/oln.py check-reports` for each new synthesis: 0 errors, 0 warnings.
- `python3 -m tests.mcp_fixtures` plus Python MCP contract tests: current.
- Remote Worker: `npm run typecheck` and `npm test` (115 tests) pass.
- Axe-core on collection index and collection page: 0 violations in light, 320px, dark and
  forced-colours runs. Reports under `reports/a11y-collections-*.json`.
- Deterministic retrieval: existing suite metrics unchanged (recall, precision, MRR, claim
  recall, citation accuracy, unsupported detection); new six-case collection suite recall
  and unsupported detection 1.000; negative cases pass.

Known failures or limits:

- `python3 scripts/oln.py check-reports` over all reports still reports **164 errors and 201
  warnings in older reports**; the two new reports are clean. This is pre-existing and was not
  changed.
- No live GDHF link-check run was made. The metadata, robots, sitemap, llms and standards
  pages were fetched during the audit; transcripts are linked but were not downloaded.
- No keyboard or screen-reader review of the new pages.
- The deployed remote MCP service was not updated or verified; it still serves the older
  contract/snapshot.

## Maintenance cost introduced

- One weekly workflow, two conditional requests on a normal run (robots.txt and the metadata
  file), no transcript downloads. The committed discovery state is about 186 KB for 94
  entries and is mostly hashes.
- One Python module, two registry entries, one page template path and one workflow. Both
  adapters are configuration; there is no collection-specific Python branch.
- No runtime dependency, no new hosted service, no database, no new dependency.
- State is committed by a maintainer after review; the scheduled job reports but does not
  commit state or open pull requests.
- A local build took about 0.6 s; no baseline was recorded, so this is a measurement, not a
  regression claim.
- `list_collections` returned about 3.8 KB in the local snapshot. MCP answers remain from the
  reviewed snapshot and make no live external requests.

## Further work requiring human review

See `docs/HUMAN-TODO.md` item 20. At minimum:

1. Review both collection metadata entries and confirm licence/reuse before quoting or copying
   any organizer summary or transcript.
2. Review the 29 records published as Needs review (one overview, six GDHF sessions, nine
   standards, twelve questions and one accessibility project), plus the 17 older records in
   the same batch, their claims, evidence, limitations and proposed relations.
3. Apply or reject the two staged source updates.
4. Decide whether to approve the collection metadata, the new records and the proposed
   relations; none was approved here.
5. Deploy the site, redeploy the Worker, run `npm run verify` and refresh the deployed-tool
   snapshot before advertising the 16-tool contract.
6. Read the OECD privacy guidance directly and decide whether it belongs in the corpus.
7. The second collection is the reusability test. Consider a third only if it needs a new
   access shape, such as a sitemap or XML feed, and then decide whether that adapter is worth
   adding.
