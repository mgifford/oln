# External knowledge collections

OLN connects to knowledge that other people maintain. An external knowledge collection is an
independently governed set of entries with its own publisher, identifiers, discovery surface
and reuse terms. Connecting to one does not copy it. The publisher remains authoritative;
OLN links to entries, indexes limited metadata and adds its own reviewed observations and
relationships.

This page is the integration guide. The repository audit and the verified GDHF observations
are in [`docs/audit/2026-12-16-external-knowledge-collections-audit.md`](audit/2026-12-16-external-knowledge-collections-audit.md).
MCP behaviour is in [`docs/MCP.md`](MCP.md). Review and approval are governed by
[`governance/GOVERNANCE.md`](../governance/GOVERNANCE.md); this page does not replace those
rules.

## Why

Conference programmes, standards bodies, research institutions, foundations and government
repositories publish material that OLN should be able to find, cite and compare. The useful
unit is not only a single cited URL. It is a maintained collection with its own discovery
mechanism, freshness and limits. Naming that unit lets many records share one accurate account
of where a source comes from, and lets a reader tell an upstream summary from an OLN reading.

OLN does not duplicate the collection's database, search, graph, MCP service or website, and
does not introduce a domain-specific subsystem. GDHF is a health collection, but the
mechanism is domain-independent and the same configuration can describe accessibility,
sustainability, open-source governance, procurement or any other domain.

## The model

| Part | Where | Responsibility |
|---|---|---|
| Collection registry | `config/collections.json` | Hand-reviewed facts: identity, publisher, access, reuse, refresh, topics, events and known limits |
| Discovery state | `reports/collections/<id>.json` and `.md` | What was last observed: validators, dates, an entry index with content hashes, errors and the review report |
| Membership | optional `collections` on a record, plus `events` named by the collection | Which OLN records belong to the collection |
| Discovery code | `core/collections.py` | Adapters, conditional HTTP, change detection, duplicate candidates and report text |
| Public output | `site/collections.json`, `/collections/` pages, record and event labels | Human and machine discovery from the reviewed snapshot |
| MCP | `list_collections`, `collection` filters, `oln://collections.json` | Read-only access to collection metadata and associated records |

Derived facts stay derived. A record does not carry the collection's freshness, and the
collection does not carry OLN's verification state. Discovery state holds linkable metadata
and content hashes, not the organizer's summary text, takeaways, questions or transcripts.

## Registering a collection

Add one object to `config/collections.json` and run `python3 scripts/oln.py validate`. The
minimum shape is:

```json
{
  "id": "example-collection",
  "name": "Example collection",
  "type": "external-knowledge-collection",
  "url": "https://example.org/collection",
  "publisher": {"name": "Example publisher", "url": "https://example.org/"},
  "description": "What the publisher maintains, in its own terms.",
  "topics": ["testing"],
  "languages": ["en"],
  "events": ["event-one"],
  "access": {
    "public": true,
    "discovery_method": "json",
    "api_status": "unverified",
    "mcp_status": "none-published"
  },
  "reuse": {
    "metadata": "index",
    "content": "reference",
    "transcript": "link",
    "licence_status": "unverified"
  },
  "refresh": {"interval": "weekly", "review_required": true},
  "review_status": "pending",
  "limitations": ["What the collection does not cover, and what was not checked."],
  "discovery": {
    "adapter": "json",
    "data_url": "https://example.org/entries.json",
    "items_path": "entries",
    "url_template": "https://example.org/collection#s-{id}",
    "robots_url": "https://example.org/robots.txt",
    "fields": {"id": "id", "title": "title", "date": "date", "topics": "topics"}
  }
}
```

- **Identity.** `id` is stable and used in URLs. The canonical collection `url` is the
  publisher's page, not an OLN copy.
- **Access.** `discovery_method` is the adapter actually used. API and MCP status must say
  `none-published`, `unverified`, `verified`, `blocked` or `not-applicable`. A successful GET
  does not establish that an MCP service works; verify the transport, initialization and tool
  discovery before marking one `verified`.
- **Reuse.** Say what OLN does: `index` metadata, `reference` content, `link` a transcript or
  download, or `not-applicable` when the concept does not apply. `licence_status` stays
  `unverified` until a person checks the terms and records where. `content-signal` headers
  are signals, not licences.
