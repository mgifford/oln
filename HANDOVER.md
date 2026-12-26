# Handover

The dated note is the record; this page is the entry point. Current note:
[`docs/handover/2026-12-26-wrap-up.md`](docs/handover/2026-12-26-wrap-up.md). Earlier
notes include [`docs/handover/2026-12-18-review-model.md`](docs/handover/2026-12-18-review-model.md),
[`docs/handover/2026-12-16.md`](docs/handover/2026-12-16.md) and the
[resting state](docs/handover/2026-12-13.md). Latest reflections:
[`docs/audit/2026-12-26-roadmap-and-health-commons-lessons.md`](docs/audit/2026-12-26-roadmap-and-health-commons-lessons.md).

Read `AGENTS.md` first, then this page, then the current note. [`docs/STATUS.md`](docs/STATUS.md)
holds the measured maturity narrative; its full summary table still dates from 2026-12-11,
so run `python3 scripts/oln.py doctor` for current counts.
[`docs/HUMAN-TODO.md`](docs/HUMAN-TODO.md) lists optional review opportunities, not a queue
that has to be cleared.

## At rest

| Item | State |
|---|---|
| Branch | `main` at `8730be20`; the three merged feature branches from this sequence were deleted; no open feature pull requests |
| Records | 249 (201 approved public: 89 human-reviewed, 112 listed without a recorded human review; 48 pending); 2 staged updates; 0 peers |
| Tests | 725 passing; validation 0 errors and 2 terminology warnings; discovery OK (201 pages, 256 sitemap URLs) |
| Published site and remote MCP | Publish public knowledge succeeded for `8730be20` on 2026-12-26; the live remote MCP Worker was not rechecked |
| Open issues | #155 (roadmap outcomes still to demonstrate), #45 (optional human review), #7 (source check), #149 (link check), #152 (collection discovery) |
| Scheduled checks | link check and source check on Mondays; no new schedule was added |

## Most important

1. **Nothing is mandatory.** Review is optional; do not ask the owner to clear all 48 pending
   proposals or 112 unreviewed listings. A model still must not approve or tick a human task.
   See ADR 0027.
2. **Review a few records only if useful:** `python3 scripts/oln.py review --sample 5` and
   `python3 scripts/oln.py maintain --since <date>` (read-only).
3. **The roadmap issues are merged, not the definition of success.** Independent-node,
   completed-event and measured-reuse outcomes still need real evidence.
4. **Check current terms and independent evidence** before relying on Apperta/DHCF proposals;
   the health-commons records are pending and the live remote MCP Worker was not rechecked.
5. **Only known merged branches were removed.** Other branches, worktrees and stashes were
   left untouched.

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
| 2026-12-26 | [roadmap closeout](docs/handover/2026-12-26-wrap-up.md) | [roadmap and health-commons reflections](docs/audit/2026-12-26-roadmap-and-health-commons-lessons.md) |
| 2026-12-18 | [review is optional](docs/handover/2026-12-18-review-model.md) | [human-review lessons](docs/audit/2026-12-18-human-review-lessons.md); [candidate-review lessons](docs/audit/2026-12-18-candidate-review-lessons.md) |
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

At the time of this note the checkout is on `main` at `8730be20` (before this docs-only
change), with a clean worktree. The three feature branches created by this sequence are
removed; other local branches, worktrees and stashes remain untouched.

## Safety

Do not approve, publish, merge, deploy or force-push without an explicit owner request. Approved
records change only through `knowledge/updates/`, and a model must not supply evidence or approve.
Do not open, comment on or submit anything in Dan's repositories without Mike's approval. Do not
copy MCP Dojo code or fixtures without a licence or written permission.
