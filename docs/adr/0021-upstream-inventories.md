# 21. Upstream inventories: repository lists and MCP probes are reviewed reports

Date: 2026-12-04
Status: proposed (owner review pending)

## Context

To map GovStack, the owner asked for a machine-readable inventory of the community's public
GitHub repositories, discovered systematically rather than from a hand-kept list, and for the
advertised GovStack MCP server to be tested, with advertised capabilities kept apart from
tested ones. The same need will come back for other communities: OHS, openEHR, DHIS2 and
others publish many repositories, and more of them advertise MCP servers.

OLN already had the pattern: `skill-inventory` (2026-12-02) reads a collection on demand and
writes a committed report in `reports/skills/`, and `check-sources` detects change before any
reading happens. Neither lists an organisation's repositories or a server's tools.

Principles touched: 9 (proportionate resources: no scheduled job without a named consumer),
7 (no build that needs a network), 5 (a listing is not an assessment), 1 (independent
governance: the upstream decides what is authoritative, not OLN).

## Decision

Two on-demand commands, each writing a reviewed report. Neither runs in the build, and
neither adds a scheduled job.

**`repo-inventory`** lists the public repositories of each organisation in
`config/inventories.json` and writes `reports/repositories/<id>.json`.

- Fields are GitHub's own: name, URL, description, default branch, SPDX licence identifier
  (or none detected), archived, fork, template, created and last-push dates, homepage, topics,
  language, and the open issue and pull request count.
- `kind` comes from the node's naming rules in the config and is labelled as such. `activity`
  is a band from the last push date (recent, quiet, dormant; archived and fork override it).
  Both are filing aids. The report says, in its notes, that neither is an upstream
  classification or a maturity signal.
- Stars, watchers and contributors are not collected: popularity is not maturity, and
  contributor names are personal data.
- `--method org` (default) uses the organisation endpoint and sends the stored ETag as
  `If-None-Match`. `--method search` uses repository search with `fork:true` and records that
  search can miss unindexed repositories. `--input` replays a saved API response, so the
  command runs offline and in tests.
- The report carries a fingerprint independent of the retrieval date. An unchanged listing
  leaves the file untouched; a changed one records what changed since the previous report
  (added, removed, newly archived, pushed, licence or description changed).

**`mcp-probe URL`** initialises a Streamable HTTP MCP endpoint, records the protocol versions
it accepts and the tools, resources and prompts it lists, and writes `reports/mcp/<host>.json`.

- It never sends `tools/call`. It cannot search, ask or write upstream.
- Tool descriptions are kept as length and SHA-256, not text: they are the publisher's words
  and can carry instructions for agents. A tool not marked read-only is flagged.
- The fingerprint excludes the probe date, so an unchanged server leaves the file untouched.

## Consequences

- "What repositories does GovStack have, and what changed since the last review?" is one
  command and one diff, and the answer is reproducible from the committed report.
- The GovStack MCP server's tested surface (four tools, no resources or prompts, one tool that
  writes upstream) is recorded separately from what its documentation advertises.
- Reports are evidence a person cites in a record. They are not records, and they do not
  establish authority: GovStack's own `metadata.yml` files and records do that.

## Limits

- In the drafting session the organisation endpoint was refused by the session's GitHub proxy,
  so the committed GovStack report used `--method search`. The listing matched the search
  total (81) and reported itself complete.
- Latest release, dependencies and per-repository issue activity need one request per
  repository. They are not collected yet; the backlog says so.
- The probe tests one transport. A server that needs authentication is recorded as such and
  not explored further.

## Implementation

`core/repo_inventory.py`, `core/mcp_probe.py`, `config/inventories.json`, the
`repo-inventory` and `mcp-probe` commands, `reports/repositories/govstack.json`,
`reports/mcp/specs.govstack.global.json`, `tests/test_repo_inventory.py` and
`tests/test_mcp_probe.py`.
