# Roadmap

Originally dated 2026-12-05; refreshed 2026-12-08. This is a working order, not a promise. It
changes only with a commit, and the counts in it are measurements, not targets — run
`python3 scripts/oln.py doctor` and `python3 scripts/oln.py graph stats` for current figures.

Two documents govern it: [ADR 0023](adr/0023-review-queue-before-capability.md), which makes the
review queue the gate for publication, and [ADR 0024](adr/0024-evidence-centred-retrieval.md),
which sequences the evidence-centred retrieval work.

## Where the node is

| | |
|---|---|
| Records | 146 — 130 approved public, 16 pending (1 GovStack practice, 9 GDHF, 6 other) |
| Staged updates | 0 (44 applied in total) |
| Validation | 0 errors, 1 accepted warning |
| Graph | 850 nodes, 1,638 edges, 40 suggestions, 208 claims, 91 public+approved evidence |
| Published | `/claims.json` (208 claims) with `#claim-…` anchors on record pages |
| Site | 187 pages; homepage 84,107 B / 20,548 B gzip; 3,065 B inline JS; 0 external assets |
| Tests | 547 (528 on `main` at the close-out, plus search, research-bundle, learning-view, authoring, retrieval-quality, about-page, accessibility and collaboration tests) |

The public library is reviewed, but thin where it matters: **no approved evidence has
`stance: challenges`**, and 250 of the 314 claims have no linked evidence in the public graph.
The pending queue is now concentrated: GovStack (31), GDHF (9) and six other records.

## Track A — the publication gate

The queue is the constraint on what a reader sees. Every step needs a person to read a source.

| | Step | State |
|---|---|---|
| A1 | Decide the seven staged updates | done: the queue is empty; 44 updates have been applied in total |
| A2 | Terminology block, 13 records | done: approved in pull request 114, with the recorded licence caveat |
| A3 | GovStack block, 31 records | 30 published with `needs_review` on 2026-12-08 (16 candidates + 14 revised); `govstack-evaluation-framework` remains pending as an OLN practice; the 12 questions remain open |
| A4 | GDHF/health and the remainder | mostly done: 9 GDHF and 6 other records remain pending; the GDHF event page shows 19 approved records |
| A5 | Refresh counts, close issue #45 | counts refreshed; issue #45 was updated on 2026-12-08 to 16 pending and 0 staged, and remains open for human review |

The six non-GovStack, non-GDHF pending records are `dual-licensing`, `health-international-patient-summary`,
`health-kill-the-clipboard`, `language-data-clear-global-common-voice`, `obo-foundry` and
`upstream-community-mapping`.

## Track B — evidence-centred retrieval (ADR 0024)

| | Step | State |
|---|---|---|
| B1 | `search_claims` and `get_claim_evidence`: contract, Python, TypeScript, fixtures | done: both tools are in the shared schema and both servers; the deployed Worker lists all 15 tools after the 2026-12-08 deploy |
| B2 | `get_research_bundle`, with snapshot-pin detection | done: assembled from one snapshot, bounded by record limit and depth; query, topic, record, empty, missing and clamped-limit cases are in the shared fixtures; the deployed Worker lists the tool after the 2026-12-08 deploy |
| B3 | Accessible learning views: claims with and without evidence, disagreements, questions, experiments, lessons | done: `/claims.html` separates claims with and without public evidence, `/questions.html` groups by status and shows sources, possible next steps, related records and open collaboration, `/experiments.html` shows expected/observed/result/limitations, `/lessons.html` lists lessons, and the Learning page links all four plus disagreements |
| B4 | Clinical-authoring demonstrator: the question, its methodology, then the experiment | done as a draft demonstrator: `/authoring.html` states the question, method, checklist, experiment and limitations; it adds no evidence or claims and needs clinical and accessibility review before it can become a finding; see `docs/HUMAN-TODO.md` item 9 |
| B5 | Retrieval quality report: 13 representative tasks, calls and response size | done: 13 tasks; the bundle took 13 calls / 322,318 bytes versus 75 calls / 924,560 bytes for search plus records; 13/13 expected anchors were found in both paths. `reports/retrieval-quality-2026-12-07.json` and `docs/analysis/retrieval-quality-2026-12-07.md` record it. This is coverage, not a human relevance judgement |

## Track C — first-amendment leftovers

