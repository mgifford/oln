# Baseline findings: MCP retrieval and publication

Date: 2026-12-03. Measured against `origin/main` at `caf99b8` (merge of PR 31).

This is a baseline record. It changed no retrieval behaviour. It exists so a later change to
search, graph discovery or the response contract can be compared against measurements taken
before it, and so that the documentation defects found while measuring are not lost.

## Method and its limits

Read-only audit: source, schemas, generated artifacts, tests and documentation were read; both
suites and the type check were run; `validate` and a local `build` were run; nothing was
deployed and no request was made to the public endpoint.

- The audit was first drafted against a stale checkout that was already behind `main` by 18
  commits. Every figure here was re-measured on `caf99b8`, in a separate worktree, so the
  numbers describe `main` and not a working copy.
- **Node is not on `PATH`** in this environment, and `npm test` fails because it spawns a bare
  `node`. The Worker suite and type check were run with the bundled runtime binary directly.
  This is an environment fact, not a repository defect, but the documents that say `npm test`
  do not mention the requirement.
- `site/` is git-ignored, so the published figures below come from a local `build` of
  `caf99b8`, not from the deployed site. They should match it, and that is worth spot-checking
  rather than assuming.

## Measured state

| Check | Command | Result |
|---|---|---|
| Record validation | `python3 scripts/oln.py validate` | 76 records, 0 errors, 1 warning |
| Python suite | `python3 -m unittest discover -s tests -b` | 403 tests, OK |
| Worker suite | `node --test test/*.test.ts` in `workers/mcp/` | 82 tests, 0 failures |
| Worker types | `tsc --noEmit` | clean |
| Build | `python3 scripts/oln.py build` | succeeds, sub-second |

The single validation warning is a terminology one: `knowledge/gdhf-2026-ai-commons-day-two.json`
uses "indian" in its notes, which `docs/TERMINOLOGY.md` asks writers to avoid outside an
official name. It is a warning, not an error, and it ships.

## Published snapshot

From a local build of `caf99b8`.

| Artifact | Shape | Value |
|---|---|---|
| `resources.json` | bare JSON **array**, no wrapper | 63 records |
| `sources.json` | `{schema_version, sources:[{id,url,titles,cited_by}]}` | 297 sources, 65 with titles |
| evidence items | inside records | 57, spread over 18 records |
| questions | records | 5 |
| `graph/metrics.json` | counts object | 428 nodes, 690 edges, 49 claims |
| `graph/manifest.json` | fingerprint over canonical in-memory graph JSON | `c365a9fd941aaf84…` |
| `federation.json` | `resources_sha256` = SHA-256 of the exact `resources.json` bytes | `b1584a1f02d99e3b…` |
| `search/` | **does not exist** | no search index is published |

Two consequences worth knowing before adding artifacts. The graph fingerprint is not a hash of
the published files but of compact, key-sorted JSON of the in-memory graph, so a newly generated
file is not covered by it unless it is added to the hashed object. And `resources.json` being a
bare array means there is nowhere to put collection-level metadata without a shape change.

## Retrieval baseline: what `search_records` does today

- **Matching.** A case-insensitive substring test of the *whole query string* against `id`,
  `title`, `summary`, `notes` and the joined `topics`. No tokenization, no term splitting, no
  stemming, no phrase handling, no alias expansion. `GDHF` cannot find "Global Digital Health
  Forum"; `DPG` cannot find "Digital Public Good"; `FHIR` cannot find its expansion.
- **Fields not searched.** `claims`, `evidence`, source URLs and titles, `related`, `event`. A
  record that mentions a technology only inside a claim is invisible to search.
- **Ordering.** Publication order from `resources.json`, truncated at `limit`. There is no
  relevance ranking at all, so the first ten matches are whichever records come first.
- **Response.** A bare JSON array of `{id,title,summary,topics,verification,url}`. No total, no
  cursor, no "more results exist", no echo of filters, no snapshot identifier, no explanation of
  why a record matched.
- **Cost.** A linear scan of every record on every call, in both servers, on each request.

Limits are fixed once in `schemas/mcp-tools.json` and shared by both servers: search 10 default
/ 50 max, sources 20 / 100, neighbours 20 / 100, 6 hops, 10 paths, a 10,000-partial-path work
budget, query 200 characters, result 262,144 characters.

