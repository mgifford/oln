# Lessons learned — 2026-12-07

## Commits stranded by merge order

Three separate changes were pushed to a branch seconds after its pull request merged, and none
reached `main`: the search type filter, an evaluation topic tag, and a topic-staging commit. Each
looked shipped because the branch was green.

**Rule:** a commit is not shipped until it is in `main`. Merge the branch, then check `main`.
**Guard:** a test asserting that the published page contains the feature, not only that the code
exists (`tests/test_search.py::TestPublishedSearchFeatures`).

## Applied updates are overwritten, not archived

Staging a new update for an approved record replaces `knowledge/updates/<id>.json`, including an
`applied` one. The record's `review_history` keeps the decision; the staged wording is lost.
**Open:** archive applied updates under a dated name, or keep an `applied_history` list.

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
**Rule:** the navigation and the pages it points at land in one commit, and a test checks each
nav target exists.

## Post-processing beats editing every emission site

Record pages emit section headings in eight places. Adding ids and an On-this-page nav by
post-processing the finished body was one function and no risk; eight edits would have touched
eight tests.
**Rule:** when the same transformation applies to every occurrence, do it once at the end.

## Do not advertise a control before it works

The appearance control ships `hidden` and its script reveals it. With JavaScript off there is no
control, rather than one that does nothing. The same principle retired the search filter that
never merged.

## Measurement is cheap; guessing is not

The homepage target was measured (723,260 → 35,194 bytes) before the change, and the safe version
delivered 212,912. C4's lean pattern cut calls 65% with a flag rather than a new tool. The rate
limit on the Worker shaped the earlier 185-call report and had to be discovered.

## Stopping is part of the work

Several changes were reverted rather than merged half-applied. A green tree and an honest note
are worth more than a broken suite with momentum behind it.

## What is still open

Stage E (topic collections, discovery strip); browser checks (contrast, forced colours, zoom,
no-JavaScript control absence); the 63 merged local branches and two stashes; the licence caveats
on 13 records are provisional by design.