| | Step | State |
|---|---|---|
| C1 | `verify.mjs` identifies the server and fails early on a mismatch | done |
| C2 | Snapshot diagnostics; document `resources_verified` null/false/true | done |
| C3 | Source and citation role assessment; uncommon-connection hypotheses | done |
| C4 | Retrieval-efficiency measurement against the 185-call exploration baseline | done: the post-deploy run and the decision are in `docs/analysis/retrieval-cost-2026-12-07.md`; lean mode took the first task from 67 to 27 calls and the seven-task set from 181 to 63; no batch tool is justified |

## Track D — owner and release (not for an agent)

Done:

- The draft review pull request #75 is merged.
- The 660 KB homepage decision is resolved: the homepage is 66,259 B.
- The GitHub repository has topics: accessibility, digital-health, interoperability, knowledge-graph, mcp, open-learning-network and open-source.
- The origin-root `robots.txt` allows `/oln/`, and the root sitemap includes `https://mgifford.github.io/oln/sitemap.xml`.

Open:

- Keyboard and screen-reader pass over the theme group and search; a full 200/400% browser zoom and a visual forced-colours review have not been done. The automated axe scan of the new pages is done in light, dark and forced-colours modes (0 violations on 16 pages in light, dark and forced colours at 1280px and light at 320px, 2026-12-08); keyboard and screen-reader checks remain.
- MCP Registry publication: `io.github.mgifford/oln@0.7.0` is active (published 2026-12-08).
- The Worker redeploy and MCP Registry publication are done (2026-12-08); `config/mcp-deployed-tools.json` now records 15 tools.
- Project-level `/oln/robots.txt` is still 404; the root `robots.txt` covers `/oln/`, so this is optional.

## Track E — human-first search and appearance

| | Step | State |
|---|---|---|
| E1 | ADR 0002 amendment and this plan | done |
| E2 | Homepage becomes a compact overview; `/records/` becomes the full static index; Search in the shared navigation | done |
| E3 | `search.html`: GET form, URL parameters, client-side search over `resources.json`, deterministic ranking, excerpts with `mark` | done, with known gaps: topic/verification/sort parameters, and verification state on result cards |
| E4 | Appearance control on every page: System / Light / Dark, early application, no flash | done |
| E5 | Tests: Python build and structure, deterministic JS search, no-JS fallback, theme persistence, forced colours, reflow | done: `scripts/browser_smoke.py` covers search and Back, the theme buttons, 320px reflow, 200% text and forced colours; keyboard and screen-reader testing remains Track D |
| E6 | Measurements (homepage size, search payload, init and query time, requests) and documentation | done: homepage 84,107 B / 20,548 B gzip, `resources.json` 710,083 B, local search to results 10 ms, 0 external assets; `docs/analysis/browser-smoke-2026-12-07.md` records the run |
| E7 | The handover's "Stage E": topic collections and the discovery strip | done: the homepage has a Discover strip including Events, described topic cards, and topic pages now add related subjects and open questions |

## Order

The old `A1 → B1 → A2` sequence is complete. The remaining work divides by who can do it:

1. **Human review:** clear or keep the 30 GovStack `needs_review` labels and decide `govstack-evaluation-framework`, then the 15 non-GovStack pending records and A5/issue #45.
2. **Agent capability work:** B4 and B5 are done. B4 is a draft demonstrator awaiting clinical and accessibility review; B5 is a deterministic 13-task coverage report, not a human relevance judgement. B3 is done: the Learning page now links claims, questions, experiments, lessons and disagreements. B2 is done: `get_research_bundle` is in the shared schema and both servers, with snapshot-mismatch refusal and fixtures. E5/E6 and E7 are done: `scripts/browser_smoke.py` covers the runtime, reflow, text-resize and forced-colours checks, and the measurements are recorded.
3. **Owner:** Track D's keyboard/screen-reader pass and full zoom/forced-colours review. The 15-tool Worker redeploy and MCP Registry publication are done.

That order follows the 2026-12-07 handover, which put Stage E and Track D first. A3 remains the
largest publication gate, but it needs a person to read the sources; no agent work can clear it.

## Deliberately not on the roadmap

- **A graph database, vector store, embedding service or model in retrieval.** ADR 0024 records
  why. Static files answer the current questions.
- **Adding evidence with `stance: challenges`.** That is research and review, not a capability.
  It is the largest gap in the public library and no tool fixes it.
- **Filling the queue with new records.** A growing pending queue is an editorial choice, not
  progress.
