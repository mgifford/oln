# Lessons learned: graph, guides and the first deploy

Date: 2026-12-01. Covers merging the knowledge-graph and guide branches, judging the first
suggestions, adding source-change gaps, tuning the heuristic, and deploying to GitHub Pages.
Evidence is in `docs/STATUS.md`, the graph evaluation, and the git history.

## What worked

- **Tests were the merge spec.** Two branches that both extended `core/build.py` still merged
  with one real conflict. The suite caught the one wrong resolution: passing library
  neighborhoods to topic and event pages made them unfocused. Keyword arguments for the two
  new render parameters stopped the seventh-positional-argument collision.
- **Evaluating before building.** Ten suggestions were judged against the records. Five were
  clearly useful, one was useful but transitive, one was a weak sibling and three were false
  positives. That result argued against an accept/reject workflow and pointed at the heuristic
  instead. Tuning then took 10 suggestions to 6, all useful.
- **A config-driven meaning rule.** Marking generic topics in `config/topics.json` is a
  judgement a maintainer can revise. It is clearer than a hardcoded list of record ids and it
  survives new data.
- **Checking the deployed site, not only the workflow.** A green Pages workflow did not mean
  the new page was live: the first request after deploy returned 404, then 200 once the Pages
  build finished. Fetching the `gh-pages` branch and the live URL with cache busting was the
  real verification.
- **Preserving parallel work.** When the working tree turned out to be on a new content branch,
  the tuning was stashed, moved to a branch off `main`, and the content branch was left intact.
  The owner merged that branch as `9b822ba` while this wrap-up was being written, and the
  separation made that merge clean.

## What I would do differently

- **Check the branch before each phase, not only at session start.** The tree moved to
  `content/working-with-ai-edition-1` while this session was running, and uncommitted tuning
  followed it there. `git status` and `git branch --show-current` at each phase boundary would
  have caught it immediately.
- **Re-check `origin/main` before final counts and push.** A parallel merge landed the Working
  with AI edition during the wrap-up, changing the measured corpus from 49 to 52 records after
  STATUS had been written. A fetch and a count check belong in the final gate, not only at the
  start.
- **Batch docs before pushing.** Three docs-only commits triggered three Pages deployments.
  One docs commit after the code commit would have been enough.
- **Exercise the CI matrix.** `ci.yml` is configured for 3.9 and 3.12, but it ignores `main`,
  and the Pages workflow used the runner default. The matrix has never run on GitHub. A
  throwaway pull request would prove it. Until then, “CI tests 3.9 and 3.12” is a configuration
  claim, not evidence.
- **Decide how source-change state persists.** `/gaps.html` reads the committed
  `reports/source-state.json`. The weekly check detects changes and opens an issue, but does not
  commit the state, so the live changed-source section stays empty unless someone runs the check
  locally and commits it.
- **Don't assume a frequency cutoff measures meaning.** At 52 records the integer cutoff becomes
  5, promoting `testing` and `procurement` (five records each) to “specific” and creating about
  twenty weak pairs. Marking them generic is a stopgap; the real rule is that an activity is not
  evidence that two records belong together.
- **Test the new pages manually.** The project still has automated accessibility evidence only.
  `/connections.html`, `/gaps.html` and `/guides/` have not had a keyboard, screen-reader or
  forced-colours pass.

## Technical lessons

- **Frequency is not meaning.** Named tools, standards and institutions (axe-core, OCAP, CARE,
  PATH EHR) are strong reasons to connect records. A one-word activity or broad domain is not,
  even when it is uncommon. Score ranks candidates; it does not judge them.
- **Positional arguments are a merge hazard.** Both branches added a seventh parameter to
  `_render_record` with different meanings. Separate parameters plus keyword arguments at every
  call site made the merge safe; keyword-only parameters would make the next one safer.
- **Focused pages are a feature.** The library index should show neighborhoods; topic and event
  pages should stay on their own records. A test expressed that rule, which is why the
  over-connection was caught.
- **`series` is authored structure, not a suggestion.** The three new practices share a series,
  but the graph only knows topics and sources. An explicit `related` link or a series edge would
  represent the relationship better than a “Testing” tag.
- **The Python floor drifted.** Documentation said 3.10, while the suite and CLI ran on 3.9.6.
  The floor is now 3.9, tested on 3.9 and 3.12, with 3.12 recommended. Python 3.9 is end-of-life,
  so the floor should be revisited rather than treated as permanent.
- **The live site has two deploy stages.** The publish workflow pushes `gh-pages`; GitHub Pages
  then builds it. Both need to succeed, and the live URL lags both.

## Governance and process

- **Approved records stay immutable and unpublished until asked.** The parallel content branch
  added three approved public practices with reviewer history and `assisted_by` disclosure. The
  agent left it untouched and unpushed; the owner merged it as `9b822ba`. Being approved is not
  the same as being told to publish, and the owner's merge is the instruction.
- **ADR 0015 is still proposed.** The data model, validation and rendering are merged, but
  Phase B (roles, notification, the objection window) is not. Supersession still needs
  maintainer approval; the rendering must not imply delegated authority.
- **A suggestion is not a relationship.** The tuning improves precision but loses some
  topical pairs. The remedy is an explicit link through review, not a looser heuristic or an
  automatic edge.
- **Branch hygiene matters.** Merged local branches, including the content branch, were
  deleted; only `main` remains. The preview branch used for the 52-record check was deleted
  after confirming its only unique content was the content branch's records.
- **Link intake is a conversation.** The owner prefers to be asked for context after a link is
  reviewed: who presented it, when and where, whether slides or notes exist, and how it relates
  to an existing record. That preference is recorded in the handover.

## Open at wrap-up

- The Working with AI edition is merged at `9b822ba`: 52 records, 305 tests, 6 suggestions, and
  a populated 2026-12 guide. Confirm the live `/guides/` page after the final deploy.
- The 3.9/3.12 CI matrix has not run on GitHub.
- Source-change state persistence is undecided.
- ADR 0015 Phase B is unimplemented.
- Manual accessibility testing of the new pages is outstanding.
- Re-run STATUS and the graph evaluation when the next data addition lands; a new broad topic
  may need a `generic` flag.
- Accept/reject, concept/claim features, private hosting, a second node and runtime AI remain
  deliberately deferred.

## Checklist for the next session

1. `git status`, current branch and `origin/main` before changing anything; check for parallel
   merges before trusting counts.
2. `python3 -m unittest discover -s tests`, `validate`, `build`.
3. `python3 scripts/oln.py graph suggest`; mark any new broad topic as `generic` before trusting
   the list.
4. Verify the live `/guides/` page and the 52-record counts after deployment.
5. Verify any deploy through the workflow, the `gh-pages` content and the live URL.
