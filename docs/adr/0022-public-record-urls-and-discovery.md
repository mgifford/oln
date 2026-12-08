# 22. Public record URLs and discovery surfaces

Date: 2026-12-05
Status: proposed (implemented in the working tree; owner review and deployment pending)

## Context

The node has 85 approved public records, all reachable only as fragments of a 633 KB homepage.
The MCP server returned `index.html#<id>` as the record URL, so an agent could retrieve a record
but could not cite a stable page. A literal MCP search for `openEHR FHIR` returned nothing even
though the node holds the answer. There was no sitemap, canonical link, JSON-LD, API page or
machine-readable service manifest.

This work was prompted by a broad discoverability brief covering SEO, answer-engine
optimization (AEO) and agent/MCP discovery. Those are different objectives. The charter's
success test is traceability: where a claim comes from, what supports it, who disagrees, what
changed, and whether a test can be reproduced. Stable record pages and citations serve that
test directly. Search-engine metadata and speculative agent-discovery formats are secondary.

Existing plans matter:

- `HANDOVER.md` P0 is human review of 55 pending records, 9 staged updates, PR #46 and issue
  #45. Nothing in this work unblocks that review.
- The 2026-11-29 assessment recommended evidence and verification as the next milestone; that
  capability now exists. The roadmap listed AI, MCP and template extraction as deferred.
- The remote MCP server exists by an earlier owner request (ADR 0019). This ADR extends it; it
  does not reopen the deferred list.
- Principle 2 says not to extract a generic template before a capability has been used. This
  work adds configuration and documentation, not a second template repository.
- Principle 9 forbids a new always-on service without a named consumer. This work adds no
  service. The existing Worker remains optional and reads the published files.

## Decision

1. **Every approved record gets a canonical static page** at `records/<id>/`, generated from
   the approved public row. It also gets `index.json` and `index.md` from the same row.
   `index.html#<id>` remains for incoming links, but is not the citation URL.
2. **MCP results cite the record page.** `search_records` and `list_records` return the canonical
   URL; `get_record` returns the record plus `url`, a `citation` object and the snapshot id.
   Search becomes deterministic token matching with stopword and plural handling, ranked by
   field, instead of a literal substring.
3. **Discovery metadata is generated from one source.** `config/node.json`, the approved rows,
   `VERSION` and `schemas/mcp-tools.json` feed `sitemap.xml`, JSON-LD, `server.json`,
   `server-card.json`, `discovery.json`, `mcp.json`, `topics.json`, `changes.json`,
   `snapshot.json`, `records/index.json`, `llms.txt` and `agents.md`. No hand-maintained SEO
   copy.
4. **The discovery artifacts are layered by confidence.** `server.json` is registry-shaped and was published on
   2026-12-08; the registry is in preview. `server-card.json` is explicitly experimental. `discovery.json` is an OLN
   project convention, not a standard. `llms.txt` is a signpost, not a guarantee.
5. **No synthesis pages or thin keyword pages.** A synthesis page is editorial content and
   needs the same review as a record. The structured records and topic indexes are the current
   source for answer engines.
6. **No `llms-full.txt`.** It would duplicate `resources.json` and go stale.
7. **Priority: this is a P1 enabler, not P0.** The stable-page, citation and search slice
   supports review and research and should ship first. The SEO/AEO metadata, discovery
   manifests and benchmark are P2 and should not displace human review. Root robots/sitemap,
   GitHub topics remain owner actions; the MCP Registry entry was published on 2026-12-08.
8. **Owner decisions remain owner decisions.** The homepage still carries full record cards
   (660 KB) for fragment compatibility; replacing them with compact cards changes the reading
   experience and is not decided here. The origin-root `robots.txt` and sitemap belong to the
   root Pages repository.

## Consequences

- 85 canonical record pages, 123 sitemap URLs and 128 HTML pages at the time of writing.
- The homepage duplicates record text. Canonical links and sitemap prefer the record pages;
  the duplication is a known cost of preserving fragment links.
- The site gains JSON-LD and route metadata. Tests parse every block and check the visible page
  and structured data agree.
- The MCP contract gains `list_records`, `recent_changes`, two resources and citation fields.
  Local and remote servers still share one contract and one fixture set.
- `scripts/check_discovery.py` checks the built artifacts and performs a real MCP round trip.
  `scripts/discovery_benchmark.py` is deterministic retrieval measurement, not an LLM
  benchmark.
- Template/config fields are documented in `docs/NODE-DISCOVERABILITY.md`; no second template
  repository is created.

## Alternatives considered

- **Keep fragments only.** Rejected: no stable citation, no canonical page, search engines see
  one giant page.
- **Make the homepage compact immediately.** Deferred: it is the right performance direction
  but changes existing fragment pages and needs an owner decision.
- **Publish a Server Card and registry entry now.** Rejected for now: the Server Card is
  experimental and registry publication needs namespace authentication and a reviewed
  registration. Prepared, not claimed.
- **Add a search service or vector index.** Rejected: deterministic static retrieval and the
  existing MCP server are sufficient; an always-on service would violate Principle 9.
- **Generate synthesis pages for every question.** Rejected: thin pages and unreviewed editorial
  claims; use records and topics.

## Limits and open questions

- The live site and remote Worker were deployed on 2026-12-08.
- Root `robots.txt`, root sitemap, GitHub topics and Search Console/Bing submission are owner
  actions.
- The MCP Registry entry is active; `server.json` is the published registration.
- The Server Card is experimental; clients are not required to read it.
- AI-client benchmark conditions (no URL; agent-led discovery; preconfigured client) were not
  run against real clients. The harness and prompts are provided; results are not claimed.
- Accessibility: the new pages have one `h1`, landmarks, a skip link and no JavaScript, but the
  85 record pages and `/api/` have not been run through axe in this change.

## Review trigger

Review this ADR when the branch is deployed, when the root Pages settings change, when the
Server Card graduates from experimental, or when an owner decides to compact the homepage.
