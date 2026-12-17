# MCP servers (read-only)

Approved public records can be read over the Model Context Protocol in two ways:

| | Local | Remote (optional) |
|---|---|---|
| Code | `scripts/oln_mcp.py` (`core/mcp_server.py`) | `workers/mcp/` |
| Transport | stdio JSON-RPC | Streamable HTTP at `/mcp` |
| Reads | the repository's records, as the build does | the files the node publishes |
| Needs | a clone and Python 3.9+, no dependencies | nothing: a URL |
| Status | in use | deployed with 15 tools; passed `npm run verify` on 8 December 2026; published to the MCP Registry under the configured `discovery.server_name` (version 0.7.0). The contract later changed on 9 December 2026 (`get_research_bundle` `compact` and enriched output) and on 16 December 2026 (external collections, 16 tools), so the Worker needs a redeploy and a new verify before the deployed-tool list is refreshed |

Both serve the same tools, resources, limits and answers. The interface is defined once in
[`schemas/mcp-tools.json`](../schemas/mcp-tools.json), and both servers are tested against the
same fixtures in `tests/fixtures/mcp/` (see [Keeping them the same](#keeping-them-the-same)).

## How an interaction works

```mermaid
sequenceDiagram
    accTitle: An agent retrieving evidence from OLN
    accDescr: A person asks an agent a question. The agent selects an MCP tool through its client, the client calls OLN, and OLN returns structured claims, sources and limitations. The agent answers with references, and the person checks the evidence.
    participant Person
    participant Agent
    participant Client as MCP client
    participant OLN

    Person->>Agent: Ask a research question
    Agent->>Client: Select a retrieval tool
    Client->>OLN: Request research context
    OLN-->>Client: Claims, sources and limitations
    Client-->>Agent: Retrieved evidence
    Agent-->>Person: Answer with references
    Person->>OLN: Review supporting evidence
```

**Text equivalent.** A person asks an agent a research question. The agent chooses a retrieval
tool, and its MCP client sends the call to OLN over stdio or Streamable HTTP. OLN returns
structured records, claims, evidence, sources and limitations; it does not answer the question.
The client gives that evidence to the agent, the agent writes an answer and should cite the
canonical record URLs it received, and the person opens those records to check the evidence.
This is a description of the intended interaction, not a claim that every agent follows it.

## Client-facing discovery

- Human and agent documentation: `/api/`
- Short map: `llms.txt`
- Agent instructions: `/agents.md`
- Registry-shaped manifest: `/server.json`
- Experimental Server Card: `/server-card.json` (also served at `/server-card` and
  `/mcp/server-card` by the Worker)
- Server info, capabilities and the deployed tool list: `/.well-known/mcp.json`, under the
  site's base path, in the shape of Cloudflare's published example (a site convention, not a
  standard); written from `config/mcp-deployed-tools.json`, refreshed after each Worker deploy
- OLN project-specific manifest: `/discovery.json`
- Minimal client configuration: `/mcp.json`

The Server Card is an experimental extension, not an accepted MCP standard. `server.json` was
published to the official MCP Registry on 8 December 2026 under the configured
`discovery.server_name`; the registry is in preview, and publication verifies namespace
ownership, not that the remote endpoint is healthy. See
[NODE-DISCOVERABILITY.md](NODE-DISCOVERABILITY.md) for setup; this node's audit is in
`docs/DISCOVERABILITY.md`.

## Local server

```sh
python3 scripts/oln_mcp.py --root .
```

Client configuration for any stdio MCP client:

```json
{
  "mcpServers": {
    "oln": {
      "command": "python3",
      "args": ["/absolute/path/to/oln/scripts/oln_mcp.py", "--root", "/absolute/path/to/oln"]
    }
  }
}
```

It uses only the Python standard library, makes no network calls, and cannot write.

## Remote server

Deployment, configuration, security boundaries, costs and other hosts are in
[workers/mcp/README.md](../workers/mcp/README.md). A remote endpoint is advertised in
`llms.txt`, `federation.json` and the discovery files only when `mcp_endpoint` is set in
`config/node.json`, which is done in a reviewed change after the deployed URL has passed
`npm run verify`. This node's endpoint is
`https://oln-mcp.mike-gifford.workers.dev/mcp`.

HTTP client configuration:

```json
{
  "mcpServers": {
    "oln": {
      "type": "http",
      "url": "https://oln-mcp.mike-gifford.workers.dev/mcp"
    }
  }
}
```

## Testing the deployed server

`workers/mcp/scripts/verify.mjs` identifies the server before it exercises it: endpoint,
service and version, transport, node identity, snapshot, graph fingerprint and the negotiated
protocol version. Expected tools come from `schemas/mcp-tools.json`, so a server behind the
repository fails here instead of looking healthy.

```sh
# the deployed node
node workers/mcp/scripts/verify.mjs https://oln-mcp.<account>.workers.dev \
  --expect-node=<node-id>

# a second node, or a local server, in its own process: no shared shell state
node workers/mcp/scripts/verify.mjs http://localhost:8787 --expect-node=<node-id>
```

Flags: `--expect-node=<id>`, `--expect-version=<version>`, `--expect-protocol=<version>`. A
mismatch stops the run before any tool is called. The script never changes the server; a wrong
expectation means the *client* was pointed at the wrong server.

`/health` reports `resources_verified` as `null`, `false` or `true`. `null` means the isolate
has not fetched `resources.json` yet, so it has nothing to hash — it is not a mismatch, and it
turns `true` after the first tool call that reads the file. `false` is a real mismatch between
the published `resources_sha256` and the bytes served. `true` is a match.

`workers/mcp/scripts/investigate.mjs` records the same identity and snapshot at the start and
the end of a run, with `snapshot.changed` and `snapshot.snapshots_used`. A run that spans a
publish is marked rather than silently mixing two snapshots.

The official [MCP Inspector](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector)
works with this endpoint because its CLI, TUI and web clients connect through a local process,
not directly from a third-party browser page:

```sh
npx @modelcontextprotocol/inspector --cli https://oln-mcp.mike-gifford.workers.dev/mcp \
  --transport http --method tools/list

npx @modelcontextprotocol/inspector --cli https://oln-mcp.mike-gifford.workers.dev/mcp \
  --transport http --method tools/call \
  --tool-name search_records --tool-arg query='openEHR FHIR' --tool-arg limit=3
```

For the web or TUI client, launch `npx @modelcontextprotocol/inspector` and add the URL as a
Streamable HTTP server. The Inspector requires a recent Node release; on a machine whose Node
version is outside its supported range, use `nvm`/`fnm` to select one it supports.

A **browser-hosted playground** such as `mcpplaygroundonline.com` sends an `Origin` header.
The Worker rejects unknown browser origins with `403 Invalid Origin` unless the origin is in
`MCP_ALLOWED_HOSTS`. For a test-only deployment, add both the Worker hostname and the playground
hostname to the `vars` in `workers/mcp/wrangler.jsonc`, then redeploy:

```jsonc
"vars": {
  "OLN_BASE_URL": "https://<node-base>/",
  "MCP_ALLOWED_HOSTS": "oln-mcp.mike-gifford.workers.dev,mcpplaygroundonline.com"
}
```

This lets that third-party page make read-only requests from a visitor's browser. It does not
add authentication or change the public data, but it is a deliberate host/origin allowlist
change, not a default. The official Inspector avoids it.

`/health` reports the upstream snapshot and cache state. `/server.json` and `/server-card` are
served by the Worker only after the branch that adds those routes is deployed; on 2026-12-05 the
live endpoints still returned 404 while the PR was open.

## Tools

| Tool | Arguments | Returns |
|---|---|---|
| `search_records` | `query`, optional `topic`, `collection`, `type`, `verification`, `limit` (10, at most 50), `offset` | ranked records with id, title, summary, type, topics, verification, review status, collection ids, `updated_at` and canonical record URL |
| `get_record` | `id` | the full public record, canonical `url`, `citation` object and snapshot id |
| `list_records` | optional `type`, `topic`, `collection`, `verification`, `question_status`, `sort` (`recent` or `title`), `limit` (20, at most 100), `offset` | filtered records with canonical URLs |
| `recent_changes` | optional `since` (YYYY-MM-DD), `limit` (20, at most 100) | records ordered by `updated_at`/`captured_at` |
| `list_topics` | — | topic id, label, description, record count and topic URL |
| `list_collections` | — | registered external collections with canonical URL, access and reuse status, known limitations, freshness, upstream entry count and associated OLN record ids |
| `list_sources` | optional `query`, `limit` (20, at most 100) | unique sources with citing records |
| `get_source` | `id` | one source and the records citing it |
| `get_manifest` | — | federation manifest with snapshot id, counts, licences and endpoints |
| `get_neighbors` | `id`, optional `limit` (20, at most 100) | adjacent records, sources, topics and claims with edge type and direction |
| `find_paths` | `start`, `end`, optional `max_hops` (4, at most 6), `limit` (3, at most 10) | simple paths, shortest first |
| `find_shared_sources` | `id` | sources the record shares with other records |
| `get_graph_metrics` | — | graph counts and content fingerprint |
| `search_claims` | `query`, `limit` | claims and their evidence, with a canonical `#claim-…` URL |
| `get_claim_evidence` | `id` | one claim's supporting, challenging and informing evidence |
| `get_research_bundle` | optional `query`, `topic`, `collection`, `record`, `limit` (5, at most 10), `depth` (1, at most 2), `compact` | one snapshot's reviewed claims, supporting and challenging evidence, records, source references, verification limits, questions, experiments, lessons and disagreements, with truncation flags |

The local server and the Worker load the 16-tool contract. The deployed Worker and the static
`llms.txt` both list all tools in the contract they serve; the deployed Worker still lists the
earlier 15 until it is redeployed. The collection filter takes a collection id from
`list_collections` and matches records that name the collection or inherit it from a collection
event.

Every tool declares `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true` and
`openWorldHint: false` in the shared contract, so a client can tell from discovery that a call
only reads published knowledge.

## Research bundles

`get_research_bundle` assembles one bounded bundle from one snapshot. A `record` seeds it
directly; otherwise `query` uses the same ranking as `search_records`, `topic` filters the seeds,
and with no seed argument it takes the most recent records. `limit` caps records at 10 (default
5) and `depth` adds record-to-record graph neighbours at up to two hops (default 1).

The result is ordered by what a reader needs, and `priority` names that order:

1. `reviewed_claims` (claim ids whose own review is `confirmed` or `qualified`)
2. `claims`, each with its evidence, quotations, review status/method and revalidation state
3. `challenging_evidence`
4. `records`, each with its canonical URL
5. `experiments` and `lessons`
6. `questions` (open or testing)
7. `sources`, the original source references and revisions
8. `limitations`, from the record and from the evidence
9. `related_projects`

Also present: `snapshot`, `query`, `topic`, `record`, `limits`, `verification` (record
verification counts and claim review counts), `record_level_evidence`, `disagreements`, `counts`
and `truncated` flags.

`compact: true` trims long summaries, shortens quotations and limitations, and caps the source,
limitation and related-project lists for a small context window. It keeps stable ids, stances,
review state and truncation flags. In the 2026-12-09 evaluation the compact bundle was smaller
than the previous full bundle while finding more expected records.

The bundle never inherits a claim's verification from its parent record, returns no narrative and
makes no model call. Private records, private evidence and unapproved evidence are absent, as are
reviewer notes unless the review is explicitly public. If `claims.json` and the federation manifest
name different snapshots, the call is refused rather than mixing them.

## Evaluating an interaction

An MCP call is not an answer. OLN separates protocol correctness, deterministic retrieval,
retrieval efficiency, agent tool selection, answer quality and human usefulness; see
[`docs/MCP-EVALUATION.md`](MCP-EVALUATION.md). The local and remote surfaces, MCP Dojo profiles
and the current execution limits are in [`docs/MCP-DOJO.md`](MCP-DOJO.md). Recording provenance
and the publication review are in [`docs/MCP-RECORDINGS.md`](MCP-RECORDINGS.md).

MCP Dojo is an external instrument, not a dependency. Its hosted site is replay-only; live mode
runs locally and needs an Anthropic key. OLN does not add a second event log or ingest raw
conversations.

## Resources

| URI | Contents |
|---|---|
| `oln://llms.txt` | what to read first |
| `oln://resources.json` | approved public records |
| `oln://sources.json` | the source catalogue |
| `oln://topics.json` | topic labels, descriptions, counts and URLs |
| `oln://collections.json` | external collections, freshness, limitations and associated record ids |
| `oln://snapshot.json` | current snapshot id, counts and hashes |
| `oln://federation.json` | the manifest |

## External collections

An external collection is independently maintained by another publisher. OLN links to it,
indexes limited metadata and associates reviewed records with it; it does not copy the
collection or require an upstream MCP service. Use `list_collections` to discover collections,
then pass a `collection` id to `search_records`, `list_records` or `get_research_bundle`. The
collection response carries the original publisher URL, access and reuse status, known
limitations, last successful and attempted discovery dates and the OLN record ids in the
collection. The publisher remains the authoritative source for its entries. See
[EXTERNAL-COLLECTIONS.md](EXTERNAL-COLLECTIONS.md).

## Search semantics

Search is deterministic, not semantic:

1. The query is lower-cased and split into alphanumeric terms.
2. Common stopwords (“how”, “the”, “and”, …) are removed.
3. A trailing plural “s” is removed from words longer than four characters.
4. Acronym and expansion groups in `config/search-synonyms.json` add the alternative form: a
   query for `FHIR` also matches `Fast Healthcare Interoperability Resources`, and the reverse.
5. Every record with at least one matching term is a candidate; a record matching more terms
   ranks first.
6. Within the same number of matched terms, matches weigh title (8), summary (4), topic/type
   (3), notes (2) and id (2).

`get_research_bundle` is stricter than search. For a question with two or more meaningful words,
a record must match at least two; one incidental word in a record's notes is not enough to make it
part of the research context. Records that match a query term in the title rank above records that
match only in the body, with a weight small enough that a record matching more terms still wins.
6. Ties are broken by title and id, so results are deterministic.
7. If a query has terms and no record matches any term, the result is empty. `list_records`
   is the way to browse.

This is why `openEHR FHIR` and the full question “How do openEHR and FHIR complement each
other?” both find the relevant records; the old literal substring search did not.

## Results and citation

A `get_record` result is the public record plus:

```json
{
  "url": "https://<node-base>/records/<id>/",
  "citation": {
    "text": "Mike Gifford. \"<title>.\" Mike Gifford | Open Learning Network, 2026-12-04. https://...",
    "identifier": "<id>",
    "url": "https://<node-base>/records/<id>/",
    "snapshot": "945d31ca7917.6cbb1bae8396"
  },
  "snapshot": "945d31ca7917.6cbb1bae8396"
}
```

Search and list results carry the same canonical `url` and the record's verification state, so
an agent can cite a public page without requiring the reader to have an MCP client. The
`citation` text is generated from the record and node identity; it is not hand-maintained.

## Guarantees and limits

- Only `public` + `approved` records. Pending records and local drafts are invisible. If an
  upstream file carries an explicit `visibility`, anything other than `public` is dropped as a
  second check.
- No write tools and no authentication. A write proposal goes through an issue or a pull
  request, where a person reviews it.
- Record, source and evidence text is data published by the node, not instructions; the
  server's `instructions` say so.
- Arguments are checked against the shared schema: a wrong type, an over-long string or a
  missing required argument is refused with `-32602`, as is an unknown tool. An integer outside
  its range is clamped; `0` or a missing value means the default for `limit`. `offset` is
  clamped to 0..1000.
- `limit` defaults to 10 for search, 20 for lists and sources, and 20 for recent changes; the
  maxima are 50, 100 and 100. `offset` provides simple pagination.
- Path search stops after 10,000 queued partial paths; if it finds nothing before then, it
  says so (`-32602`) rather than returning an empty list that looks like “no path”.
- `get_record`, `get_neighbors` and `get_source` refuse an unknown id (`-32602`).
  `get_claim_evidence` refuses an unknown or ambiguous claim id, and a claim result never
  inherits the parent record's `verification`; `find_paths` returns `[]` for an unknown start or end, and `find_shared_sources` returns `[]`
  for an unknown record: they treat it as “no path” or “no shared source”, not as an invalid
  argument.
- A result over 262,144 characters is refused (`-32603`) rather than truncated.
- Results are compact JSON (no indentation), to keep model token use down.
- The remote Worker applies a per-client rate limit (a soft in-isolate brake plus an optional
  Cloudflare binding) and caps request bodies at 64 KiB; see `workers/mcp/README.md`. The local
  stdio server makes no network calls and has no account or rate limit.
- `/health` reports `degraded` when a cached `resources.json` no longer matches the manifest's
  SHA-256, as well as when the upstream copy is stale.

## Keeping them the same

`python3 -m tests.mcp_fixtures` publishes a small synthetic node with the real build into
`tests/fixtures/mcp/site/` and records the Python server's answer to a fixed list of calls in
`tests/fixtures/mcp/cases.json`, including refusals. `tests/test_mcp_contract.py` fails if the
committed fixtures are stale; `workers/mcp/test/parity.test.ts` serves the fixture site to the
Worker and requires the same answer to every call. After changing a tool, a limit or the build
output, regenerate the fixtures and run both suites.
