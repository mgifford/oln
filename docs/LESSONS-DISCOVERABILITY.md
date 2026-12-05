# Lessons from making OLN discoverable

Written 2026-12-05, after the first discoverability pass. These are working notes, not a
claim that the problem is solved.

## What improved discovery

1. **Stable record URLs did more than any metadata.** An agent can cite
   `/records/<id>/`; it cannot cite a fragment of a 660 KB page as a stable source. The record
   page, JSON and Markdown are generated from the same row, so they cannot disagree.
2. **A citable URL in the MCP result matters more than a longer tool description.** The first
   version returned `url: index.html#id`; the fixed version returns the canonical record page
   and a citation object. That is what makes an MCP answer usable outside an MCP client.
3. **Natural-language search was the biggest functional failure.** A literal substring search
   for `openEHR FHIR` returned zero results, even though the node had the answer. Tokenising,
   removing stopwords, tolerating plurals and ranking fields fixed the primary question.
4. **One source for metadata is the only way to keep it accurate.** `server.json`, the Server
   Card, `discovery.json`, `mcp.json`, `llms.txt`, the sitemap and JSON-LD all derive from
   `config/node.json`, the public rows, the MCP contract and `VERSION`.
5. **Answer-engine work is mostly editorial structure.** Claims, evidence, limitations,
   verification state, source positions and dates were already in the records. The useful work
   was making them visible on one page and in JSON-LD, not adding new prose.
6. **The existing privacy gate transferred directly.** Because every representation is built
   from the approved-public rows, the new surfaces did not need a second publication path.

## What did not work, or is not proven

1. **`llms.txt` is not a discovery mechanism on its own.** It is a useful signpost for clients
   that already choose to read it. It did not need to be long, and a giant concatenated dump
   would have been worse.
2. **A Server Card is experimental.** Implementing it is cheap; assuming clients read it is
   not justified. The registry `server.json` is the more durable artifact, and registration is
   still an owner action.
3. **A project-level `robots.txt` is a trap.** GitHub Pages serves OLN under `/oln/`, but
   crawlers read robots.txt at the origin root. A file at `/oln/robots.txt` would look
   effective and be ignored. The root Pages repository is the correct place, and that is an
   owner decision.
4. **Adding JSON-LD without validation invites drift.** The tests now parse every block and
   assert the visible page and the structured data agree on the record identity and URL.
5. **The homepage is still a performance and duplication problem.** Keeping all 85 full cards
   preserves fragment links, but it is 660 KB and duplicates the record pages. The next
   improvement is compact cards, which changes the reading experience and needs a decision.
6. **An LLM benchmark is not the same as a retrieval benchmark.** The deterministic benchmark
   proves that the HTML, JSON and MCP surfaces work. It does not prove that a particular model
   will find them without a URL. Those conditions are reported as not run, not guessed.

## Process lessons

- Measure the live surface before changing it. The baseline found no canonical, no JSON-LD, no
  sitemap, no record pages, and an MCP search that failed the primary question.
- Do not add a new publication path for SEO. Generate from the approved rows.
- Test the deployed artifact shape, not only the render function: canonical link, sitemap URL,
  JSON-LD parse, record JSON, MCP protocol round trip.
- Keep experimental standards clearly labelled. “Generated” is not “registered”; “server card”
  is not “accepted standard”; “sitemap” is not “indexed”.
- When a test asserts an internal fragment, decide whether the test or the link is wrong. Here
  the links were intentionally moved to record pages; the tests were updated with the feature.
