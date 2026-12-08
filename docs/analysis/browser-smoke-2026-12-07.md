# Browser smoke and E5/E6 audit — 2026-12-07

Run against the built public site with Chrome 158.0.8127.108 on macOS:

```sh
python3 scripts/oln.py build
python3 scripts/browser_smoke.py --json reports/browser-smoke-2026-12-07.json
```

The raw result is [`reports/browser-smoke-2026-12-07.json`](../../reports/browser-smoke-2026-12-07.json).
The script exits 0 and prints `SKIP` when no Chrome or Chromium is installed, so it is not a
dependency of the normal test suite.

## Results

| Check | Result |
|---|---|
| Search | `terminology` returned 29 records; status reached the result count in 10 ms (local headless) |
| Back | returned to an empty query with 0 results and `Enter one or more words.` |
| Theme | control revealed; System resolved to dark on the test host; Dark, Light and System each set the resolved theme, `aria-pressed` and `oln.theme` |
| 320px reflow | `scrollWidth` 320 on the homepage, search, a record, the GDHF event page, a topic page, learning, accessibility, a published GovStack record and the claims, questions, experiments, lessons and authoring pages; no overflowing element |
| 200% text at 320px | `scrollWidth` 320; no overflowing element after setting the root font size to 32px |
| Forced colours | active via `--force-high-contrast`; theme control kept a 1px border and the pressed button a 2px outline |

## Measurements for E6

| Metric | Value |
|---|---|
| Homepage | 84,107 B uncompressed / 20,548 B gzip |
| `resources.json` payload | 710,083 B |
| Inline JavaScript | 3,065 B |
| External asset requests | 0 |
| Pages | 187 (130 canonical record pages) |

## What this does not cover

- The 200% check resizes text; it is not the browser's 200% or 400% page zoom. A full zoom pass
  and a keyboard walk remain manual.
- No Firefox or WebKit run; Chrome only.
- The 10 ms search time is a local, headless, single-run measurement, not a benchmark.
- No screen-reader or participant testing; the axe scan of the new pages is recorded separately.
- The forced-colours check verifies that the rules apply to the control; it is not a visual
  review of every component.
