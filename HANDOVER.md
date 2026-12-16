# Handover

The dated note is the record; this page is the entry point. The project is at rest since
2026-12-13. Current note: [`docs/handover/2026-12-16.md`](docs/handover/2026-12-16.md); the
resting-state figures are in [`docs/handover/2026-12-13.md`](docs/handover/2026-12-13.md).
Lessons from the whole active phase:
[`docs/audit/2026-12-13-wind-down-lessons.md`](docs/audit/2026-12-13-wind-down-lessons.md).

Read `AGENTS.md` first, then this page, then the current note, then
[`docs/HUMAN-TODO.md`](docs/HUMAN-TODO.md). [`docs/STATUS.md`](docs/STATUS.md) holds the measured
maturity table; it was last fully measured at `2e18fb6` on 2026-12-11, and the current note has
newer figures where they differ.

## At rest

| Item | State |
|---|---|
| Branch | `main` at `7bc06d1`; no open pull requests |
| Records | 172: 155 approved, 17 pending; 66 approved carry `needs_review` |
| Tests | 636 |
| Published site and remote MCP | both serve snapshot `6babe5d6df3a.e70db27fb7d7`; the Worker code lacks the `compact` bundle |
| Open issues | #45 (human review queue), #7 (rolling source check) |
| Scheduled checks | link check and source check, Mondays; GitHub stops them after 60 days without repository activity |

## Most important

1. **Clear the human review queue.** A model must not approve records or evidence, or tick a
   human task. See the current note and `docs/HUMAN-TODO.md`.
2. **Redeploy and verify the Worker** so it serves the current contract.
3. **Decide the clean-up** listed in the current note: merged branches, worktrees, and private
   note paths in public docs.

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

## Dated notes

| Date | Handover | Lessons |
|---|---|---|
| 2026-12-16 | [concurrent session and private notes](docs/handover/2026-12-16.md) | |
| 2026-12-13 | [resting state](docs/handover/2026-12-13.md) | [wind-down](docs/audit/2026-12-13-wind-down-lessons.md) |
| 2026-12-11 | [2026-12-11](docs/handover/2026-12-11.md) | |
| 2026-12-09 | [link check](docs/handover/2026-12-09.md), [Research Archive](docs/handover/2026-12-09-research-archive.md), [MCP Dojo](docs/handover/2026-12-09-mcp-dojo.md) | [2026-12-09](docs/audit/2026-12-09-lessons-learned.md) |
| 2026-12-08 | [2026-12-08](docs/handover/2026-12-08.md) | [2026-12-08](docs/audit/2026-12-08-lessons-learned.md) |
| 2026-12-07 | [2026-12-07](docs/handover/2026-12-07.md) | [2026-12-07](docs/audit/2026-12-07-lessons-learned.md) |
| 2026-12-05 | [2026-12-05](docs/handover/2026-12-05.md) | [2026-12-05](docs/audit/2026-12-05-lessons-learned.md) |
| 2026-12-04 | [2026-12-04](docs/handover/2026-12-04.md) | [GovStack](docs/audit/2026-12-04-govstack-lessons.md), [terminology](docs/audit/2026-12-04-terminology-lessons.md) |
| 2026-12-02 | | [2026-12-02](docs/audit/2026-12-02-lessons-learned.md) |
| 2026-12-01 | [2026-12-01](docs/handover/2026-12-01.md) | [graph and deploy](docs/audit/2026-12-01-lessons-learned.md), [review fixes](docs/audit/2026-12-01-review-fixes-lessons.md) |

## Concurrent session and private notes

**Another session is running in this directory.** Do not delete, reset, prune, move or overwrite
files, branches, worktrees, stashes or `local/` content you did not create. The worktrees under
`.claude/worktrees/` and the temporary worktrees belong to other sessions unless you created
them.

Mike is pulling the two private notes for Dan out of `local/` (`dan-goodwin-collaboration.md`
and `dan-goodwin-mcp-dojo-collaboration.md`). They were gitignored and never committed or
published. Do not copy them into records, issues, commits or public documents, and do not
recreate them. Historical handovers that name those paths are historical references only.

At the time of this note the checkout is on `docs/wind-down-2026-12-13`; its tree matches
`origin/main` (`6f44fe3`). The only local change is this documentation. Nothing else is waiting to
be pushed unless the owner commits it.

## Safety

Do not approve, publish, merge, deploy or force-push without an explicit owner request. Approved
records change only through `knowledge/updates/`, and a model must not supply evidence or approve.
Do not open, comment on or submit anything in Dan's repositories without Mike's approval. Do not
copy MCP Dojo code or fixtures without a licence or written permission.
