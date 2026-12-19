# Roadmap

Originally dated 2026-12-05; refreshed 2026-12-11 at `main` `2e18fb6`. This is a working order,
not a promise. The counts are measurements, not targets — run `python3 scripts/oln.py doctor`,
`python3 scripts/oln.py graph stats` and the test suite for current figures.

**Historical snapshot:** this roadmap predates
[ADR 0027](adr/0027-optional-human-review.md). The review queue is no longer a milestone or
debts to clear: listing is the default and full human review is optional. Treat the queue
counts and ordering below as the 2026-12-11 record, not as an instruction to clear them.

The original frame was [ADR 0023](adr/0023-review-queue-before-capability.md) and
[ADR 0024](adr/0024-evidence-centred-retrieval.md); ADR 0027 supersedes the review-queue
milestone and intake cap in ADR 0023.

## Where the node is

| | |
|---|---|
| HEAD | `2e18fb6` (after PRs #133–#134), 2026-12-11 |
| Records | **172 — 142 approved public, 30 pending** |
| Needs review | **53 approved records** carry `needs_review` |
| Staged updates | **0 pending**, 51 applied in total |
| Validation | 0 errors, 2 terminology warnings |
| Graph | 1,155 nodes, 2,479 edges, 40 suggestions, 344 claims, 98 public approved evidence items |
| Evidence | 424 items; 98 approved and public; 326 pending (including 12 on the Research Archive records) |
| Published | 142 record pages, `/claims.json` with 344 claims and `#claim-…` anchors |
| Site | 199 pages; homepage 89,339 B / 21,645 B gzip; sitemap 189 URLs; 0 external assets |
| Tests | 631, passing locally on Python 3.14; CI runs 3.9 and 3.12 |
| MCP | 15 tools, local protocol `2025-06-18`; remote still serves the older 130-record contract |

The public library is larger but still uneven where it matters: **no approved evidence has
`stance: challenges`**, and 274 of the 344 claims have no linked evidence in the public graph.
The pending queue is concentrated in GDHF 2026, OCC/DPGA, health, procurement and the GovStack
framework record. `needs_review` is no longer a GovStack-only label: it covers 53 approved records.

## Track A — the publication gate

The queue is the constraint on what a reader sees. Every step needs a person to read a source.

| | Step | State |
|---|---|---|
| A1 | Decide the seven staged updates | done at the time; 51 updates have been applied in total |
| A2 | Terminology block, 13 records | done in PR #114, with the recorded licence caveat |
| A3 | GovStack block, 31 records | 30 published with `needs_review`; 12 questions remain open; `govstack-evaluation-framework` remains pending. `needs_review` now also covers 23 other approved records |
| A4 | GDHF/health and the remainder | not done: 30 records remain pending, including 7 GDHF 2026 records, OCC/DPGA/health/procurement records and the GovStack framework. The GDHF event page shows 19 approved records |
| A5 | Refresh counts, close issue #45 | counts refreshed on 2026-12-11; issue #45 remains open for human review |

The pending queue is not one editorial block. It includes the seven-record GDHF 2026 set, eight OCC
and DPGA project records, the health and procurement records added after 2026-12-08, and the
GovStack framework record. Clearing it needs source review, not a new tool.

## Track B — evidence-centred retrieval (ADR 0024)

| | Step | State |
|---|---|---|
| B1 | `search_claims` and `get_claim_evidence` | done: both tools in the shared schema, both servers and the fixtures |
| B2 | `get_research_bundle`, with snapshot-pin detection | done: one snapshot, bounded by record limit and depth; query, topic, record, empty, missing and clamped-limit cases in the shared fixtures |
| B3 | Accessible learning views | done: `/claims.html`, `/questions.html`, `/experiments.html`, `/lessons.html` and the Learning page links |
| B4 | Clinical-authoring demonstrator | draft: `/authoring.html` states the question, method, checklist, experiment and limitations; clinical and accessibility review remain (`docs/HUMAN-TODO.md` item 9) |
| B5 | Retrieval quality report, 13 tasks | done and historical: 13 calls / 322,318 bytes for bundles versus 75 calls / 924,560 bytes for search plus records; 13/13 anchors. This is coverage, not a human relevance judgement |

Track B's implementation is complete. Its evaluation has been extended in Track F; the 13-task
report remains the historical 2026-12-07 baseline.

## Track C — first-amendment leftovers

| | Step | State |
|---|---|---|
| C1 | `verify.mjs` identifies the server and fails early on a mismatch | done |
| C2 | Snapshot diagnostics; document `resources_verified` null/false/true | done |
| C3 | Source and citation role assessment; uncommon-connection hypotheses | done |
| C4 | Retrieval-efficiency measurement against the 185-call exploration baseline | done in `docs/analysis/retrieval-cost-2026-12-07.md`; no batch tool is justified |

## Track D — owner and release

Done:

- The draft review PR #75 is merged.
- The repository has topics and the origin-root `robots.txt` covers `/oln/`.
- The MCP Registry entry `io.github.mgifford/oln@0.7.0` is active.
- Automated accessibility: axe found 0 violations on 16 pages in light, dark, 320px and
  forced-colours modes on 2026-12-11; `scripts/browser_smoke.py` was ok.

Open:

- Keyboard and screen-reader pass over the theme group, search and the newer learning pages.
- Full 200/400% browser zoom and a visual forced-colours review by a person.
- **Remote MCP is behind the local tree.** The site snapshot is 130 records and the Worker has no
  `compact` bundle; the local snapshot is 142 records. Deploy the site, redeploy the Worker, run
  `npm run verify`, then refresh `config/mcp-deployed-tools.json` and the discovery files.
- Project-level `/oln/robots.txt` is still 404; the root file covers `/oln/`, so this is optional.

## Track E — human-first search and appearance

| | Step | State |
|---|---|---|
| E1 | ADR 0002 amendment and this plan | done |
| E2 | Compact homepage; `/records/` as the full static index; Search in the shared navigation | done |
| E3 | `search.html`: GET form, URL parameters, deterministic ranking, excerpts | done, with known gaps: topic/verification/sort parameters and verification state on result cards |
| E4 | Appearance control: System / Light / Dark, early application, no flash | done |
| E5 | Tests and browser checks | done for the covered pages; keyboard and screen-reader testing remains Track D |
| E6 | Measurements and documentation | the 2026-12-07 figures are historical; the homepage is now 89,339 B / 21,645 B gzip |
| E7 | Topic collections and the Discover strip | done |

## Track F — attributed learning, MCP evaluation and reciprocal collaboration

This track did not exist in the 2026-12-08 roadmap. It covers the Research Archive and MCP Dojo
work and should be read with `docs/ATTRIBUTION.md`, `docs/ATTRIBUTED-LEARNING.md`,
`docs/MCP-DOJO.md` and `docs/MCP-EVALUATION.md`.

| | Step | State |
|---|---|---|
| F1 | Research Archive review, attribution, comparison and selective import prototype | done: register, comparison, `import-research-archive`, fixture and tests. The three collaboration records are approved; their 12 evidence items remain pending |
| F2 | Claim review, evidence revalidation and report checking | done: `claim-review`, `review-packet`, `revalidate`, `check-reports`, schema fields and tests. Reviewer metadata is private by default |
| F3 | Known-answer retrieval evaluation and compact bundle | done: 11 cases, 1.000 recall, 0.886 MRR, 1.000 unsupported detection; compact context is smaller than the old full bundle |
| F4 | MCP Dojo attribution, profiles, interoperability and context measurement | done: profile parser validation, local/remote initialize at `2025-06-18`, context report and three deterministic demonstrations. MCP Dojo has no declared licence; no code was copied |
| F5 | Controlled agent tool-selection and answer-quality experiment | **not executed.** Hosted MCP Dojo is replay-only, live mode needs an Anthropic key, its agent loop is Anthropic-only and its system prompt is DKAN-specific. The design and blocker are recorded in `docs/MCP-EVALUATION.md` |
| F6 | Remote deploy and contract parity | open: the Worker serves the older 130-record snapshot and no `compact` bundle; `npm run verify` passes but does not check the new contract |
| F7 | Reciprocal contributions to MCP Dojo | prepared in `docs/UPSTREAM-MCP-DOJO.md`; nothing opened or submitted. A licence or written permission is needed before any code reuse |
| F8 | Recording adapter or exchange format | investigated but not implemented: OLN transcripts lack the user/model/context/timing events a faithful MCP Dojo log needs, and the format is unlicensed |
| F9 | Evidence approval on the collaboration records | `mcp-dojo`'s 7 evidence items approved on 2026-12-09; the Research Archive records' 12 items remain pending |

## Order

The old `A1 → B1 → A2` sequence is complete. The remaining work divides by who can do it:

1. **Human review:** clear or keep the 53 `needs_review` labels; decide the 30 pending records
   and the pending records; decide the 12 pending Research Archive evidence items and
   `govstack-evaluation-framework`; update issue #45.
2. **Owner:** deploy the site, redeploy the Worker and verify; complete the keyboard,
   screen-reader, zoom and forced-colours review; decide the MCP Dojo licence question and whether
   to run the agent experiment.
3. **Agent, only after those decisions:** if a live MCP Dojo run becomes possible, execute the
   description/retrieval experiment and record its conditions; otherwise keep the blocker
   documented. Do not add capability work just to keep the queue moving.

The publication gate is still the largest constraint, and it needs a person to read sources. The
newest evaluation work is real but does not clear it.

## Deliberately not on the roadmap

- **A graph database, vector store, embedding service or model in retrieval.** ADR 0024 records
  why. Static files answer the current questions.
- **Adding evidence with `stance: challenges`.** That is research and review, not a capability.
  It is the largest gap in the public library.
- **Filling the queue with new records.** A growing pending queue is an editorial choice, not
  progress.
- **An MCP inspector, replay application, chatbot or agent orchestrator in OLN.** MCP Dojo is the
  external instrument; OLN remains a read-only knowledge server.
- **Ingesting raw conversations into `knowledge/`.** Recordings need provenance and a separate
  publication review, not a new knowledge type.