- **Topics and events.** Topics use [config/topics.json](../config/topics.json). Naming an
  event lets records with that `event` inherit membership without editing approved records.
  A record can also name `collections` explicitly.
- **Refresh.** Weekly is the default for a conference hub. `review_required` must remain true
  when a discovery change needs a person.
- **Verification.** `verified_at` and `verification_note` say what was checked and when. They
  are not a licence or a finding about the collection's quality.

## Choosing a discovery mechanism

Prefer the first mechanism the publisher actually provides:

1. A documented structured feed or public API.
2. A verified upstream MCP service, read only; never automatically exposed through OLN.
3. A sitemap, JSON-LD or other structured page metadata.
4. Bounded extraction from public HTML or a published structured data file.
5. Manual contribution.

Do not infer an endpoint from a guess. If a collection has only a page, use the smallest
bounded extraction or add records by hand. Do not build a crawler. For the first adapter set:

- `json`: a JSON document, optionally at `items_path`.
- `js-array`: a JavaScript statement assigning a JSON array to a named `variable`; read with a
  JSON decoder, never evaluated.
- `manual`: no automatic discovery.

All adapters use `fields` to map upstream keys to the linkable fields OLN records: `id`,
`title`, `date`, `topics`, `themes`, `regions`, `speakers`, `summary`, `takeaways`,
`questions`, `transcript`, `recording`. Only ids, titles, dates, links, selected metadata and
hashes are stored. Summary, takeaways, questions and speaker text are hashed for change
detection and discarded. That is how discovery notices a changed organizer summary without
copying it.

## Discovery behaviour

`python3 scripts/oln.py discover-collection [collection-id ...]` fetches one metadata
document per collection. It:

- checks `robots.txt` when configured and user agent `oln` is named, matching the longest
  Allow/Disallow prefix;
- sends `If-None-Match` or `If-Modified-Since` from the last state;
- uses a timeout, a response size limit and bounded retries with backoff for transient
  failures;
- hashes each entry and selected fields, and reports new, changed, unchanged and removed
  entries by id;
- compares entries with existing records by collection URL, transcript URL, recorded
  upstream id and title-token overlap;
- records the response's content signal when present;
- writes the state and a Markdown report under `reports/collections/`;
- exits non-zero when there is something to review or an error, so a scheduled job can open
  one issue.

It does not download transcripts, recordings or linked PDFs. It does not write, approve or
edit a knowledge record. A failed run keeps the last successful state and previously published
knowledge. A removed upstream entry is reported, not deleted from OLN.

The weekly job is `.github/workflows/collection-check.yml`. It follows the pattern of the
source and link checks: one issue, updated while the same condition persists, closed when
there is nothing to review. It does not open pull requests.

## From discovery to a record

A discovery report is a proposal. A person or an agent may then:

1. Read the upstream entry and, when licensing allows, its transcript.
2. Check whether an existing record already covers the same session or source. Enrich it
   through a staged update rather than creating a duplicate.
3. Create a new pending record whose `sources` link to the authoritative entry and
   transcript. Use `upstream` for the collection, revision, original id, capture format and
   whether AI was known to be involved.
4. Set `collections` only when membership is not already inherited from an event.
5. Make the record's own summary independent. It must not be a copy of the organizer's
   summary. Claims about what the organizer said use evidence type `conference-summary`, with
   a limitation that it is an organizer summary of an automatic transcript.
6. Add typed relations as `proposed` unless a specific claim and supporting evidence make
   them `documented`.
7. Let the normal review gate decide publication. A successful discovery run is not approval
   and does not establish accuracy or relevance.

Provenance fields already in the record schema do the work: `sources[].position` keeps each
source's own account; `evidence` separates primary documents, standards, research and
conference summaries; `assisted_by` discloses OLN drafting; `upstream` records original ids
and revision; `verification` and `verification_note` say what was checked; `relationships`
and `disagreements` preserve difference. Extend these only when a real gap remains.

## Synthesis