`find_paths` raises an error when the work budget is exhausted *and* nothing was found, but
returns a short list silently when the budget is exhausted after some paths were found. A client
cannot currently distinguish a complete answer from a truncated one, and that asymmetry is worth
keeping in mind when result-completeness fields are added.

## Graph baseline

- Node ids are `oln:mgifford-oln:<kind>:<parts>`; kinds are `record`, `claim`, `source`, `topic`.
  Source ids are `src-` plus ten hex characters of the normalised URL.
- Nine edge types are declared in the manifest; seven appear in published edges.
  `evidence-challenges` and `supersedes` are declared with zero published edges, so a client
  filtering for challenging evidence will always get nothing today.
- Evidence edges run source → claim (falling back to source → record), while citation edges run
  record → source. Direction is not uniform across types, which matters for any direction filter.
- `graph/suggestions.json` entries carry `status`, `score`, `reasons` and `explanation`; asserted
  edges carry only `type` and `origin`. Suggested and inferred relationships are therefore
  distinguishable in the files, though not through the tools.

## Test and accessibility baseline

- Python: 403 tests across the modules under `tests/`, covering validation, build, graph, the
  MCP contract and the shared fixtures. Worker: 82 tests covering parity, limits, caching,
  client behaviour and HTTP routes. `tsc --noEmit` is clean.
- Accessibility is asserted structurally, not measured: one `h1`, header/main/footer/nav per
  page, a focusable skip link, non-empty `alt`, `aria-current`, and a rule against scripts and
  external assets. There is **no** axe, Playwright, pa11y or HTML-validation dependency, script
  or CI job in the repository, and no keyboard, screen-reader, forced-colours or manual-test
  procedure is recorded. A structural pass is not a conformance claim.

## Documentation defects verified on `caf99b8`

1. `docs/STATUS.md` still says "working tree on `main` at `037e401`". `main` is `caf99b8`; the
   stated commit is many merges behind.
2. Several `docs/STATUS.md` counts are stale against its own published data: sources "used (46"
   where 65 sources carry titles, evidence "used on 10 records" where 18 records carry evidence,
   "4 questions" where 5 exist, and "251 unique sources" where the catalogue holds 297.
3. `docs/STATUS.md` records an axe-core 4.14.1 run. No axe dependency, script or workflow is
   present anywhere in the repository, so the claim cannot be reproduced from this tree.
4. `docs/MCP.md` says both servers "serve the same tools, resources, limits and answers", but the
   parity test deliberately tolerates a difference: where the MCP SDK rejects argument shape
   itself, error-message equality is skipped. Parity is also asserted against recorded Python
   output, not a live comparison of the two servers.
5. `workers/mcp/README.md` cites "across 108 six-hop searches", but no committed script or
   artifact performs 108 searches; the measurement script issues one.
6. `docs/adr/0019-remote-mcp-reader.md` still has status **proposed** ("accepted once a
   deployment has been verified and the owner has reviewed it"), while `docs/MCP.md` and
   `docs/STATUS.md` describe the endpoint as deployed and verified. One of the two must move.
7. `workers/mcp/ACCEPTANCE.md` records snapshot hashes `89dbda53…` and `663c28a6…` for 59
   records. The current build is 63 records with `b1584a1f…` and `c365a9fd…`, so the worked run
   predates the present publication. It should say which snapshot it describes.

Resolved since this audit was first drafted, recorded so the history is not re-litigated: the two
ADRs that shared the number 18 are now `0018-typed-sources` and `0019-remote-mcp-reader`; the
test count in `docs/STATUS.md` now matches the suite; and the docs no longer link to files that
were untracked.

## Not measured, and not claimed here

- **Cloudflare Worker CPU time.** The only timings available are Node runs on this machine.
  Node CPU time is not Worker CPU time and must not be reported as free-tier performance.
- **Deployed endpoint behaviour.** No request was made to it. `verify.mjs` covers the deployed
  service well — health, page, initialization, tool list, graph fingerprint cross-checked
  against `/health`, a search, a record read, a refusal and a resource read — but it was not run
  as part of this audit, and its output is not committed anywhere.
- **End-to-end build duration.** Only the non-writing phases were timed (about 0.11 s for parse,
  graph and render of the then-current collection); the full build was run but not instrumented.
- **Research quality.** No recall, precision or citation-coverage baseline was established,
  because that needs a reviewed set of questions and expected evidence, which does not exist
  yet. A deterministic retrieval baseline can be measured without one; AI answer quality cannot,
  and the two should not be conflated.
