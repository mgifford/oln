# MCP servers (read-only)

This node's approved public records can be read over the Model Context Protocol in two ways:

| | Local | Remote (optional) |
|---|---|---|
| Code | `scripts/oln_mcp.py` (`core/mcp_server.py`) | `workers/mcp/` |
| Transport | stdio JSON-RPC | Streamable HTTP at `/mcp` |
| Reads | the repository's records, as the build does | the files the node publishes |
| Needs | a clone and Python 3.9+, no dependencies | nothing: a URL |
| Status | in use | deployed; passed `npm run verify` on 2 December 2026 and advertised ([ADR 0019](adr/0019-remote-mcp-reader.md)) |

Both serve the same tools, resources, limits and answers. The interface is defined once in
[`schemas/mcp-tools.json`](../schemas/mcp-tools.json), and both servers are tested against the
same fixtures in `tests/fixtures/mcp/` (see [Keeping them the same](#keeping-them-the-same)).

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
`llms.txt` and `federation.json` only when `mcp_endpoint` is set in `config/node.json`, which is
done in a reviewed change after the deployed URL has passed `npm run verify`. This node's
endpoint, which passed on 2 December 2026, is `https://oln-mcp.mike-gifford.workers.dev/mcp`.

## Tools

| Tool | Arguments | Returns |
|---|---|---|
| `search_records` | `query`, optional `topic`, `limit` (10, at most 50) | id, title, summary, topics, verification, URL |
| `get_record` | `id` | the full public record |
| `list_topics` | — | topic ids with record counts |
| `list_sources` | optional `query`, `limit` (20, at most 100) | unique sources with citing records |
| `get_source` | `id` | one source and the records citing it |
| `get_manifest` | — | the federation manifest |
| `get_neighbors` | `id`, optional `limit` (20, at most 100) | adjacent records, sources, topics and claims with edge type and direction |
| `find_paths` | `start`, `end`, optional `max_hops` (4, at most 6), `limit` (3, at most 10) | simple paths, shortest first, with reverse markers |
| `find_shared_sources` | `id` | sources the record shares with other records |
| `get_graph_metrics` | — | graph counts and content fingerprint |

Every tool declares `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true` and
`openWorldHint: false` in the shared contract, so a client can tell from discovery that a call
only reads published knowledge.

## Resources

| URI | Contents |
|---|---|
| `oln://llms.txt` | what to read first |
| `oln://resources.json` | approved public records |
| `oln://sources.json` | the source catalogue |
| `oln://federation.json` | the manifest |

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
  its range is clamped; `0` or a missing value means the default.
- Search is a case-insensitive substring over title, summary, notes, id and topics. Topic ids
  are matched case-insensitively and `list_topics` reports them lower-cased, so `HTML` and
  `html` do not split a topic. There is no semantic search and no ranking beyond the order of
  records.
- `limit` defaults to 10 for search and 20 for sources; there is no cursor pagination. Read
  `oln://sources.json` for the whole catalogue.
- Path search stops after 10,000 queued partial paths; if it finds nothing before then, it
  says so (`-32602`) rather than returning an empty list that looks like "no path".
- `get_record`, `get_neighbors` and `get_source` refuse an unknown id (`-32602`).
  `find_paths` returns `[]` for an unknown start or end, and `find_shared_sources` returns `[]`
  for an unknown record: they treat it as "no path" or "no shared source", not as an invalid
  argument.
- A result over 262,144 characters is refused (`-32603`) rather than truncated.
- Results are compact JSON (no indentation), to keep model token use down.
- `/health` reports `degraded` when a cached `resources.json` no longer matches the manifest's
  SHA-256, as well as when the upstream copy is stale.

## Keeping them the same

`python3 -m tests.mcp_fixtures` publishes a small synthetic node with the real build into
`tests/fixtures/mcp/site/` and records the Python server's answer to a fixed list of calls in
`tests/fixtures/mcp/cases.json`, including refusals. `tests/test_mcp_contract.py` fails if the
committed fixtures are stale; `workers/mcp/test/parity.test.ts` serves the fixture site to the
Worker and requires the same answer to every call. After changing a tool, a limit or the build
output, regenerate the fixtures and run both suites.
