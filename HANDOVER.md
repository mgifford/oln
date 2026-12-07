# Handover

The dated note is the record; this page is the entry point. Current note:
[`docs/handover/2026-12-07.md`](docs/handover/2026-12-07.md). Read `AGENTS.md` first, then this
page, then [`docs/STATUS.md`](docs/STATUS.md) for measured state.

The 2026-12-04 handover text that used to fill this file is superseded and remains in
`docs/handover/2026-12-04.md`. It described pull requests 46 and 48, 145 records and nine staged
updates; all of those are settled and the update queue is empty.

Session closed 2026-12-07: pull requests 115 to 118 are merged, the live site is deployed, and
the OCC-style theme group was verified in a browser with light and dark preferences.

The detailed reflection, including what worked and what did not in the afternoon, is
[`docs/audit/2026-12-07-lessons-learned.md`](docs/audit/2026-12-07-lessons-learned.md).

## State at 2026-12-07

| Item | State |
|---|---|
| Branch | `main` at `7fcfc34`: the review follow-up (#117) and the OCC three-button theme control (#118) are merged. No code branch is outstanding; this close-out is a docs-only change. |
| Records | 146: 100 approved, 46 pending |
| Staged updates | 0. The last one was applied; its predecessor is archived under `knowledge/updates/applied/` |
| Tests | 528 pass |
| Validation | 0 errors, 1 known terminology warning |
| Site | 150 pages; homepage 66,259 B (16,681 B gzip), down from 211,400; masthead, topic chips, compact record cards, record contents column and the OCC-style theme group |

## Start here

```sh
git switch main
python3 scripts/oln.py doctor
python3 -m unittest discover -s tests -b
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 scripts/check_discovery.py
```

## Most important

1. **Stage E** — topic collections and the discovery strip.
2. **Track D** — MCP Registry, origin-root `robots.txt` and sitemap; then a keyboard and
   screen-reader pass over the theme group and search.
3. **Prune deliberately.** 67 merged local branches and two stashes can be reviewed for pruning;
   five unmerged branches cannot: the stale local `docs/lessons-2026-12-07` duplicate,
   `backup/local-main-surfaces-20261204`, `content/review-block-2026-12-05`,
   `discoverability/public-record-urls` and `feat/search-page`.
4. **JavaScript is permitted.** ADR 0002 is amended: no-JavaScript support is a preference where
   it is cheap, not a requirement.

## Limits recorded

- No approved evidence carries `stance: challenges`; three pending challenge items (CIEL licence,
  OCC catalogue, OCL pricing) are not yet reviewed.
- Licence claims for the 13 terminology records are provisional.
- Contrast, forced colours and zoom have not been checked since the 2026-12-07 interface work.

## Safety

Do not approve, publish, merge, deploy or force-push without an explicit owner request. Approved
records change only through `knowledge/updates/`, and a model must not supply evidence or
approve.
