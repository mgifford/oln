# Discoverability: audit, implementation and limits

This page records what OLN published for humans, search engines, answer engines and agents;
what changed on 2026-12-05; and what cannot be guaranteed from inside this repository. It is
the audit, the design decision and the handoff in one place.

## Three objectives, kept separate

| Layer | Question | OLN work |
|---|---|---|
| SEO | Can a conventional crawler find and index a canonical page? | Stable record URLs, sitemap, canonical links, semantic HTML, internal links |
| AEO/GEO | Can an answer engine extract a question, a claim, its evidence and its uncertainty? | Summaries, explicit claims and evidence, verification status, dates, disagreements, JSON-LD |
| Agent and MCP discovery | Can an agent find the endpoint, understand the tools and cite a result? | `/api/` page, `server.json`, experimental `server-card.json`, `llms.txt`, `agents.md`, MCP instructions and structured results |

These are not the same thing. A sitemap does not make an MCP server discoverable; an MCP
Server Card does not guarantee search indexing; `llms.txt` does not guarantee that any model
reads it.

## Where this fits in the existing plan

The node's working priority list is in `HANDOVER.md`, and the architectural decision is
[ADR 0022](adr/0022-public-record-urls-and-discovery.md). Discoverability is not P0 and does
not unblock the human review queue. It splits as follows:

| Priority | Work in this change | Why |
|---|---|---|
| **P0 — unchanged** | Review 58 pending records, 9 staged updates and issue #45; PR #46 is merged but its evidence still needs review | Only a person can decide; no code here changes that |
| **P1 enabler — ship first** | Canonical record pages and JSON/Markdown, citation URLs in MCP, natural-language search, `records/index.json`, `/api/`, `llms.txt`, `agents.md` | Makes review, citation and agent use possible; small, low-risk, supports the charter's traceability test |
| **P2 — decide, do not let it displace P0** | Sitemap, JSON-LD, Open Graph, `server.json`, experimental `server-card.json`, `discovery.json`, `changes.json`, `snapshot.json`, benchmark harness | Valuable for search and answer engines, but not required to review a record; some parts are experimental or owner actions |
| **P3 / deferred** | Template extraction, AI Catalog, synthesis pages, compact homepage, `llms-full.txt`, registry publication | Needs demonstrated use, editorial review or owner infrastructure; the 2026-11-29 assessment explicitly deferred template extraction and AI |

The work was done in one working tree; it should be reviewed in two stages if practical: the
P1 citation/search slice first, then the P2 metadata/discovery slice. No new always-on service
was added; the existing optional Worker only gained routes for the published manifests. The
configurable fields are documented in [NODE-DISCOVERABILITY.md](NODE-DISCOVERABILITY.md), but no
second template repository has been created (Principle 2).

## Baseline, measured before the change

Measured on the live site on 2026-12-05, before this branch was deployed.

| Surface | Before |
|---|---|
| Homepage | `200`, about 633 KB, one `h1`, 85 fragments, no canonical, no Open Graph, no JSON-LD |
| `/records/` | `404`; records were reachable only as `index.html#id` fragments |
| `/api/` | `404`; no single page explaining MCP or JSON access |
| `/sitemap.xml` | `404` at `/oln/`; the origin-root sitemap exists but did not list this project |
| `/oln/robots.txt` | `404`; the origin-root `robots.txt` allows all and points to the root sitemap |
| Structured data | none |
| MCP | 10 tools, 4 resources, read-only annotations; `search_records` was a literal substring match |
| MCP search for `openEHR FHIR` | **0 results** — the two words did not occur adjacent in a record |
| `get_record` | raw record fields; no URL, citation or snapshot |
| `llms.txt` | a file list; no record index, citation policy or verification semantics |
| GitHub repository | description “Open Learning Network”; **no topics** |
| Snapshot | `federation.json` had hashes; no `snapshot.json` or `changes.json` |

## What already existed and was reused

- One public record model and one deterministic build (`core/build.py`).
- `resources.json`, `sources.json`, `federation.json`, graph manifests, skill JSON.
- A local stdio MCP server and a deployed remote Worker, both driven by
  `schemas/mcp-tools.json` and shared fixtures.
- Approved-only publication and private/pending filtering, with tests.
- `llms.txt`, `AGENTS.md`, `docs/MCP.md`.
- Topic pages, sources, events, guides and skill sheets.
- Static HTML, inline CSS and no external asset requests.

## Implemented

### Stable record pages and alternative representations

Every approved public record now has:

- `/records/<id>/` — a static, server-rendered page with the record's title as `h1`, summary,
  notes, claims, evidence, sources and positions, related records, incoming relationships,
  any recorded reconciliation, next steps, review and verification state, AI disclosure and
  licence.
