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
The Research Archive and MCP Dojo items in `docs/HUMAN-TODO.md` are now 11 to 19. The state
table below is from 2026-12-09 and predates those merges.

Session updated 2026-12-09: OLN reviewed Dan Goodwin's Research Archive Template and MCP Dojo,
recorded the attribution and licensing boundary, adapted the Research Archive practices, added
claim review and evidence revalidation, measured retrieval and context, connected the local and
remote MCP surfaces to MCP Dojo profiles, and prepared three deterministic demonstrations. No
commit, push, merge, deploy or upstream action was made. The `mcp-dojo` record was approved on
owner direction, and its 7 evidence items were approved on 2026-12-09; its claims remain unreviewed. The private notes for Dan are
`local/dan-goodwin-collaboration.md` and `local/dan-goodwin-mcp-dojo-collaboration.md`.

## State at 2026-12-09

| Item | State |
|---|---|
| Branch | working tree based on `main` at `1543931`; nothing committed |
| Records | 152: 134 approved, 18 pending (the 4 collaboration records are approved) |
| Staged updates | 0 |
| Tests | 628 |
| Validation | 0 errors, 1 known terminology warning |
| Site | 191 HTML pages, 134 record pages, 181 sitemap URLs |
| Local MCP | protocol `2025-06-18`; 15/15 tools; compact bundle supported; snapshot `12cd206c4c90.111a131c1b37` (134 records) |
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

1. **Decide on the pending evidence.** The 3 Research Archive collaboration records are public, but their 12 evidence items are
   pending and not exported. The `mcp-dojo` record's 7 evidence items were approved on
   2026-12-09. A model must not approve evidence. See `docs/HUMAN-TODO.md` item 11.
2. **Read and decide on the two notes for Dan.** `local/dan-goodwin-collaboration.md` and
   `local/dan-goodwin-mcp-dojo-collaboration.md` are gitignored. Nothing has been sent or opened.
3. **Do not reuse MCP Dojo code.** No licence is declared at the reviewed revision. Ask Dan before
   any code, schema or fixture reuse.
4. **Deploy and verify the remote MCP.** The site, the Worker and `config/mcp-deployed-tools.json`
   are behind the local contract; the Worker has no `compact` bundle and a 130-record snapshot.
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

## Safety

Do not approve, publish, merge, deploy or force-push without an explicit owner request. Approved
records change only through `knowledge/updates/`, and a model must not supply evidence or approve.
Do not open, comment on or submit anything in Dan's repositories without Mike's approval. Do not
copy MCP Dojo code or fixtures without a licence or written permission.
