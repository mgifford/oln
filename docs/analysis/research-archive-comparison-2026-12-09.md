# Research Archive Template and OLN: capability comparison

Date: 2026-12-09. This comparison was made before changing OLN's architecture. Its purpose is to
avoid rebuilding what OLN already has, and to name the specific practices worth adapting.

## Revisions reviewed

| Repository | Revision | Date | Licence |
|---|---|---|---|
| [mgifford/oln](https://github.com/mgifford/oln) | `154393137eed4ae8f96eb2f754f55bef9a4433c7` | 2026-12-09 | AGPL-3.0-only (software), CC-BY-SA-4.0 (content) |
| [dcgoodwin2112/research-archive-template](https://github.com/dcgoodwin2112/research-archive-template) | `540083ad27bf6714876650100b4e146f596f823e` | 2026-12-08 | MIT |

Both working trees were read locally. The Research Archive revision is the `main` head at the time
of review; it is pinned in `config/attribution.json` and in the interoperability fixture.

## What each project is for

The Research Archive Template is a working archive for one sustained research effort. It saves
source copies, extracts key points with exact quotations, has a second reader check them, promotes
checked points to a facts sheet, and checks reports against that sheet. Its tools run locally and
produce a static site and a read-only MCP server.

OLN is a review-gated knowledge node for collective learning. It holds records with sources,
claims, evidence, questions, experiments, lessons and relationships; it publishes a static site
and a read-only MCP server, and can exchange bundles with other nodes. It does not keep source
copies or a facts sheet, and it has no runtime AI.

## Capability comparison

| Capability | Research Archive | OLN before this work | Decision |
|---|---|---|---|
| Source records | `data/sources.jsonl`, saved copy, capture hashes, verification level | `sources[]` with URL, title, position, revision, role; source catalogue | OLN has the citation model. **Do not copy** the saved-copy store. |
| Extracted points | `points` with exact quotation, kind, date, status, checker | `claims` with text; `evidence` with summary, stance, limitation | OLN has the layer. **Add** quotation, locator, access/hash fields and claim-level review. |
| Independently checked fact | `facts` sheet, verified source required, check-log row | Record `verification` plus evidence; no claim-level review | **Add** claim review with method and independence. **Do not add** a facts database. |
| Publication approval | Not the same axis as verification | `review_status` separate from `verification` (ADR 0004) | OLN is stronger. Keep it. |
| Claim-level retrieval | Point/fact ids, search and brief | `claims.json`, `search_claims`, `get_claim_evidence` (ADR 0024) | OLN already has it. **Extend** with review state, not a new index. |
| Claim permalink | Point ids in a local archive | `oln:<node>:claim:<record>:<claim>` and `#claim-` anchors | OLN already has it; a reciprocal contribution upstream. |
| Sources change | `recapture.py` keeps a dated copy and tests every quotation; stale points | `check-sources` watches tracked repositories at source level; no passage test | **Adapt** the comparison at evidence level. This is the most valuable transfer. |
| Verification vocabulary | `verified`, `secondary`, `snippet`, `unreviewed`; weak source types | `unverified`, `partially-verified`, `verified`; evidence types | **Do not translate.** Preserve upstream words in `upstream.status`; review independently. |
| Second-reader review | Extract and check must differ; `--blind` briefing; log row | No claim-level review method or blind packet | **Adapt** the practice as `review-packet` and `claim.review`. |
| Report checking | Numbers and quotations against facts; `<!-- nolint -->` | No deterministic report checker | **Adapt** the approach against claims/evidence. |
| Retrieval evaluation | `queries/eval.jsonl`, top-1/top-K, empty expectation means no hits | 13-task anchor benchmark; no recall/precision/MRR | **Extend** OLN's benchmark; do not add a second framework. |
| Bounded context | `brief` within a token budget, facts/points/questions/conflicts | `get_research_bundle` from one snapshot | OLN has it. **Improve** priority, challenge, sources, limitations. |
| MCP server | Read-only stdio, mirrors `q`, explicit untrusted-data warning | Read-only stdio and remote Worker, shared contract, 15 tools | OLN is stronger. **Add** wording and bundle fields; no new tools. |
| Privacy | `privacy_scan.py` over tracked files; private terms file | Export allowlist, visibility, private/pending exclusion, negative tests | OLN is stronger. **Add** tests for the new fields; do not import the scanner. |
| Federation | None | Bundle export/import, annotations, reconciliation | OLN only. **Do not** make Research Archive adopt it. |
| Static publishing | `build_site.py`, plain HTML, light/dark | `build.py`, accessible static site, WCAG 2.2 AA target | OLN is stronger. Keep. |
| Questions and gaps | `questions.jsonl`, open questions view | `question` records and lifecycle | OLN has it. Nothing to copy. |
| Conflicts | `conflicts.jsonl`, open/resolved/not-a-conflict | `disagreement` records, `relationship`, claim reconciliation | OLN has it. Map conflicts; do not add a conflict store. |
| Requirements/commitments | `tracker.py`, party grid | No equivalent | **Do not import**; out of scope and not needed for learning. |
| Research round | Round in `GOAL.md` and notes, batch name | Question/experiment/lesson records, no round block | **Add** an optional `research_round` block using existing types. |
| Data extraction | `extract_text.py`, tables/SQL, computed points | No source-copy extraction or computed points | **Do not copy.** A different requirement and a large dependency. |
| Import | Adds sources from URLs and files | Markdown import, bookmark import, federation import | **Adapt** an explicit adapter for a small selection. |
| AI use | Not required for core checks | No runtime AI | Keep AI out of verification and retrieval. |

## ADRs reviewed and their implementation

| ADR | Decision | Implemented before this work? |
|---|---|---|
| 0004 evidence and verification | Publication and verification are separate; evidence types, stance and limitations. | Yes. |
| 0009 claims | Claims inside a record; evidence attaches to one claim. | Yes. |
| 0024 evidence-centred retrieval | Claim ids/anchors, `claims.json`, `search_claims`, `get_claim_evidence`, research bundle, local/remote parity, no embeddings. | Yes, except the ADR is still marked proposed. |
| 0015 supersession | Practice supersession data model. | Phase A only; not relevant here. |
| 0018 typed sources, 0020 relations, 0021 inventories | Source roles, typed relations and upstream inventories. | Yes; reused for the project record. |

The work below does not reopen 0004 or 0009. It adds the review axis those ADRs left open and the
revalidation fields 0004 listed as a limit.

## What was implemented

1. **Attribution**: `config/attribution.json`, `docs/ATTRIBUTION.md` and
   `THIRD-PARTY-NOTICES.md`, with the MIT licence verified at the pinned revision. No upstream
   code was copied; method adaptations are recorded.
2. **Evidence integrity**: claim-level `review` (`confirmed`, `qualified`, `challenged`,
   `rejected`) with method, independence, source revision, question and limitations;
   `review_history`; evidence `quote`, `locator`, `accessed`, `content_hash`, `last_checked`,
   `retrieval_status` and `revalidation`.
3. **Revalidation**: `core/revalidation.py` and `revalidate`, deterministic, conditional and
   proportionate. Private and unapproved evidence is excluded by default.
4. **Review practice**: `review-packet` and `claim-review`, with an explicit AI caveat.
5. **Research rounds**: an optional `research_round` block, documented in
   `docs/RESEARCH-ROUNDS.md`; no new record type.
6. **Synthesis checks**: `check-reports` for citations, numbers, quotations, private leakage,
   stale and challenging evidence.
7. **Retrieval evaluation**: 11 known-answer cases with recall@K, precision@K, MRR, claim recall,
   citation accuracy, unsupported detection, context size and latency. Baseline and after results
   are in `docs/analysis/retrieval-eval-comparison-2026-12-09.md`.
8. **Bounded context**: the bundle now surfaces reviewed claims, challenging evidence, source
   references, verification counts, limitations and related projects, in priority order.
9. **Interoperability**: a selective adapter for five record kinds, a fixture from the public
   example, and duplicate/change detection.
10. **Attributed learning**: `docs/ATTRIBUTED-LEARNING.md`, an ADR and the Research Archive project
    and practice records.

## Deliberately not incorporated

- Saved source copies and the per-source capture store.
- The facts sheet and fact promotion workflow as a separate database.
- Requirements, commitments and the party grid.
- Computed points, table loading and the SQL query tool.
- The archive's static site generator, themes and MCP server implementation.
- The archive's verification levels as OLN levels.
- The archive's import-by-URL commands, which would duplicate OLN's source management.
- Any automatic whole-archive import.

Each was either already present in OLN, a different requirement, or a coupling that would make the
projects harder to maintain.

## Evaluation and limits

The retrieval comparison is deterministic and uses a small reviewer-chosen case set. It is a
coverage proxy, not a relevance judgement. The corpus still has no approved evidence with
`stance: challenges`, so contradiction retrieval is exercised by a disagreement record and by
unit tests, not by a large set of challenge evidence. The adapter has been tested on the public
example only, not on a third-party installation. The revalidation command has been tested with a
fake fetcher; a live run is an owner decision, respects source terms, and may be slow.