Synthesis belongs in a report under `reports/` when it compares several records. Reference
record ids and claim ids with `[record-id]` or `[record-id#claim-id]`; do not reproduce the
records. `python3 scripts/oln.py check-reports` checks that citations resolve, numbers and
quotations appear in the cited scope, private evidence is not quoted, stale evidence is not
silently omitted and verification language does not exceed the claim's review. Those are
structural checks, not a truth judgement. The new syntheses for this change are
[`individual-centred-data-governance-2026-12-16.md`](../reports/individual-centred-data-governance-2026-12-16.md)
and [`cross-domain-connections-gdhf-2026-12-16.md`](../reports/cross-domain-connections-gdhf-2026-12-16.md).

## MCP and the website

`list_collections` returns the registered collections with publisher URL, access and reuse
status, limitations, freshness, upstream entry count and associated OLN record ids. Pass a
`collection` id to `search_records`, `list_records` or `get_research_bundle` to limit results
to records associated with it. `oln://collections.json` carries the same metadata.

The website has a generic `/collections/` index and one page per collection, without a
source-specific microsite. Record pages show their collection membership; event pages link to
a collection that names the event; the Explore page and `llms.txt` link to the collection
index. The publisher link is on every collection page. The page shows metadata review status,
freshness and known limitations.

MCP answers from OLN's reviewed published snapshot. It never makes a live request to GDHF or
another collection at query time. No MCP-to-MCP dependency was introduced.

## Evaluation

The deterministic retrieval evaluation is `scripts/retrieval_quality.py`. The external
collection suite is `config/retrieval-eval-2026-12-16.json`; its report is
[`docs/analysis/retrieval-eval-collections-2026-12-16.md`](analysis/retrieval-eval-collections-2026-12-16.md).
It covers collection filtering, cross-domain retrieval and negative cases. Pending records are
not visible to the public MCP service, so their content is not measured until review. The
existing known-answer suite was rerun and its retrieval summary is unchanged; see
[`docs/analysis/retrieval-eval-after-2026-12-16.md`](analysis/retrieval-eval-after-2026-12-16.md).
No model was used to grade answers, and no record count is treated as a quality measure.

## Disabling, removing or correcting an integration

- **Pause discovery:** set `"enabled": false` on the collection's `discovery` object or
  remove its scheduled run. Existing records and pages stay.
- **Remove the integration:** remove the registry entry, then run validate and build. Records
  that named it are now errors until their `collections` field is removed; an event-based
  membership simply disappears. Delete `reports/collections/<id>.json` and `.md` only after
  deciding whether the state is history worth keeping.
- **Correct attribution or synthesis:** open an issue with the record or report URL, the
  upstream source, what is wrong and what evidence supports the correction. Approved records
  change through `knowledge/updates/`; pending ones can be corrected directly. Do not silently
  rewrite an organizer's title or quote.

## GDHF as a worked example

`config/collections.json` holds `gdhf-knowledge-hub`: the GDHF Knowledge Hub, its publisher,
topics, the `gdhf-2026` event, access and reuse status, limits and `js-array` discovery of
`window.KH_ENTRIES` at `https://www.gdhf.digital/js/knowledge-hub-data.js`. The session entry
URL is the Hub page plus `#s-<id>`, because the publisher has no individual session path.

Verified on 2026-12-16: 94 session entries, 92 transcript links, no recording links, no
per-entry modification date, no documented JSON API, feed or MCP service, and no licence
statement. The robots file allows crawling except `/\_partials/`; the response sends
`content-signal: search=yes, ai-input=yes, ai-train=no`. The Hub describes entries as
summarised from automatic transcripts. Those facts are in
`gdhf-knowledge-hub-overview`; the collection metadata is still marked pending human review.

The existing GDHF records did not need to be edited to join the collection: they already had
`event: gdhf-2026`. Where an existing record described the same session as a Hub entry, the
knowledge-hub entry and transcript link are staged as a source update, not as a duplicate
record.

`open-source-accessibility` is the second, config-only example. It registers the public GitHub
organization for the Open Source Accessibility community and reads
`https://api.github.com/orgs/open-source-accessibility/repos?per_page=100` with the existing
`json` adapter (`items_path` is the top-level array; `url` maps to `html_url`). Discovery
observed eight repositories on 2026-12-16. The GitHub API publishes no robots file; the
configured robots URL answered 404, which discovery treats as no directives. The framework
repository's MIT licence was read; other repository licences remain unverified. The mechanism
needed no new adapter or Python branch for this collection.
