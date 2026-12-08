# Handover

The dated note is the record; this page is the entry point. Current note:
[`docs/handover/2026-12-08.md`](docs/handover/2026-12-08.md). Read `AGENTS.md` first, then this
page, then [`docs/STATUS.md`](docs/STATUS.md) for measured state.

The 2026-12-07 note remains at [`docs/handover/2026-12-07.md`](docs/handover/2026-12-07.md) and
its detailed reflection at
[`docs/audit/2026-12-07-lessons-learned.md`](docs/audit/2026-12-07-lessons-learned.md).

Session closed 2026-12-08: the agent capability tracks in the roadmap are complete and sit on one
unmerged branch stack. The remaining work is human review or owner release.

## State at 2026-12-08

| Item | State |
|---|---|
| Branch | `feat/authoring-and-retrieval-quality`, ahead of `main` (`1b84db0`); not pushed or merged |
| Records | 146: 100 approved, 46 pending |
| Staged updates | 0 |
| Tests | 542 |
| Validation | 0 errors, 1 known terminology warning |
| Site | 155 pages; homepage 69,076 B (17,369 B gzip); sitemap 146 URLs |
| MCP | 15 tools in the shared contract; local stdio lists 15; the deployed Worker still lists 14 until redeployed |

## Start here

```sh
git switch feat/authoring-and-retrieval-quality
python3 scripts/oln.py doctor
python3 -m unittest discover -s tests -b
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 scripts/check_discovery.py
python3 scripts/browser_smoke.py --json reports/browser-smoke-2026-12-07.json
python3 scripts/retrieval_quality.py
```

## Most important

1. **Review the branch stack** before merging. Five branches make the stack:
   `fix/review-followups-2026-12-07`, `feat/topic-collections-discovery-strip`,
   `feat/research-bundle`, `feat/learning-views` and
   `feat/authoring-and-retrieval-quality`. Main is still at `1b84db0`.
2. **A3 — GovStack review.** 31 GovStack records remain pending. The packet is
   `docs/review/govstack-2026-12-05.md`; no agent can approve them.
3. **B4 review.** A clinician and an accessibility practitioner need to review
   `/authoring.html` before it becomes a finding. See item 9 in `docs/HUMAN-TODO.md`.
4. **Track D — owner release.** Keyboard and screen-reader pass, full 200/400% zoom and a visual
   forced-colours review; redeploy the 15-tool Worker; publish to the MCP Registry.
5. **Prune deliberately.** 64 merged local branches and two stashes can be reviewed for pruning;
   nine unmerged branches cannot. Four of those are older than this stack:
   `backup/local-main-surfaces-20261204`, `content/review-block-2026-12-05`,
   `discoverability/public-record-urls` and `feat/search-page`.

## Limits recorded

- No approved evidence carries `stance: challenges`; three pending challenge items (CIEL licence,
  OCC catalogue, OCL pricing) are not yet reviewed.
- Licence claims for the 13 terminology records are provisional.
- The claims, questions, experiments, lessons and authoring pages had 0 axe violations on
  2026-12-08 in light, dark and forced-colours modes at 1280px and light at 320px; they have
  not had a screen-reader pass.
- The live Worker is one contract release behind (14 tools versus 15) until redeployed.
- The retrieval-quality report is a coverage proxy, not a human relevance judgement.

## Safety

Do not approve, publish, merge, deploy or force-push without an explicit owner request. Approved
records change only through `knowledge/updates/`, and a model must not supply evidence or approve.
