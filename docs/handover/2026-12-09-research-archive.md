# Handover — 2026-12-09

## Session outcome

OLN reviewed Dan Goodwin's Research Archive Template, recorded the attribution, adapted five
practices, extended the evidence and review model, measured retrieval before and after, built a
selective import prototype and wrote the unpublished note for Dan. Existing capabilities were not
duplicated: claims, evidence, verification separation, claim permalinks, federation, the research
bundle and local/remote MCP parity were retained.

No commit, push, merge, deploy or upstream action was made. The work is in the working tree on
top of `154393137eed4ae8f96eb2f754f55bef9a4433c7`. After the work was prepared, the owner approved
the three new records for publication on 2026-12-09; their 12 evidence items remain pending and a
person must decide whether to approve the evidence.

## Revisions reviewed

| Repository | Revision | Date | Licence |
|---|---|---|---|
| mgifford/oln | `154393137eed4ae8f96eb2f754f55bef9a4433c7` plus the working tree | 2026-12-09 | AGPL-3.0-only software, CC-BY-SA-4.0 content |
| dcgoodwin2112/research-archive-template | `540083ad27bf6714876650100b4e146f596f823e` | 2026-12-08 | MIT, Copyright (c) 2026 Dan Goodwin |

## Current state

| Item | State |
|---|---|
| Records | 151: 133 approved public (including the 3 collaboration records), 18 pending, 0 staged updates |
| Validation | 0 errors, 1 known terminology warning (`gdhf-2026-ai-commons-day-two`) |
| Tests | 618 passing locally (Python 3.14); was 557 |
| Remote MCP tests | 108 passing in `workers/mcp` with `npm test`; typecheck clean |
| Retrieval evaluation | 11 cases; baseline 0.727 recall / 0.500 unsupported detection → 1.000 / 1.000 |
| Site | built; 190 HTML pages, 133 canonical record pages, sitemap 180 URLs; the collaboration records and their relationship are public |
| MCP | 15 tools; local server updated. The deployed Worker still has the 2026-12-08 contract and needs redeploy/verify |
| Attribution | `config/attribution.json`, `docs/ATTRIBUTION.md`, `THIRD-PARTY-NOTICES.md` |

## What was added

### Attribution and the practice

- `config/attribution.json`: machine-readable register, upstream pin, MIT licence, categories
  (`idea`, `methodology-adapted`, `code-adapted`, `code-reused`, `independent`, `reciprocal`),
  affected OLN files and potential upstream contributions.
- `docs/ATTRIBUTION.md`: policy, verification of the licence, what the register does not mean.
- `THIRD-PARTY-NOTICES.md`: full MIT notice.
- `docs/ATTRIBUTED-LEARNING.md`: the eight-step cycle as a Mermaid diagram with `accTitle`,
  `accDescr` and a text equivalent; how to use existing records; guardrails.
- ADR 0025 (attributed learning) and ADR 0026 (claim review and evidence revalidation).
- `docs/analysis/research-archive-comparison-2026-12-09.md`: capability comparison, ADRs reviewed,
  what was implemented, what was deliberately not.

### Evidence integrity

- `schemas/record.schema.json`: claim `review` and `review_history`; evidence `quote`, `locator`,
  `accessed`, `content_hash`, `last_checked`, `retrieval_status`, `revalidation`; record-level
  `upstream` and `research_round`.
- `core/revalidation.py` + `revalidate`: conditional requests, content hash, passage comparison,
  eight states, proportionate schedule, report only, no LLM. Private and unapproved evidence is
  excluded by default.
- `core/claim_review.py` + `claim-review` / `review-packet`: confirm, qualify, challenge or reject;
  method and independence recorded; reviewer notes private unless `visibility: public`; blind
  packet omits the record summary and earlier conclusions.
- `core/synthesis.py` + `check-reports`: citation, number, quotation, private-evidence, stale and
  challenge checks; structural only.
- `docs/REVALIDATION.md`, `docs/REVIEW-PACKETS.md`, `docs/REPORT-CHECKING.md`,
  `docs/RESEARCH-ROUNDS.md`.
- `updates.CONTENT_FIELDS` now includes `claims`, `evidence`, `verification` and
  `verification_note`, so a claim review on a published record is staged for review.

### Retrieval and context

- `scripts/retrieval_quality.py`: 11-case known-answer suite; Recall@K, Precision@K, MRR, claim
  recall, citation accuracy, unsupported detection, context size (full and compact), latency.
- `config/retrieval-eval-2026-12-09.json`; baseline and after reports.
- `config/search-synonyms.json` (11 acronym/expansion groups), published as
  `site/search-synonyms.json`; both servers apply it.
- Bundle: two-term threshold for multi-word questions, small title-match weight, enriched output
  (reviewed claims, challenging evidence, source references, verification counts, limitations,
  related projects) and `compact: true`. The compact bundle is 217,688 bytes over 11 cases,
  smaller than the old full bundle, with 1.000 recall.

### Interoperability

- `core/ra_import.py` + `import-research-archive`: explicit selection of sources, points, facts,
  questions and conflicts; pending proposals; original ids, revision, licence, quotations and
  verification wording preserved; duplicate/change detection; deterministic; read-only upstream.