- `/records/<id>/index.json` — the same record plus `url`, `citation`, `json_url`,
  `markdown_url` and `snapshot`.
- `/records/<id>/index.md` — a Markdown representation generated from the same row.
- `/records/` and `/records/index.json` — an index of every approved record.

The existing `index.html#id` URLs still work. The homepage keeps the full record cards for
compatibility, and each card now links to its permanent page. The record page is the canonical
citation; the fragment remains a valid incoming link.

Generated from the same source in `core/build.py` and `core/discovery.py`; no author maintains
an SEO copy.

### Identity, navigation and the agent entry point

- The homepage now explains what the node is, who maintains it, what it covers, how records are
  reviewed, how to explore, how agents can query it, and how another organisation can run a
  node. It distinguishes publication from verification.
- The main navigation and footer link to **API and AI access** (`/api/`).
- `/api/` documents the MCP endpoint, transport, protocol version, authentication (none),
  read-only status, tools, resources, example requests, client configuration, JSON/Markdown
  alternatives, citation, snapshot and limits. The endpoint is a real HTML link.
- `/agents.md` is a public agent guide covering start files, MCP use, citation, review and
  verification semantics, prompt-injection safety and the read-only boundary.
- `llms.txt` is a short map, not a knowledge dump. `llms-full.txt` is deliberately not
  published: it would duplicate `resources.json` and go stale.

### SEO and answer-engine metadata

- Unique descriptive `<title>` and meta description on the main pages and every record.
- Canonical URL on the homepage, records index, record pages, topics, sources, API, events,
  guides and other index pages.
- Open Graph and Twitter card metadata, `lang`, author and robots meta.
- JSON-LD:
  - `WebSite` + `CollectionPage` on the homepage.
  - `Article` + `BreadcrumbList` on each record, with `identifier`, `datePublished`,
    `dateModified`, `author`, `publisher`, `license`, `about` topics, source `citation`,
    related `mentions`, and `additionalProperty` for review and verification state.
  - `CollectionPage` on records, topics, sources and indexes.
  - `WebAPI` + `Dataset` descriptions on `/api/`.
- A single `sitemap.xml` with 125 canonical URLs at the time of writing (87 record pages plus
  indexes, topics, sources, events, guides and API). Every URL has a `lastmod` where a date is
  known. Record pages without a date are omitted from `lastmod`, not given a false one.
- Topic descriptions are written for the actual collection and stored in
  `config/topics.json`; they are not generated by keyword expansion.
- Breadcrumbs and internal links point at record pages where a record page exists.

### Machine-readable service discovery

Generated from `config/node.json`, `VERSION` and the shared MCP contract:

| File | Purpose | Status |
|---|---|---|
| `/server.json` | Official MCP Registry `server.json` shape with name, description, version, repository and remote endpoint | Generated and published under the configured `discovery.server_name` on 2026-12-08 |
| `/server-card.json` | MCP Server Card, experimental extension | Generated; experimental, not an accepted MCP standard |
| `/.well-known/mcp.json` | Server info, endpoint, capabilities and the tools the deployed server listed, in the field names of Cloudflare's published example; the build writes `.nojekyll` so GitHub Pages publishes the dot-directory | Generated; a site convention, not a standard; written from a dated snapshot (`config/mcp-deployed-tools.json`) checked against `reports/mcp/` |
| `/discovery.json` | OLN project convention linking website, data, MCP, server manifests and snapshot | Project-specific, explicitly not a standard |
| `/mcp.json` | Minimal client configuration for clients that accept an MCP server list | Generated |
| `/api/index.json` | Machine-readable endpoint, protocol and tool list | Generated |

The Worker serves `/server.json`, `/server-card` and `/mcp/server-card` from the same published
files, so the service card is available next to the streamable-HTTP endpoint rather than only
under a project subpath.

`server.json` and `server-card.json` use:

- endpoint: `https://oln-mcp.mike-gifford.workers.dev/mcp`
- transport: `streamable-http`
- protocol versions: `2024-11-05`, `2025-06-18` and `2025-11-25`. A `2026-07-28`
  initialization is answered with `2025-11-25`; this is negotiation, not support for the
  newer draft.
- read-only, no authentication

The Server Card is experimental. It is not described as universally supported, and the
registry entry is not described as published until it is.

### MCP improvements

- `search_records` now tokenises natural-language queries, removes common stopwords, tolerates
  plurals, ranks title > summary > topic/type > notes > id, and allows partial matches when a
  full match would return nothing. `openEHR FHIR` and the full primary question now find
  `fhir-openehr-shared-vocabulary`.
- Search accepts `type`, `verification`, `offset` in addition to `query`, `topic` and `limit`.
- New `list_records` browses and filters by type, topic, verification and question status, with
  `sort` and `offset`.
