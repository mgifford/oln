# Discovery setup for another OLN node

This is the reusable checklist. It contains no node identity, domain or topic.

## 1. Describe the node in `config/node.json`

Set `id`, `name`, `description`, `about`, `base_url`, `repository`, `maintainer`, `language`
and the two licence fields. If the node has a remote MCP server, set `mcp_endpoint` only after
the deployed endpoint has passed `npm run verify`. Add:

```json
{
  "discovery": {
    "server_name": "io.github.<owner>/<server>",
    "protocol_versions": ["2024-11-05", "2025-06-18", "2025-11-25"],
    "registry": "https://registry.modelcontextprotocol.io",
    "server_card": "experimental"
  }
}
```

`server_name` uses the MCP Registry namespace form. It must contain exactly one slash. A
GitHub namespace such as `io.github.owner/server` needs GitHub namespace authentication before
publishing.

## 2. Write real topic descriptions

Add a `description` to each entry in `config/topics.json`. These are shown on topic pages and
exported in `topics.json`; they should describe what the records actually cover, not a keyword
list.

A topic can also name `related_topics`, a list of topic ids. These appear in its
Related subjects list even when the record counts alone would not put them in the top eight.
Use them for a curated entry point, not to claim that a topic is populated.

## 3. Build

```sh
python3 scripts/oln.py build
python3 scripts/check_discovery.py
python3 -m unittest discover -s tests -b
```

The build generates:

- `/records/<id>/` and `index.json` / `index.md` for every approved record
- `/records/index.json` and `/records/index.md`
- `/api/` and `/api/index.json`
- `/sitemap.xml`
- `/server.json` and `/server-card.json` when `mcp_endpoint` and `discovery.server_name` are set
- `/discovery.json`, `/mcp.json`, `/topics.json`, `/changes.json`, `/snapshot.json`
- `/llms.txt` and `/agents.md`

All of them use the same approved-public rows and the same snapshot id. Do not add a second
database or hand-maintained SEO copy.

## 4. Publish and submit

- Deploy the built site. The page URLs are canonical; the old `index.html#id` fragments remain.
- Submit `/sitemap.xml` in Search Console and Bing Webmaster Tools.
- If the site is a GitHub Pages project site under a subpath, robots.txt and a root sitemap
  belong in the origin-root repository, not here. Add the project sitemap to the root sitemap
  and set crawler groups at the origin root.
- Add repository topics and a useful description in GitHub settings. Do not treat topics as
  ranking signals; they help people browse.

## 5. MCP

- Deploy the optional Worker only if needed. Verify it with `npm run verify`, then set
  `mcp_endpoint`.
- Serve `/server.json` and `/server-card` from the Worker as well as the static site.
- Publish `server.json` to the official MCP Registry only after namespace authentication and a
  reviewed registration. Until then, say “prepared”, not “registered”.
- The Server Card is an experimental extension. Do not describe it as universally supported.
- Keep the local stdio server working: it is the no-network, no-account path.

## 6. Privacy and tests

Every representation must be generated from the approved public rows. Add a test that a
pending record and a private record do not appear in the record pages, JSON, Markdown, sitemap,
structured data, discovery manifests, `llms.txt`, `agents.md` or MCP results.

## 7. What not to do

- Do not hardcode a person, domain, endpoint or topic list in `core/` or `scripts/`.
- Do not add crawler-only hidden content, doorway pages or artificial authority signals.
- Do not publish a giant concatenated dump as the main agent interface.
- Do not claim that `llms.txt`, a Server Card or a sitemap guarantees discovery or indexing.