- `tests/fixtures/research-archive-example/`: public example data with revision and licence.
- `docs/INTEROPERABILITY-RESEARCH-ARCHIVE.md`: validated mapping, experiment, export-format
  proposal, limits.

### Public presentation

- Three approved public records: `research-archive-template` (project), `attributed-learning`
  (practice), `attributed-learning-lesson` (lesson, `outcome: mixed`). They carry sources, claims,
  pending evidence, a proposed `complements` relation and `assisted_by` disclosure. The owner
  approved the records on 2026-12-09; the evidence is still pending and not exported.
- `docs/STATUS.md` updated; `docs/HUMAN-TODO.md` items 10–14 added (11–15 since the merge with `main` on 2026-12-11).
- The unpublished note is at `local/dan-goodwin-collaboration.md` (gitignored).

## Evaluation

| Measure | Baseline | After |
|---|---:|---:|
| Recall@5 | 0.727 | 1.000 |
| Precision@5 | 0.255 | 0.382 |
| MRR | 0.682 | 0.886 |
| Unsupported-answer detection | 0.500 | 1.000 |
| Claim recall | 1.000 | 1.000 |
| Citation accuracy | 1.000 | 1.000 |
| Full bundle bytes (11 cases) | 263,883 | 456,125 |
| Compact bundle bytes | not available | 217,688 |

The baseline was rerun from a detached worktree at `1543931` with the same suite and corpus. The
full bundle is larger because it now carries provenance; compact is smaller than the old full
bundle. The latency figures are single in-process runs and are not a performance claim.
`contradiction_retrieval` is `null`: the approved corpus still has no evidence with
`stance: challenges`. A disagreement record and a synthetic bundle test exercise the path.

## Tests executed

```sh
python3 -m unittest discover -s tests -b          # 618 tests, OK
python3 scripts/oln.py validate                   # 0 errors, 1 known warning
python3 scripts/oln.py doctor                     # 151 records: 133 approved, 18 pending
python3 -m tests.mcp_fixtures                     # regenerated fixtures
cd workers/mcp && npm run typecheck && npm test   # typecheck clean; 108 tests, OK
python3 scripts/retrieval_quality.py --suite ...  # baseline and after reports
```

The full suite includes the exported-template run. `tests/test_attribution.py` skips when an
exported blank node has no attribution register; the main node runs it. After approval the site
was rebuilt and `check_discovery.py` reported 133 record pages, 180 sitemap URLs; axe reported 0
violations on 16 pages in light, dark, 320px and forced-colours modes.

## Known limitations

- The three records are public but unverified; their 12 evidence items are pending and will not be
  exported until separately approved. The pages say the claims have no reviewed evidence yet.
- No live revalidation run was made. Revalidation is tested with a fake fetcher. There are 91
  approved public evidence items; most have no `last_checked`, so a first run is large.
- The retrieval suite has 11 reviewer-chosen cases. It is a coverage proxy, not a relevance
  judgement. The corpus has no approved challenge evidence.
- The adapter was tested only on the public example, not a third-party installation.
- Reviewer metadata defaults to private. The claim index exposes status, method, independence and
  date, but not the reviewer's name, note or limitations unless made public.
- The deployed Worker lags the contract; it has not been redeployed or verified.
- The Research Archive verification vocabulary is not translated. Imported claims are
  `unreviewed`; a person must review them.
- No upstream contact, issue or pull request was made.

## Deliberately omitted and why

- Saved source copies, the facts sheet, requirements/tracker, computed points and SQL: different
  requirements or a large dependency; OLN already has claims/evidence and no facts database.
- The archive's site generator and MCP server: OLN already has both, with local/remote parity.
- Automatic whole-archive import: violates explicit selection and review.
- A new collaboration record type or service: existing records and relations express it.
- A separate claim-review subsystem or database: the review lives on the claim; staging reuses
  the update path.
- Embeddings, a vector database or an external AI service: no unmet requirement demonstrated.
- MCP Dojo visualisation: not incorporated, as instructed; no recording was sent.

## Potential upstream contributions

Recorded as `reciprocal` in the attribution register and discussed in the note for Dan:

1. Claim-level permalinks.
2. Supporting/challenging evidence with stance and limitations.
3. Remote read-only MCP from static files, with a shared contract and parity fixtures.
4. Accessible static publishing (WCAG 2.2 AA target, themes, reduced motion, forced colours).
5. A small documented export format.
6. Typed relations between independent investigations.
7. A non-AI contribution path.

None is agreed; do not open, comment on or submit upstream without Mike's approval.

## Decisions requiring human review

1. Decide whether to approve the 12 pending evidence items on the collaboration records, so the
   quotations appear publicly. The records themselves are approved.
2. Decide whether to share `local/dan-goodwin-collaboration.md`.
3. Decide whether to run a live revalidation sweep, and how many requests the sources permit.
4. Redeploy and verify the Worker, then refresh `config/mcp-deployed-tools.json` and the discovery
   files. Do not advertise an endpoint that has not passed `npm run verify`.
5. Review the attribution register at the next upstream change; do not move a pin without reading
   the diff.

## Location of the unpublished document

`local/dan-goodwin-collaboration.md` — gitignored, never built, never deployed. It is written for
Mike to share with Dan. It states that nothing has been agreed, no upstream action was taken, and
the projects remain independently maintained.
