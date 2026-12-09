# Handover

The dated note is the record; this page is the entry point. Current note:
[`docs/handover/2026-12-09.md`](docs/handover/2026-12-09.md). Read `AGENTS.md` first, then this
page, then [`docs/STATUS.md`](docs/STATUS.md) for measured state.

The 2026-12-07 note remains at [`docs/handover/2026-12-07.md`](docs/handover/2026-12-07.md) and
its detailed reflection at
[`docs/audit/2026-12-07-lessons-learned.md`](docs/audit/2026-12-07-lessons-learned.md). The
2026-12-08 lessons are in
[`docs/audit/2026-12-08-lessons-learned.md`](docs/audit/2026-12-08-lessons-learned.md); the
2026-12-09 lessons are in
[`docs/audit/2026-12-09-lessons-learned.md`](docs/audit/2026-12-09-lessons-learned.md).

Session updated 2026-12-09: PR #127 merged (`90ab4dd`) with three staged source corrections from
the link-check triage of issue #6. Nothing was approved or excepted, so the updates are still
pending. The remaining link-check
work is the four decisions in item 10 of `docs/HUMAN-TODO.md`; the priorities recorded below from
2026-12-08 are otherwise unchanged. Main is `daf2952` and the site still publishes 130 records.

Session updated 2026-12-08: pull request #120 was merged into `main` (`bb21928`) and the Pages
site was deployed. A3 published 30 GovStack records with `needs_review`; the 12 questions remain open and one
framework record remains pending. Clearing the labels is the remaining human review. The remaining work is human review or owner
release.

## State at 2026-12-08

| Item | State |
|---|---|
| Branch | `main` at `3a138c7`; PRs #121–#123 merged and the Pages site deployed |
| Records | 146: 130 approved, 16 pending (30 GovStack published with `needs_review`; 1 GovStack framework and 15 other records still pending) |
| Staged updates | 0 |
| Tests | 547 |
| Validation | 0 errors, 1 known terminology warning |
| Site | 187 pages; homepage 84,107 B (20,548 B gzip); sitemap 177 URLs |
| MCP | 15 tools in the shared contract and deployed Worker; MCP Registry `io.github.mgifford/oln@0.7.0` active |

## Start here

```sh
git switch main
python3 scripts/oln.py doctor
python3 -m unittest discover -s tests -b
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 scripts/check_discovery.py
python3 scripts/browser_smoke.py --json reports/browser-smoke-2026-12-07.json
python3 scripts/retrieval_quality.py
```

## Most important

1. **A3 — review the published `needs_review` records.** 30 records were published with
   `needs_review` on 2026-12-08; the 12 questions remain open. `govstack-evaluation-framework`
   remains pending. Clearing the labels is a human decision after the remaining checks.
2. **PRs #121–#123 are merged.** Main is `3a138c7`; the Pages site is deployed with 130 approved records. The Worker lists 15 tools and the MCP Registry entry is active.
3. **B4 review.** The owner approved `/authoring.html` as a draft on 2026-12-08; a clinician and
   an accessibility practitioner still need to review it before use with patients. See item 9 in
   `docs/HUMAN-TODO.md`.
4. **Track D — remaining manual review.** The 15-tool Worker is deployed and verified, and the MCP
   Registry entry is active. Keyboard and screen-reader testing, full 200/400% zoom and a visual
   forced-colours review still need a person.
5. **A4/A5 and pruning.** 15 non-GovStack records remain pending. PRs #120 and #121 are merged.
   Review merged local branches and stashes before deleting; the older unmerged branches
   (`backup/local-main-surfaces-20261204`, `content/review-block-2026-12-05`,
   `discoverability/public-record-urls` and `feat/search-page`) still need separate decisions.

## Limits recorded

- No approved evidence carries `stance: challenges`; three pending challenge items (CIEL licence,
  OCC catalogue, OCL pricing) are not yet reviewed.
- Licence claims for the 13 terminology records are provisional.
- The claims, questions, experiments, lessons and authoring pages had 0 axe violations on
  2026-12-08 in light, dark and forced-colours modes at 1280px and light at 320px; they have
  not had a screen-reader pass.
- The Worker and registry are current at 15 tools; keyboard/screen-reader and full-zoom review remain.
- A3 has no approvals. The compliance `-1` code, the mapping between the two compliance models
  and the licence of individual GovStack draft repositories remain unresolved.
- The accessibility policy is a target, not a conformance claim. Keyboard and screen-reader
  testing remain manual.
- The retrieval-quality report is a coverage proxy, not a human relevance judgement.

## Safety

Do not approve, publish, merge, deploy or force-push without an explicit owner request. Approved
records change only through `knowledge/updates/`, and a model must not supply evidence or approve.