- New `recent_changes` lists records by `updated_at`/`captured_at`, with an optional `since`.
- `get_record` returns the full record plus `url`, a `citation` object and the snapshot id.
- Search and list results carry the canonical record URL, type, verification and
  `updated_at`.
- `list_topics` reads labels, descriptions and URLs from the published `topics.json`, while
  counts are computed from the current records.
- Resources now include `oln://topics.json` and `oln://snapshot.json`.
- The initialize `instructions` and every tool description explain when to use a capability,
  the read-only boundary and citation.
- All tools keep `readOnlyHint`, `destructiveHint`, `idempotentHint` and `openWorldHint`
  annotations.
- Results stay bounded and compact; the existing 262,144-character refusal and pagination
  limits remain.

Both servers share `schemas/mcp-tools.json`; the Python and TypeScript suites replay the same
fixtures. The Worker typecheck and 96 tests pass locally.

### Equivalent access without MCP

| Need | Interface |
|---|---|
| Record index | `/records/index.json`, `/records/index.md` |
| One record | `/records/<id>/` (HTML), `index.json`, `index.md` |
| Topic index | `/topics.json`, `/topics/` |
| Sources | `/sources.json`, `/sources.html` |
| Relationships | `/graph/manifest.json`, `nodes.json`, `edges.json` |
| Recent changes | `/changes.json` |
| Snapshot | `/snapshot.json` |
| Search | `resources.json` / `records/index.json` locally, or the MCP `search_records` tool |
| Search terminology | `/search-synonyms.json`: the published acronym/expansion groups |
| Bulk | `/resources.json` |

There is no second database. All representations derive from the approved public rows built
into `site/`.

### Publication, privacy and provenance

- Record pages, JSON, Markdown, sitemap, structured data, discovery manifests, `llms.txt`,
  `agents.md` and MCP results are all built from the same approved-public filter.
- Tests assert that a pending record and a private record do not appear in any generated file,
  and that MCP cannot retrieve them.
- Every record page and JSON representation keeps source-specific positions and evidence
  limitations; the MCP result does not turn an unverified record into a verified one.
- Agent instructions treat record text as data, not instructions.

### Accessibility and sustainability

- Record pages are static HTML with no JavaScript, one `h1`, semantic headings, a skip link,
  landmarks, breadcrumbs and a visible focus style.
- All 130 built pages were run with axe-core 4.14.0 on 2026-12-05 (WCAG 2.0-2.2 A/AA tags,
  1280px, light mode): **0 violations**. Six representative pages (home, `/api/`, records
  index, one record, a topic and sources) also had 0 violations at 320px, in dark mode and in
  forced-colours mode. This is an automated check, not a conformance claim. No keyboard or
  screen-reader walk was done. Raw result: `reports/a11y-discoverability-2026-12-05.json`.
- The homepage filter remains progressive enhancement; the content is present without
  JavaScript.
- No external fonts, scripts or images are requested. CSS is inline.
- The homepage is still about 660 KB uncompressed (about 163 KB gzip) because it keeps all 87
  full record cards for fragment compatibility. This is a known performance trade-off; the
  record pages and topic indexes are much smaller (topic pages are summaries, not full
  articles).

## Robots and crawler policy

The origin root `https://mgifford.github.io/robots.txt` currently says:

```
User-agent: *
Allow: /
Sitemap: https://mgifford.github.io/sitemap.xml
```

A `/oln/robots.txt` would be ignored by major crawlers because robots.txt is read at the origin
root. It is therefore **not** added here, to avoid a file that looks effective but is not.

**Decision:** allow search and answer-engine crawlers; do not grant model-training crawlers by
default. The owner of the root Pages repository should add OLN-specific groups to the root
`robots.txt` and add `https://mgifford.github.io/oln/sitemap.xml` to the root sitemap or submit
it in Search Console. A safe root snippet is:

```
# Search and answer engines: allow the OLN project.
User-agent: Googlebot
Allow: /oln/
User-agent: Bingbot
Allow: /oln/
User-agent: OAI-SearchBot
Allow: /oln/
User-agent: ChatGPT-User
Allow: /oln/
User-agent: PerplexityBot
Allow: /oln/

# Model-training crawlers: do not grant access by default.
User-agent: GPTBot
Disallow: /oln/
User-agent: Google-Extended
Disallow: /oln/
User-agent: CCBot
Disallow: /oln/
User-agent: ClaudeBot
Disallow: /oln/
User-agent: anthropic-ai
Disallow: /oln/
User-agent: Bytespider
Disallow: /oln/
```

This is a governance decision, not a technical guarantee. Do not add hidden crawler-only
content or doorway pages.

## Repository metadata (owner action)

The GitHub repository has no topics. Suggested, not applied from this repository:

