# External knowledge collections: repository and GDHF audit

Date: 2026-12-16. Scope: the first integration of an independently maintained knowledge
collection, using the [Global Digital Health Forum (GDHF) Knowledge Hub](https://www.gdhf.digital/knowledge-hub).
This note records what existed before the change, what GDHF actually publishes, and the
smallest implementation that fits OLN. It is an audit, not a finding about GDHF's quality.

## Repository audit

OLN already had most of the machinery an external collection needs. The gap was a
first-class way to name a collection, record how it can be discovered, and associate OLN
records with it.

| Capability | Existing implementation | Reused for collections |
|---|---|---|
| Individual sources and citations | `sources` on each record, `config/sources.json`, `site/sources.json`, source ids from normalised URLs | Yes. A collection is not a source; its upstream entries are cited by URL as normal sources |
| Tracked source changes | `core/sources.py` (`check-sources`), ETag/Last-Modified/content hashes, weekly workflow | Reused as the design pattern; collection discovery has its own state because it reads a metadata index, not one page |
| Events | `config/events.json`, record `event`, `/events/` pages | Reused to associate existing GDHF records with the collection without editing approved records |
| Typed provenance | `upstream` object on records, `assisted_by`, `evidence`, `claims`, `review_status`, `verification`, `review_history` | Reused. Extended only with `upstream.ai_involved` and a new evidence type `conference-summary` |
| Typed relationships and graph | `related`, `relations` with `documented`/`proposed`/`hypothesis`, derived graph and MCP graph tools | Reused; new records use proposed relations only |
| Topic pages, events, sources, search | Static build in `core/build.py`; `/topics/`, `/events/`, `/sources.html`, `/search.html` | Reused; collections get ordinary generated pages and metadata, not a GDHF section |
| MCP contract | 15 read-only tools in `schemas/mcp-tools.json`, local Python and remote Cloudflare Worker, shared parity fixtures | Extended in place |
| Discovery artifacts | `sitemap.xml`, `records/index.json`, `resources.json`, `sources.json`, `federation.json`, `llms.txt`, `agent` files, `discovery.json` | Reused; added `collections.json` and one MCP resource |
| Synthesis | `reports/*.md` with `core/synthesis.py` (`check-reports`) verifying citations, numbers, quotes and stale evidence | Reused for the new synthesis report |
| Retrieval evaluation | `scripts/retrieval_quality.py`, `config/retrieval-eval-2026-12-09.json`, MCP demonstrations and context measurement | Extended with a collection-filtered evaluation case |
| Review workflow | Pending records, staged updates, human approval, `docs/HUMAN-TODO.md` | Unchanged by the implementation. A later maintainer-directed batch published the records as Needs review; collection metadata and staged updates remain unreviewed |

There was no existing "external knowledge collection" concept. `config/sources.json` tracks
individual URLs; `config/events.json` tracks events; the `upstream` object records provenance
for one imported record. None expresses "this independently maintained collection publishes
many entries, can be discovered this way, has these reuse limits, and was last checked then."
A small registry and discovery module were therefore added.

### Existing GDHF records

Before this change there were 17 records with a `gdhf-` id and 28 records with
`event: gdhf-2026`. They cover the overview, day-two AI Commons, AI evaluation, open
models, open-source repositories, digital public goods, policy dialogue, the Pacific CDI
workshop and academy, the Open Health Stack foundation session, posters, exhibits,
conversations, gender, India's ABDM, Kobo Toolbox, and related projects. Two were pending
(`gdhf-2026-ai-evals-four-levels`, `gdhf-2026-overview`).

No separate GDHF database, search index, knowledge graph, MCP server or microsite was
created. Existing records remain the knowledge; the collection is the pointer to the
authoritative upstream.

## What GDHF actually publishes

Checked directly on 2026-12-16 with a normal browser user agent. The public site is a
static, JavaScript-enhanced site built with Lanlan. Response headers included
`content-signal: search=yes, ai-input=yes, ai-train=no`; this is a signal, not a licence.

| Interface | Observed | Assessment |
|---|---|---|
| Knowledge Hub page | `https://www.gdhf.digital/knowledge-hub` returns HTML with a session search UI | Human-facing entry point |
| Structured session metadata | `/js/knowledge-hub-data.js` defines `window.KH_ENTRIES` as a JSON array; 94 entries on 2026-12-16 | The reliable machine-readable source. Read as data; never evaluated as JavaScript |
| Entry fields | `id`, `title`, `date`, `format`, `themes`, `topic_tags`, `regions`, `topics` (some entries), `speakers`, `summary`, `takeaways`, `questions`, `source`, `recording_url`, `transcript_url`; 92 of 94 entries had a transcript link, 0 had a recording link | Metadata and organizer summaries exist; no transcripts were downloaded |
| Stable session identity | Entry `id` plus the page fragment `#s-<id>`; the Knowledge Hub has share links to that fragment | Stable within the collection, but there is no individual session page path or documented permanent-URL policy |
| Conference metadata | `config/events.json` already holds GDHF 2026 dates (2–4 December 2026) and location (Bangkok) | Reused; not copied into the collection registry |
| Themes, topics, regions | Seven track/theme labels, ten topic tags, six regions | Used for filtering and duplicate review; not all OLN topics |
| Publication/modification dates | The Hub page sitemap entry lastmod 2026-12-14; entries carry session date/time only | No per-entry publication or modification date |
| Feeds/APIs | No RSS/Atom link in the page head; `/feed.xml`, `/rss.xml`, `/knowledge-hub.json` and `/api` returned 404; no JSON-LD on the Hub page | No documented public API or feed was found. Do not invent one |
| `llms.txt` | Present, lists site pages and descriptions, not the 94 sessions | Usable as human/agent documentation, not as a session feed |
| Sitemap | `/sitemap.xml` lists 22 site URLs, not session URLs | No session-level sitemap |
| Robots | `Allow: /`, `Disallow: /_partials/`; sitemap declared | Discovery respects this. It requests only the metadata file, not partials |
| MCP | `/mcp` and `/.well-known/mcp.json` returned 404; no documented endpoint | No verified upstream MCP service. OLN does not require one |
| Licensing | No licence or reuse statement found on the Hub page; transcripts are described as "Unedited automatic transcript; it may contain errors" | Licence unverified. Link and index metadata; do not redistribute summaries or transcripts |
| Accessibility | Page uses native buttons, `aria-expanded`, filters and a summary status region; audio has a download link | Not audited in this change. No claim of conformance |

The Hub's own text labels entries as "Summarised from the session transcript." The
transcript is automatic and may contain errors. That makes the entries an organizer
summary, not independent verification and not a primary statement. The Hub says selected
sessions are added as transcripts are processed, so coverage is partial; entries are not a
complete record of the forum.

## Smallest viable approach

1. Add `config/collections.json`: hand-reviewed facts about a collection, its discovery
   mechanism, reuse status, topics, events and limitations. Discovery state lives under
   `reports/collections/`, not duplicated in the registry.
2. Add `core/collections.py`: two small adapters (`js-array` and `json`), bounded HTTP with
   conditional requests, ETag/Last-Modified, timeouts, retries, robots checking, content
   hashing, change detection, duplicate candidates, and a Markdown report. No crawler, no
   transcript download.
3. Associate records with a collection through an optional `collections` field, and
   inherit membership from `collection.events` for records already tagged with an event.
   That avoids editing approved GDHF records just to mark membership.
4. Extend the build with a generic `/collections/` index and page per collection, show the
   association on records and events, and publish `collections.json` for clients.
5. Extend MCP in place: a `collection` filter on `search_records`, `list_records` and
   `get_research_bundle`; one `list_collections` tool; the `oln://collections.json`
   resource. Existing tool names, arguments and response fields remain valid.
6. Add a weekly GitHub Actions discovery job that opens or updates one issue only when a
   collection has a substantive change or an error, using the existing reporting pattern.
7. Add pending records and research questions for human review; nothing is approved by the
   implementation. (A later maintainer-directed batch publication labelled the records Needs
   review; it did not perform the checks.)

## Deliberately not done

- No copy of the 94 organizer summaries, takeaways or questions.
- No transcript, recording or PDF download. Links are recorded; content is not.
- No GDHF-specific database, search, graph, MCP server or website section.
- No runtime call from OLN's MCP service to GDHF. OLN answers from its reviewed snapshot.
- No MCP-to-MCP dependency.
- No treatment of the restricted draft Bangkok Statement. The public Hub entry for the
  policy dialogue was not used to add content about that draft.
- No new general-purpose record type; existing resource, question, lesson, evidence and
  synthesis mechanisms are reused.
- No deployment, approval, publication or merge. Those remain owner decisions.

## Limits of this audit

- The GDHF site can change without notice. Discovery state records what was observed and
  when; it does not assert that the upstream will keep the same shape.
- Metadata presence is not evidence that a session was accurately captured. Organizer
  summaries, automatic transcripts and speaker statements remain distinguishable.
- Licensing was not established. Reuse stays "link and limited metadata" until a person
  confirms otherwise.
- Accessibility of the external Hub was not tested with assistive technology.
- The OECD privacy pages returned HTTP 403 to the audit client; they are recorded as
  unverified rather than described from memory.
