# Handover

The dated note is the record; this page is the entry point. Current note:
[`docs/handover/2026-12-09-mcp-dojo.md`](docs/handover/2026-12-09-mcp-dojo.md). Two earlier
2026-12-09 notes remain: the Research Archive note at
[`docs/handover/2026-12-09-research-archive.md`](docs/handover/2026-12-09-research-archive.md)
and the link-check triage note at [`docs/handover/2026-12-09.md`](docs/handover/2026-12-09.md).
Read `AGENTS.md` first, then this page, then [`docs/STATUS.md`](docs/STATUS.md) for measured state.

The 2026-12-08 note remains at [`docs/handover/2026-12-08.md`](docs/handover/2026-12-08.md) and
its lessons at [`docs/audit/2026-12-08-lessons-learned.md`](docs/audit/2026-12-08-lessons-learned.md).
The 2026-12-07 note and reflection are in
[`docs/handover/2026-12-07.md`](docs/handover/2026-12-07.md) and
[`docs/audit/2026-12-07-lessons-learned.md`](docs/audit/2026-12-07-lessons-learned.md). The
2026-12-09 link-check lessons are in
[`docs/audit/2026-12-09-lessons-learned.md`](docs/audit/2026-12-09-lessons-learned.md).

Merged 2026-12-11: the Research Archive and MCP Dojo work below was prepared on a branch from
`1543931` while `main` moved on, and was merged with `main` at `177b928`. In between, `main` took
the link-check triage (PRs #127 to #129, whose remaining decisions are item 10 of
`docs/HUMAN-TODO.md`), pending health and procurement records and a wider procurement scope
(#130, #131), eight Open Care Commons project records published with `needs_review` (#132), and
`ACCESSIBILITY.md`, `CODE_OF_CONDUCT.md` and `CONTRIBUTING.md`.
The Research Archive and MCP Dojo items in `docs/HUMAN-TODO.md` are now 11 to 19.

Session updated 2026-12-11: the Research Archive and MCP Dojo work is now merged into `main`
(PR #134, `2e18fb6`), together with newer OCC/DPGA records and the five source updates. The roadmap and status are refreshed
to that commit. No deploy or upstream action was made. The `mcp-dojo` record and its 7 evidence
items are approved; its claims remain unreviewed. The private notes for Dan are
`local/dan-goodwin-collaboration.md` and `local/dan-goodwin-mcp-dojo-collaboration.md`.

## State at 2026-12-11

| Item | State |
|---|---|
| Branch | `main` at `2e18fb6` (PR #134); clean working tree before the documentation refresh |
| Records | 172: 142 approved, 30 pending; 53 approved carry `needs_review` |
| Staged updates | 0 pending, 51 applied |
| Tests | 631 |
| Validation | 0 errors, 2 known terminology warnings |
| Site | 199 HTML pages, 142 record pages, 189 sitemap URLs |
| Local MCP | protocol `2025-06-18`; 15/15 tools; compact bundle supported; snapshot `b33d09149c9b.dbb400aff311` (142 records) |
| Remote MCP | protocol `2025-06-18`; 15/15 names; old contract and snapshot `a278c6737a73.57d93d106c06` (130 records); needs deploy/redeploy/verify |
| Retrieval | 11 cases: recall 1.0, MRR 0.886, unsupported detection 1.0; 13-task 2026-12-07 result preserved |
| Context | 11 cases: 456,095 full-bundle chars / 217,542 compact / 755,237 search+records; estimated tokens 135,728 / 76,090 / 210,514 |
| MCP Dojo agent run | **Not executed** (hosted replay-only; live needs an Anthropic key and a per-profile prompt) |

## Start here

```sh
python3 scripts/oln.py doctor
python3 -m unittest discover -s tests -b
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 scripts/check_discovery.py
python3 scripts/retrieval_quality.py \
  --suite config/retrieval-eval-2026-12-09.json \
  --suite-json reports/retrieval-eval-after-2026-12-09.json \
  --suite-markdown docs/analysis/retrieval-eval-2026-12-09.md
python3 scripts/mcp_context_measure.py
python3 scripts/mcp_demonstrations.py
python3 scripts/mcp_dojo_check.py --local-root . \
  --remote https://oln-mcp.mike-gifford.workers.dev
cd workers/mcp && npm run typecheck && npm test
```

## Most important

1. **Clear the human review queue.** 53 approved records carry `needs_review` and 30 records are
   pending. The three Research Archive collaboration records also have
   12 pending evidence items; `mcp-dojo`'s 7 evidence items are approved. A model must not approve
   records or evidence. See `docs/ROADMAP.md` Track A and `docs/HUMAN-TODO.md` items 11–19.
2. **Read and decide on the two notes for Dan.** `local/dan-goodwin-collaboration.md` and
   `local/dan-goodwin-mcp-dojo-collaboration.md` are gitignored. Nothing has been sent or opened.
3. **Do not reuse MCP Dojo code.** No licence is declared at the reviewed revision. Ask Dan before
   any code, schema or fixture reuse.
4. **Deploy and verify the remote MCP.** The site, the Worker and `config/mcp-deployed-tools.json`
   are behind the local contract; the Worker has no `compact` bundle and a 130-record snapshot,
   while the local snapshot has 142 records.
5. **Run a controlled agent experiment only with a real client and key.** MCP Dojo's hosted mode
   is replay-only; its live agent is Anthropic-only with a DKAN system prompt. The experiment
   design and blocker are in `docs/MCP-EVALUATION.md`.
6. **Carry the older work forward.** GovStack `needs_review`, the remaining pending records, the
   clinical authoring review and the manual accessibility checks are unchanged.

## Limits recorded

- No agent experiment, answer-quality evaluation or human comprehension study was executed.
- The remote MCP content and contract lag; no deploy or `npm run verify` was done.
- The three demonstrations are deterministic retrieval calls, not recordings or replays.
- Context figures are characters and estimates; provider tokens, energy and carbon are not
  measured.
- MCP Dojo accessibility observations are code-level and unverified in a browser or with AT.
- The recording adapter is not implemented; OLN transcripts lack the required model/context events.
- No license or permission exists for MCP Dojo reuse.
- The approved corpus still has no evidence with `stance: challenges`.
- Two terminology warnings remain: `gdhf-2026-ai-commons-day-two` and
  `indigenous-virtual-health-goondir`.

## Safety

Do not approve, publish, merge, deploy or force-push without an explicit owner request. Approved
records change only through `knowledge/updates/`, and a model must not supply evidence or approve.
Do not open, comment on or submit anything in Dan's repositories without Mike's approval. Do not
copy MCP Dojo code or fixtures without a licence or written permission.