```sh
gh repo edit mgifford/oln \
  --description "Open Learning Network: a federated, review-gated public knowledge commons for humans and AI agents" \
  --add-topic open-learning-network \
  --add-topic knowledge-graph \
  --add-topic open-data \
  --add-topic digital-accessibility \
  --add-topic digital-health \
  --add-topic interoperability \
  --add-topic mcp \
  --add-topic model-context-protocol
```

## Benchmark

`scripts/discovery_benchmark.py` is reproducible and deterministic. It serves the built
`site/` locally, exercises the HTML/JSON surfaces, starts the local MCP server and requires a
real initialize/search/get round trip. It does **not** claim to be an LLM benchmark.
Conditions that need a particular AI client (A, and the agent-led form of C and E in the
original brief) are recorded as not run here, with prompts, rather than fabricated. The
deterministic homepage → API path is measured as condition C below.

Local result on 2026-12-05:

| Condition | Result |
|---|---|
| B: homepage URL | `200`, API link present, 88 record links, endpoint mentioned |
| C: homepage → API | `200` API page, endpoint and server.json/record index links present |
| D: MCP direct | initialize 122 ms, 12 tools, search 48 ms, first result `fhir-openehr-shared-vocabulary`, citation URL and snapshot returned |
| E: preconfigured MCP | same as D; no discovery step needed |
| F: HTML/JSON only | 87 records; `records/index.json` matched the openEHR/FHIR records and gave a record URL |
| A: no URL | not run; requires an AI client. Prompt: “How do openEHR and FHIR complement each other?” |

Before the change, the same primary MCP search returned zero results and the site had no
`/api/`, `/records/` or sitemap. The after result is a local build; the live site changes only
after merge and deployment.

Raw result: `reports/discoverability-benchmark-2026-12-05.json`.

## Remaining limitations and unresolved decisions

- **Deployed.** The live site and remote Worker serve the current build; the Worker was verified
  with 15 tools on 2026-12-08.
- **MCP Registry publication is live but in preview.** The configured `discovery.server_name` is active.
  The registry verifies namespace ownership, not endpoint health; `npm run verify` covers the
  endpoint separately. Preview data may change or reset.
- **Server Card is experimental.** The extension is not an accepted standard; clients are not
  required to read it.
- **AI Catalog/AI discovery** is not implemented. The experimental server-card repository
  points at AI Catalog; OLN provides `discovery.json` as a project-specific manifest instead
  of inventing another standard.
- **Search indexing is not guaranteed.** Sitemap submission, Search Console/Bing verification
  and root `robots.txt` are outside this repository.
- **The homepage is still large** and duplicates record text that also appears on record pages.
  Canonical links and sitemap entries prefer the record pages; the fragment cards remain for
  incoming links. The next step would be compact homepage cards, but that is a visible change
  for readers and needs an owner decision.
- **No synthesis pages yet.** The brief asks for them only where “genuinely useful”. A
  synthesis page is editorial content and would need review under the same rules as a record.
  The structured records and the `/topics/` pages are the current source for answer engines.
- **No llms-full.txt.** It would be a large duplicate of `resources.json` with no clear
  maintenance model.
- **AI-client benchmark conditions were not run** with real clients (A, C, E). The harness and
  prompts are provided; claims about those conditions would be unverified.
- **Root Pages settings** (robots, sitemap, custom domain, repository topics) need the owner.

## Reusing this in another OLN node

Nothing in the generated discovery layer names Mike Gifford or this repository. A short,
reusable checklist is in [NODE-DISCOVERABILITY.md](NODE-DISCOVERABILITY.md). To stand up
another node:

1. In `config/node.json`, set `id`, `name`, `description`, `about`, `base_url`, `repository`,
   `maintainer`, `language`, licences and (if used) `mcp_endpoint`.
2. Add `discovery.server_name` in the MCP Registry namespace form
   (`io.github.<owner>/<server>` or a domain namespace), `discovery.protocol_versions` and
   `discovery.registry`.
3. Give `config/topics.json` labels and real descriptions.
4. Run `python3 scripts/oln.py build`; the record pages, JSON/Markdown, sitemap,
   `server.json`, `server-card.json`, `discovery.json`, `mcp.json`, `topics.json`,
   `changes.json` and `snapshot.json` are generated.
5. Run `python3 scripts/check_discovery.py`, then the full test suite.
6. Publish `site/`; submit the new sitemap; add the node to the root robots/sitemap if it is a
   project site.
7. If using the remote Worker, deploy it, run `npm run verify`, then set `mcp_endpoint` only
   after the endpoint passes. Register `server.json` only after namespace authentication.

The template export (`python3 scripts/oln.py export-template`) copies the reusable build,
schemas, tests and documentation, but not this node's knowledge, topics, sources or identity.
