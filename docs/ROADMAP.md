# Roadmap

Dated 2026-12-05. This is a working order, not a promise. It changes only with a commit, and
the counts in it are measurements, not targets — run `python3 scripts/oln.py doctor` for current
figures.

Two documents govern it: [ADR 0023](adr/0023-review-queue-before-capability.md), which makes the
review queue the gate for publication, and [ADR 0024](adr/0024-evidence-centred-retrieval.md),
which sequences the evidence-centred retrieval work.

## Where the node is

| | |
|---|---|
| Records | 145 — 87 approved public, 58 pending |
| Staged updates | 7 pending, 34 applied |
| Validation | 0 errors, 1 accepted warning |
| Graph | 737 nodes, 1,323 edges, 37 suggestions, 165 claims, 91 public+approved evidence |
| Published | `/claims.json` (165 claims) with `#claim-…` anchors on record pages |
| Tests | 508 |

The public library is reviewed, but thin where it matters: **no approved evidence has
`stance: challenges`**, and 101 approved claims are shown without their public approved
evidence because that evidence is still pending.

## Track A — the publication gate

The queue is the constraint on what a reader sees. Every step needs a person to read a source.

| | Step | State |
|---|---|---|
| A1 | Decide the seven staged updates | worksheet ready in `docs/review/block-1-staged-updates-2026-12-05.md` |
| A2 | Terminology block, 13 records | not started; unblocks the held `fhir-openehr-shared-vocabulary` update |
| A3 | GovStack block, 31 records | not started; needs named deferrals for what will not be decided |
| A4 | GDHF/health (7) and the remainder (7) | not started; poster-derived records need the maintainer |
| A5 | Refresh counts, close issue #45 | after A1–A4 |

## Track B — evidence-centred retrieval (ADR 0024)

| | Step | State |
|---|---|---|
| B1 | `search_claims` and `get_claim_evidence`: contract, Python, TypeScript, fixtures | not started |
| B2 | `get_research_bundle`, with snapshot-pin detection | after B1 |
| B3 | Accessible learning views: claims with and without evidence, disagreements, questions, experiments, lessons | after B1 |
| B4 | Clinical-authoring demonstrator: the question, its methodology, then the experiment | after B3 |
| B5 | Retrieval quality report: 13 representative tasks, calls and response size | after B1–B4 |

## Track C — first-amendment leftovers

| | Step | State |
|---|---|---|
| C1 | `verify.mjs` identifies the server and fails early on a mismatch | done |
| C2 | Snapshot diagnostics; document `resources_verified` null/false/true | done |
| C3 | Source and citation role assessment; uncommon-connection hypotheses | done |
| C4 | Retrieval-efficiency measurement against the 185-call exploration baseline | in progress: byte accounting and the lean mode measured (67 → 27 calls); the seven-task run and the bundle estimate remain |

## Track E — human-first search and appearance

A specification received 2026-12-07: a prominent search form on the homepage and in the shared
navigation, a `search.html` page with URL parameters, dependency-free client-side search over
`resources.json`, and a System/Light/Dark appearance control on every page, to WCAG 2.2 AA.

It is a capability block, not a record change, so ADR 0023's amendment permits it. It touches
ADR 0002 (no-JS-first site), so it starts with an amendment to that ADR rather than a new one.

Sequenced after C4. The ADR 0002 amendment is written; the implementation has not started.

| | Step | State |
|---|---|---|
| E1 | ADR 0002 amendment and this plan | done |
| E2 | Homepage becomes a compact overview; `/records/` becomes the full static index; Search in the shared navigation | not started |
| E3 | `search.html`: GET form, URL parameters, client-side search over `resources.json`, deterministic ranking, excerpts with `mark` | not started |
| E4 | Appearance control on every page: System / Light / Dark, early application, no flash | not started |
| E5 | Tests: Python build and structure, deterministic JS search, no-JS fallback, theme persistence, forced colours, reflow | not started |
| E6 | Measurements (homepage size, search payload, init and query time, requests) and documentation | not started |

## Track D — owner and release (not for an agent)

Keyboard and screen-reader pass; MCP Registry publication; origin-root `robots.txt` and sitemap;
GitHub repository topics; the 660 KB homepage decision; merge or close the draft review PR #75.

## Deliberately not on the roadmap

- **A graph database, vector store, embedding service or model in retrieval.** ADR 0024 records
  why. Static files answer the current questions.
- **Adding evidence with `stance: challenges`.** That is research and review, not a capability.
  It is the largest gap in the public library and no tool fixes it.
- **Filling the queue with new records.** A growing pending queue is an editorial choice, not
  progress.

## Order

A1, B1, A2 in that order unless the owner says otherwise. C is small and can ride along with
any of them. D is the owner's.
