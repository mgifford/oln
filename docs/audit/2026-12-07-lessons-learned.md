# Lessons learned — 2026-12-07

## Commits stranded by merge order

Three separate changes were pushed to a branch seconds after its pull request merged. At the
time none reached `main`: the search type filter, an evaluation topic tag, and a topic-staging
commit. Each looked shipped because the branch was green.

Two were re-landed later: the type filter in `bc306cf` (pull request 108) and the evaluation tag
in `95b5199` (pull request 79). The original commits remain on `feat/search-page` (`46563de`) and
`content/review-block-2026-12-05` (`d2f074a`); only the topic-staging commit is not accounted for.
Prune a branch after checking `main`, not the branch's own log.

**Rule:** a commit is not shipped until it is in `main`. Merge the branch, then check `main`.
**Guard:** a test asserting that a built page contains the feature, not only that the code exists
(`tests/test_search.py::TestPublishedSearchFeatures`). It matches the template's string constants,
so it catches a lost merge, not a broken script.

## Applied updates are overwritten, not archived

Staging a new update for an approved record replaces `knowledge/updates/<id>.json`, including an
`applied` one. The record's `review_history` keeps the decision; the staged wording is lost.
**Resolved 2026-12-07:** `stage` now archives a finished update under
`knowledge/updates/applied/` before a new staging replaces it, so the applied wording survives;
the top-level file is still the only one the queue and the validator read.

## Tests encode page layout, not just content

Compacting the homepage failed twice because about twenty assertions read `site/index.html` to
check record markup. A blanket repoint broke shell assertions (footer, labels, tabindex) that
legitimately belong to the homepage.
**Rule:** content assertions should read a record's own page; layout assertions stay with the
page. The featured-then-index compromise worked because fixtures hold at most two records per
type, so no assertion moved.

## Shipping a nav change without its pages

A rewrite of the navigation to six destinations was applied without generating the landing
pages, which would have shipped dead links — the exact failure the owner warned about.
**Rule:** the navigation and the pages it points at land in one commit. The CI discovery check
(`scripts/check_discovery.py`, run after `build`) fails on any broken internal link, so a nav
target with no page cannot ship. It is not a unittest: run the build and the check before merging.

## Post-processing beats editing every emission site

Record pages emit section headings in eight places. Adding ids and an On-this-page nav by
post-processing the finished body was one function and no risk; eight edits would have touched
eight tests.
**Rule:** when the same transformation applies to every occurrence, do it once at the end.

## Do not advertise a control before it works

The appearance control ships `hidden` and its script reveals it. If the script cannot run, there
is no control rather than one that does nothing. The same principle applied to the first search
filter, whose commit never merged: nothing advertised it, and the working filter arrived later in
pull request 108.

## Measurement is cheap; guessing is not

The homepage target was measured (723,260 → 35,194 bytes) before the change, and the safe version
measured 212,912 during the session; the state before the interface refresh built to 199,954
bytes (149 pages), and the refreshed page is 66,259. A size is only comparable with its
command and commit recorded: `site/` is gitignored, so the number cannot be reproduced from
the repository alone. C4's lean pattern cut calls 65% with a
flag rather than a new tool. The rate limit on the Worker shaped the earlier 185-call report and
had to be discovered.

## Stopping is part of the work

Several changes were reverted rather than merged half-applied. A green tree and an honest note
are worth more than a broken suite with momentum behind it.

## Follow-up: interface, search and theme

### What worked

- **Porting a proven pattern ended the theme loop.** The popup selector failed in the
  maintainer's browser across several attempts. The three-button pattern from
  `mgifford.github.io/occ` — a resolved `data-theme`, `data-theme-mode`, and a dark media query
  that applies unless Light is explicit — worked on the first try. A sibling project that works
  in the same browser is stronger evidence than a new design.
- **Emulating the real preference.** Chromium's `Emulation.setEmulatedMedia` with
  `prefers-color-scheme: dark`, plus real button clicks, verified System, Light and Dark locally
  and on the deployed URL. Synthetic `change` events on the old panel had given false confidence.
- **The search freeze had one cause.** Two `function render` declarations in one scope: the
  hoisted form handler shadowed the results renderer, so every result re-ran the search. The fix
  is a rename; the guard is an assertion that the two names stay distinct.
- **Moving content assertions to record pages** made compact cards possible without weakening
  coverage.
- **Before/after screenshots** turned “looks the same” into specific layout work.

### What did not

- **A bespoke control cost more than copying one.** The popup needed open/close, focus, Escape
  and outside-click handling, and still failed for the person using it.
- **String assertions cannot catch a runtime loop.** The old test checked script fragments; the
  page froze. A browser smoke test now exists (`scripts/browser_smoke.py`); it also caught the
  320px and 200% text overflow that string assertions missed.
- **“Fixed” before deployment is not fixed.** GitHub Pages served the previous HTML for up to ten
  minutes (`cache-control: max-age=600`); the live check must inspect the deployed
  `last-modified` and the code, not the local build.
- **Working on a merged branch repeated the morning's lesson.** PR #117 merged while the theme
  pattern was still changing; the fix had to go on a new branch (#118). Branch immediately after
  a merge.
- **Tests described the old control.** `theme-trigger`, the panel and Escape were replaced; the
  tests now name the mode, `aria-pressed` and the resolved `data-theme`.

### Rules to carry forward

1. When a sibling project already does the interaction in the same browser, port its pattern and
   its cascade before designing a new one.
2. Test preference-dependent UI with an emulated OS preference and real pointer events, on the
   deployed URL as well as locally.
3. Add a runtime guard for search-like scripts; string assertions are not enough.
4. After any merge, branch before the next change.
5. Check the deployment, not the local build, before saying something is fixed.
6. Keep interaction tests behavioural: name the mode, the pressed state and the resulting
   `data-theme`/background, not the old markup.

## What is still open

Stage E (topic collections, discovery strip); Track D (MCP Registry, origin-root `robots.txt`
and sitemap); an axe scan, a full zoom pass and a keyboard/screen-reader pass; the licence
caveats on 13 records are provisional by design; 63 merged local branches, four unmerged
branches and two stashes remain to review. No-JavaScript
support is no longer a requirement: JavaScript is permitted, and progressive enhancement is
preferred only where it is cheap (ADR 0002, amended 2026-12-07).
