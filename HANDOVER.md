# Handover

The dated note is the record; this page is the entry point. Current note:
[`docs/handover/2026-12-07.md`](docs/handover/2026-12-07.md). Read `AGENTS.md` first, then this
page, then [`docs/STATUS.md`](docs/STATUS.md) for measured state.

The 2026-12-04 handover text that used to fill this file is superseded and remains in
`docs/handover/2026-12-04.md`. It described pull requests 46 and 48, 145 records and nine staged
updates; all of those are settled and the update queue is empty.

## State at 2026-12-07

| Item | State |
|---|---|
| Branch | `review/2026-12-07-followup`, based on `main` (`f84a38c`): the review fixes, the interface refresh and the compact index cards. **Not merged.** The Sparked/AUCDI update and the 2026-12-07 lessons are in `main` through pull requests 115 and 116. |
| Records | 146: 100 approved, 46 pending |
| Staged updates | 0. The last one was applied; its predecessor is archived under `knowledge/updates/applied/` |
| Tests | 524 pass |
| Validation | 0 errors, 1 known terminology warning |
| Site | 149 pages; homepage 66,679 B (16,662 B gzip), down from 211,400; masthead, topic chips, compact record cards, record contents column and dark mode from the design kit |

## Start here

```sh
git switch review/2026-12-07-followup
python3 scripts/oln.py doctor
python3 -m unittest discover -s tests -b
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 scripts/check_discovery.py
```

## Most important

1. **Merge this branch.** It carries the review fixes, the interface refresh and the compact
   cards; the Sparked update and the lessons are already in `main` (pull requests 115 and 116).
   A commit is not shipped until it is in `main`.
2. **Stage E** — topic collections and the discovery strip.
3. **Track D** — MCP Registry, origin-root `robots.txt` and sitemap; then a keyboard and
   screen-reader pass over the appearance control and search.
4. **Prune deliberately.** 64 merged local branches and two stashes can be reviewed for pruning.
   Six unmerged branches cannot: this branch, the stale local `docs/lessons-2026-12-07` duplicate,
   `backup/local-main-surfaces-20261204`, `content/review-block-2026-12-05`,
   `discoverability/public-record-urls` and `feat/search-page`.
5. **JavaScript is permitted.** ADR 0002 is amended: no-JavaScript support is a preference where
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
