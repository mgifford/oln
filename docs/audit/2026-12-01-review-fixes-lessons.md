# Lessons learned: review fixes

Date: 2026-12-01. Covers a general review (slop, security, privacy, alignment with stated
goals), a performance, energy and token review, and the fixes made from both on the branch
`fix/review-findings`. Evidence is in the four commits on that branch (`ec2d1c0`, `dc78b26`,
`b391ac9`, `406a444`), their tests, and `docs/STATUS.md`.

## What worked

- **A failing test before each fix.** Every security and bug fix has a test that was run
  against a scratch copy of the previous code and failed there. That turns "fixed" from a
  claim into something a reviewer can rerun.
- **Verifying from a fresh copy.** Tracked files were copied into an empty temporary
  directory, and the suite, `validate`, `doctor` and two builds ran there. This checks what
  would be committed, not whatever happens to be in the working tree.
- **Running the deploy step instead of reading it.** The `pages.yml` publish step was
  extracted and run three times against a local bare repository: first publish, identical
  rebuild (skipped, "No changes to publish."), changed record (published). The previous guard
  had looked correct for its whole life and had never fired.
- **Asking the owner's questions up front.** Three decisions were the owner's, not the
  agent's: where lessons go, how to word the footer, and whether a missing reviewer name should
  stop a review decision. Asking them together at the start kept the fixes moving.
- **Committing per step on a branch.** Security fixes, bug fixes, performance changes and docs
  are separate commits, each guarded by a branch-name check. Nothing was pushed.

## What I would do differently

- **Never chain a working-tree reset onto a measurement.** A timing command ended with
  `git checkout -q -- .` to tidy up after a build. It would have discarded the uncommitted
  performance work. The agent's permission check blocked it. `site/` is gitignored, so there
  was nothing to tidy. Measure in a scratch copy, and keep destructive git commands out of
  convenience chains.
- **Count before stating a number.** The first review said the docs had three Mermaid
  diagrams; there were five. A `git grep` takes seconds and the number went into a finding.
- **Run an automated accessibility scan twice before reporting "needs review".** The first
  axe-core pass returned 2,882 colour-contrast nodes to review on 24 pages. A second pass, and
  the contrast rule run alone, returned none. The most likely cause is scanning while the
  browser pane was still opening. Report the reproducible result and say which run was dropped.
- **Use absolute paths for anything shared between steps.** The temporary directory differs
  between a sandboxed and an unsandboxed shell, so a server started in one could not find a
  build made in the other.

## Technical lessons

- **Prose boundaries need a test that tries to cross them.** Three boundaries were stated in
  docs or docstrings but not enforced:
  - the build copied all of `media/`, so an image on a pending record was published;
  - `software-update` wrote any path a release listed, including `.git/hooks` and `..` paths;
  - a peer manifest's `repository` became a link without a scheme check, so `javascript:`
    passed.

  Each now has a test that attempts the crossing.
- **Tests can encode a bug.** Ten tests ran `approve` and `reject` without a reviewer, so recording
  the reviewer as "unknown" was part of the expected behaviour. Requiring a name broke
  them, which is the point. One MCP test checked JSON indentation rather than content.
- **A fallback that never runs is not tested.** `check-links` crashed with `NameError` on any
  machine without curl, because every machine that ran the tests had curl. The new test hides
  curl.
- **A guard that has never fired may be unable to fire.** `git diff --cached --quiet` after a
  fresh `git init` compares against an empty tree, so "no changes" was impossible. Comparing
  `git write-tree` with the published tree works only because the build is deterministic;
  two byte-identical builds are what make the skip safe.
- **Stripping image metadata can change the picture.** Removing EXIF from a rotated JPEG turns
  it sideways. Refusing that file, and WebP with metadata, is simpler and safer than rotating
  pixels without a dependency.
- **Output is tokens.** The full suite printed 321 lines when it passed. `-b` hides output from
  passing tests: 5 lines, about 4.5k fewer tokens per run for an agent told to test before
  every change.
- **Sleep and imports dominated small costs.** The link tests spent most of 5.7 s in retry
  back-off; mocking the sleep took them to 0.2 s, and the suite went from 14 s to about 4 s. The
  build imported the HTTP stack it never uses. With that import deferred and guide series
  counted once, a build takes about 0.17 s, down from about 0.29 s.
- **The 3.9 floor was checked by grammar first, then by running.** Python 3.9 is not
  installed here. The changed files parsed with the 3.9 grammar and used no 3.10 APIs; the
  pull request's CI run then passed 320 tests on CPython 3.9.25.
- **A push run and a pull request run can disagree on the same commit.** The push run used
  the branch's own `ci.yml`, which still asked for 3.9 on `ubuntu-latest` (now 26.04, with no
  3.9 build), and stopped before any test ran. The pull request run used the merge with `main`,
  which already ran 3.9 on 24.04, and passed. Read which run failed, and why, before
  touching code; here the fix was merging `main`, not changing the tests.

## Governance and process

- **A review decision now needs a named person.** `approve`, `reject` and `review-source`
  refuse to run without `--reviewer` or `$OLN_REVIEWER`, as GOVERNANCE.md already required.
  `annotate` and `reconcile --by` still default to "unknown"; that was left for a separate
  decision.
- **Public claims must match evidence.** Every page footer said "Automated checks pass", but no
  CI job runs an accessibility check. It now states the target and that no conformance claim is
  made. The axe-core result is recorded in STATUS, with what it does not cover.
- **Generic recipes need checking for fit.** A verification recipe written for another project
  did not match this one. Its one transferable idea, verify as a fresh consumer, did.
- **The previous lesson was applied.** The earlier lessons file asked for a branch check at
  each phase boundary. Each commit on this branch is guarded by one.

## Open at wrap-up

- The branch is open as pull request 9 and not merged. Its CI passes on 3.9 and 3.12.
- Mermaid titles and descriptions follow the documented syntax but were not render-checked.
- Manual accessibility testing (keyboard, screen reader, forced colours, zoom) is still
  outstanding for every page.
- Deferred, each needing an owner decision or network access:
  - the README and charter describe different scopes, and recent features ran ahead of
    Principles 2 and 9;
  - AI disclosure is uneven (a question, not a confirmed problem);
  - the licence is AGPL-3.0-only, which may be deliberate;
  - a command that prints the STATUS table;
  - keeping the handover to current state only;
  - header-only link checks and conditional (ETag) source requests, which need network to
    measure;
  - possible double CI runs on pull requests;
  - caching `safe_url` results and MCP record loads;
  - shorter topic-page cards as the record count grows;
  - `core/template.py` says Python 3.10+ while the floor is 3.9.

## Checklist for the next session

1. `git status`, the current branch and `origin/main` before changing anything.
2. `python3 -m unittest discover -s tests -b`, `validate`, `build`.
3. After merging this branch, confirm that a docs-only push to `main` does not redeploy.
4. Attach a test image with `attach` and confirm the stored file has no location data.
5. Run measurements and any destructive cleanup only in a scratch copy.
