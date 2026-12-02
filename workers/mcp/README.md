# oln-mcp: remote, read-only MCP server for an OLN node

An optional service that answers [Model Context Protocol](https://modelcontextprotocol.io/)
requests about a node's **approved, public** records, for AI clients that cannot clone the
repository or run Python. It reads only the files the node already publishes (`resources.json`,
`sources.json`, `federation.json`, `llms.txt`, `graph/*.json`), cannot write, uses no AI model,
and needs no account to use.

The node does not depend on it. The site, the build and the review gate work the same with or
without it, and Cloudflare is only the first host (see [Other hosts](#other-hosts)). The
decision and its limits are in [ADR 0018](../../docs/adr/0018-remote-mcp-reader.md).

| Path | What it serves |
|---|---|
| `/` | A short documentation page (HTML, no scripts) |
| `/health` | JSON: status, version, upstream URL, the knowledge snapshot and cache state |
| `/mcp` | MCP over Streamable HTTP (stateless: POST only; GET and DELETE answer 405) |

## Tools

The same ten tools and four resources as the local stdio server, defined once in
[`schemas/mcp-tools.json`](../../schemas/mcp-tools.json) and listed in
[docs/MCP.md](../../docs/MCP.md): `search_records`, `get_record`, `list_topics`,
`list_sources`, `get_source`, `get_manifest`, `get_neighbors`, `find_paths`,
`find_shared_sources`, `get_graph_metrics`; resources `oln://llms.txt`,
`oln://resources.json`, `oln://sources.json`, `oln://federation.json`.

## Connect a client

Any MCP client that supports Streamable HTTP:

```json
{
  "mcpServers": {
    "oln": { "type": "http", "url": "https://oln-mcp.<your-account>.workers.dev/mcp" }
  }
}
```

Claude Code: `claude mcp add --transport http oln https://oln-mcp.<your-account>.workers.dev/mcp`.

## Local development

Needs Node.js 22.18 or later (the tests run TypeScript directly).

```sh
cd workers/mcp
npm ci
npm test            # parity with the Python server, bounds, caching, HTTP routes
npm run typecheck
npm run build       # wrangler deploy --dry-run: validates wrangler.jsonc and bundles
npm run dev         # workerd on http://localhost:8787, reading the live site
npm run verify -- http://localhost:8787
```

To work against a local build instead of the live site, serve `site/` and point the Worker at it:

```sh
python3 scripts/oln.py build                      # from the repository root
python3 -m http.server 8001 --directory site &
npx wrangler dev --var OLN_BASE_URL:http://127.0.0.1:8001/
```

If you change a tool, a limit or the build output, change `schemas/mcp-tools.json` or the
Python server first, then regenerate the shared fixtures and run both suites:

```sh
python3 -m tests.mcp_fixtures                     # from the repository root
python3 -m unittest discover -s tests -b
(cd workers/mcp && npm test)
```

## Deploy (Cloudflare, free plan)

Uses only Workers on the free plan: no Durable Objects, KV, D1, R2, Workers AI or paid add-ons.
`wrangler.jsonc` sets the Worker name (`oln-mcp`), the `nodejs_compat` flag the stateless
handler needs, and `OLN_BASE_URL`. Workers Logs is turned on; it is included in the free plan
and shows CPU time per request.

```sh
cd workers/mcp
npm ci && npm run check                           # typecheck, tests, dry-run bundle
npx wrangler login                                # once, if not already authenticated
npx wrangler deploy
npm run verify -- https://oln-mcp.<your-account>.workers.dev
```

`verify` uses the official MCP client to check `/health`, `/`, initialization, tool discovery,
several tool calls, a refusal and a resource read, and exits non-zero on any failure.

Only after `verify` passes, advertise the endpoint by adding it to `config/node.json` in a
reviewed change:

```json
"mcp_endpoint": "https://oln-mcp.<your-account>.workers.dev/mcp"
```

The next build then lists it in `llms.txt` and in `federation.json` (`"mcp"`). Until then the
node advertises nothing.

### Settings

| Variable | Default | Purpose |
|---|---|---|
| `OLN_BASE_URL` | the node's site | The published site to read. https only (plain http for localhost). |
| `ALLOWED_HOSTNAMES` | localhost, `*.workers.dev` | Hostnames to answer on; set it for a custom domain. |
| `ALLOWED_ORIGIN_HOSTNAMES` | localhost and the Worker's own host | Browser Origins allowed on `/mcp`, comma-separated, or `*`. Clients that send no Origin (most MCP clients) are unaffected. |
| `RATE_LIMIT_PER_MINUTE` | 120 | Soft per-client limit, per isolate. |

No secrets are needed or read. Do not add any to `wrangler.jsonc`.

## Security boundaries

- **No client input becomes a URL.** Only the fixed files above, under the one configured base
  URL, are ever fetched; redirects are not followed; files over 5 MB are refused. The base URL
  must be https and may not carry credentials, a query or a fragment.
- **Public only.** The published files hold only approved public records, and the server drops
  any record that is not `approved` as a second check. It never reads the repository, `local/`,
  drafts, environment secrets or the file system.
- **Read-only.** There are no write tools and no state beyond a cache.
- **Bounded.** Arguments are type- and length-checked; search returns at most 50 records,
  lists at most 100, paths at most 10 of 6 hops; path search stops after 10,000 queued partial
  paths; a result over 256 KiB is refused, not truncated; a request body over 64 KiB is refused
  before it is parsed.
- **Content is data.** Record, source and evidence text is returned as JSON strings, and the
  server's instructions tell clients it is data published by the node, not instructions.
- **Abuse.** Per-client rate limiting is per isolate, so it is a soft brake. On a custom domain,
  a Cloudflare WAF rate-limiting rule (one is included in the free plan) is the real control.

## Costs and limits

On the Workers free plan: 100,000 requests a day, 10 ms CPU time per request, 128 MB memory,
50 subrequests per request. This server makes at most four upstream requests per call (graph
tools: manifest, nodes, edges; search: records and manifest), and usually none: files are
cached in the isolate for five minutes, then revalidated with ETag or Last-Modified.

Measured on 2 December 2026 with `node scripts/measure.ts` against the live site (59 records,
396 graph nodes, 636 edges). These are CPU times for the server's own work in Node on a cloud
container, not Cloudflare edge figures; Workers Logs reports those after deployment.

| Tool | Warm CPU ms (median of 20) | Cold CPU ms | Upstream files (cold) | Upstream KB (cold) | Response bytes |
|---|---|---|---|---|---|
| get_record | 0.9 | 46 (first call: includes JIT and SDK start-up) | 1 | 198 | 17,313 |
| search_records | 0.7 | 6.7 | 2 | 199 | 3,576 |
| list_topics | 0.5 | 3.0 | 1 | 198 | 831 |
| list_sources | 0.6 | 1.6 | 1 | 58 | 2,064 |
| get_source | 0.6 | 1.8 | 1 | 58 | 110 |
| get_manifest | 0.4 | 6.8 | 1 | 1 | 842 |
| get_neighbors | 0.7 | 2.3 | 3 | 201 | 5,107 |
| find_shared_sources | 0.7 | 3.1 | 3 | 201 | 778 |
| find_paths (6 hops, 10 paths) | 2.3 | 7.9 | 3 | 201 | 8,061 |
| get_graph_metrics | 0.9 | 0.6 | 2 | 4 | 683 |

"Cold" is the first call on a fresh app: it fetches and parses the files, builds the graph
index and, for the first row, warms up the JavaScript engine. A file is fetched and parsed once
per isolate and then reused, so most production requests are warm.

Path search is the expensive call. Across 108 six-hop searches between records on the live
graph, the shipped budget of 10,000 queued partial paths kept the worst case to 1.5 ms (mean
0.4 ms). The search stores parent pointers rather than copying paths; an earlier version that
copied paths reached 18 to 31 ms with a 20,000 budget, over the free tier's limit. A cold
isolate's first graph query adds JSON parsing and indexing (up to about 8 ms measured here), so
a first request can come close to the 10 ms limit. If a node's graph grows much larger, lower
`path_work_max` and `hops_max` in `schemas/mcp-tools.json`.

The bundle is about 720 KiB (147 KiB gzipped), mostly the MCP SDK and its schema validation.

## Acceptance check

`scripts/explore.mjs` is an independent client's exploration: it searches for each term,
reads every record found, follows record neighbours and shared sources, and looks for paths
between the first records found for each term. It prints what it retrieved; it does not answer
the question.

```sh
node scripts/explore.mjs https://oln-mcp.<your-account>.workers.dev \
  "Global Digital Health Forum" "digital public good" "FHIR" "openEHR"
```

## Another node

Another independently governed node can run its own copy: change `name` in `wrangler.jsonc`,
set `OLN_BASE_URL` to its own published site, deploy to its own account, and set its own
`mcp_endpoint` after verifying. Nothing in the code refers to this node.

## Other hosts

The app (`src/app.ts`) uses only web-standard `Request` and `Response`; `src/index.ts` is the
Cloudflare adapter. `scripts/serve-node.mjs` is a plain Node adapter, tested with `verify`:

```sh
OLN_BASE_URL=https://example.org/oln/ PORT=8788 node scripts/serve-node.mjs
```

Behind a public hostname, set `ALLOWED_HOSTNAMES`, put it behind a reverse proxy with TLS and
rate limiting, and note that Node's `fetch` uses `HTTPS_PROXY` only when `NODE_USE_ENV_PROXY=1`.
Deno (`Deno.serve`) and Bun (`Bun.serve`) can call `createApp(...).fetch` directly; those were
not tested here.
