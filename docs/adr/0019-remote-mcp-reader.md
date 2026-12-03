# 19. An optional remote MCP server reads the published files; it is not part of the node

Date: 2026-12-02
Status: proposed (deployment verified at `https://oln-mcp.mike-gifford.workers.dev/mcp` on
2026-12-03; owner review pending)

## Context

The node's MCP server (`scripts/oln_mcp.py`, which has no ADR of its own) runs over stdio
in a clone. An AI client that cannot clone the repository or run Python cannot use it, even
though everything it serves is already public as static files at the site root.

The owner asked for a public, read-only, remote MCP endpoint without changing the static
GitHub Pages architecture, with Cloudflare Workers (free tier) as the first host.

Principles touched: 7 (open and portable: no hosting provider in the data model, no build
that needs a network), 9 (proportionate resources: no always-on service without a named
consumer), 5 (evidence-informed: approval is not verification), and 4 (selective sharing).

## Decision

- **The remote server is a reader of the published site, not part of the node.** It lives in
  `workers/mcp/`, is deployed separately, and reads only fixed files under one configured base
  URL: `federation.json`, `resources.json`, `sources.json`, `llms.txt` and
  `graph/{manifest,nodes,edges,metrics}.json`. The build, the review gate and the site do not
  depend on it. Deleting it changes nothing about the node.
- **One interface, two transports.** Tool names, descriptions, input schemas and limits live in
  `schemas/mcp-tools.json`. The Python stdio server and the TypeScript Worker both load it.
  `tests/mcp_fixtures.py` publishes a synthetic node with the real build and records the
  Python server's answers; the Worker's tests replay every recorded call and must give the
  same answer. A change to either server that is not reflected in the other fails a test.
- **Stateless and bounded.** The official MCP SDK (v2 low-level `Server`) behind Cloudflare's
  stateless `createMcpHandler`, Streamable HTTP at `/mcp`. No session, database, Durable Object,
  KV, AI binding or model inference. Files are cached in the isolate and revalidated with
  ETag or Last-Modified; a record lookup never loads the graph. Search, neighbour, hop, path and
  result-size limits are shared with the local server, and path search has a fixed work budget
  (10,000 queued partial paths) measured to stay well inside the free tier's 10 ms CPU limit.
- **Public only, twice.** The published files contain only approved public records. The Worker
  also drops any record whose `review_status` is not `approved`, in case it is pointed at a
  build that includes one.
- **Advertised only after verification.** `config/node.json` gains an optional `mcp_endpoint`
  (https only). When set, `llms.txt` and `federation.json` advertise it; when absent, nothing is
  advertised. It is set by a reviewed change after `npm run verify` has passed against the
  deployed URL, never by the deployment itself.
- **Cloudflare is optional.** The app uses only web-standard `Request`/`Response`; the Worker
  entry is a ten-line adapter. Another node can deploy the same code to its own account with its
  own `OLN_BASE_URL`, or run it on any platform that serves fetch handlers.

## Consequences

- Independent clients can query this node with one URL and no install.
- The local and remote servers cannot silently drift: the shared contract and fixtures make a
  difference a failing test.
- The Python server gained the shared bounds: search is capped at 50 results, list_sources at
  100, neighbours at 100, a work budget on path search, a 256 KiB result cap, typed argument
  checking, and `-32602` for an unknown tool (as the MCP specification asks).
- The remote server can lag the site by up to its cache TTL (5 minutes) and serves a stale copy
  for up to an hour if the site is unreachable; `/health` reports both.

## Limits and open questions for review

- Rate limiting follows WCAG_by_Role's server: Cloudflare's Rate Limiting binding, about 120
  requests a minute per client and per Cloudflare location, so approximate rather than a global
  quota. Unlike that server, a failing binding falls back to a per-isolate counter instead of
  refusing every request.
- `/mcp` accepts browser Origins only from localhost and its own hostname by default.
  Non-browser MCP clients send no Origin and are unaffected. A custom domain is added with
  `MCP_ALLOWED_HOSTS`, the same setting WCAG_by_Role uses.
- WCAG_by_Role bundles its dataset at deploy time; this server reads the published site at
  request time so that new approved records appear without a redeploy. The cost is a cache
  window and a dependency on the site being reachable, which `/health` reports.
- The bundle is about 720 KiB because the SDK ships schema validation; acceptable on the free
  plan (64 MiB limit) but not small.
- Whether the remote endpoint should be listed in `federation.json` for peers, or only in
  `llms.txt` for AI clients, is left to the owner.
