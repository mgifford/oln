# Lessons learned: rendering skills, pinning revisions, and the human edge

Date: 2026-12-02. Covers reading Fabric, the skill guidance sheets (PR 13), the revision pins
(PR 14), the review scaffold and human TODO (PR 16), and the content merges that landed
alongside them (PRs 12, 15, 17). Evidence is in `docs/STATUS.md`, ADR 0017, the pull requests
and the git history.

## What worked

- **Researching before building.** Fabric was checked in its repository, not its reputation:
  268 pattern directories, 267 `system.md`, 27 with any README, no per-pattern author, licence,
  revision or evaluation field, MIT, and MCP only as a client. That made the feedback's
  "rudimentary overlap" precise: the useful borrow is distribution ergonomics, not crowdsourced
  prompts. The distinction kept the work inside the charter.
- **Render, don't install.** Sheets and a machine index with `installable: false`, no package
  format invented, the Agent Skills specification referenced instead. `site/skills/index.json`
  is a list of notes, not a registry, and says so.
- **Provenance over novelty.** The revision field, the source registry and the licence data
  already existed. The work was to render them and to ask for the one field that makes a sheet
  checkable — `sources[].revision` — with a warning, not an error.
- **The staged-update gate held.** Base hash, validation, a dated `review_history` entry and an
  `applied` marker. Applying the three pins in a throwaway copy first proved the pinned path
  and its 0-warning output before any real record changed.
- **An honest reviewer note.** "Agent baseline; no person has read the skill at this commit"
  went into `review_history`. The pin is factual, the limit is recorded, and the position text
  still says a maintainer review is needed.
- **Tests as the exclusion spec.** 34 new tests across the two PRs, including that pending,
  private and non-skill titles never reach `site/skills/`, and that no revision link is invented
  for a URL shape that cannot support one.
- **A human TODO that agents cannot tick.** The scaffold prepares the reading; `HUMAN-TODO.md`
  names exactly what a person must decide; AGENTS.md says not to touch it. The three skill
  records stay unverified, which is the honest state.

## What I would do differently

- **Assert every scripted edit, and do not edit a doc that another PR introduces.** A
  `str.replace` on the pins branch targeted a STATUS row that only existed after PR 13 merged.
  It silently did nothing, so `main` still said the skill records "do not carry" a revision
  after they did. The fix is in this wrap-up; the lesson is that scripted edits need an assert
  and edits that depend on another PR should wait for it.
- **Re-read the tree at every phase boundary.** Seven pending GDHF records appeared mid-session
  and `validate` reported nine errors that were not mine; later they were committed on another
  branch and merged as PR 12, and the files disappeared from the working tree. Recorded counts
  moved from 52 to 59 and back. Do not chase another session's validation errors, and take
  measured numbers at the end, from the commands.
- **Do not write an inventory claim from a shallow summary.** "The Mai collection has no
  evaluations" was written from the top-level tree; 9 of its 10 skills carry
  `evals/evals.json`. Check nested directories before a claim reaches a doc.
- **Verify a URL by its content, not its status.** A GitHub blob URL returned 503 to a plain
  request (bot blocking) while being valid. The contents API at the same SHA confirmed the file
  and its size. For GitHub sources, the API is the cheap check.
- **Batch the state pass.** Each of the three PRs left document drift — a stale STATUS row, a
  test count, an ADR sentence — because each was written before the next merge. One "state
  after the three" pass at the end would have caught them once.
- **Schedule the human step before shipping the tool.** The sheets shipped before anyone had
  written down what a reviewer should do. The TODO now exists, but a "read, no change" review
  still has no field.

## Technical lessons

- **`PUBLIC_FIELDS` is an export allowlist, not a rendering source.** It drops `review_history`
  and `annotations`, so skill sheets must read full records — the same reason guide editions do.
  Rendering from rows would have produced sheets with no approval date and no local readings.
- **A warning is the right pressure for provenance.** An unpinned skill can be published; it
  just cannot claim to describe a version. An error would have blocked three records that were
  otherwise sound.
- **Shared helpers before the second renderer.** Markdown escaping moved to `core/mdtext.py`
  when the sheet renderer appeared; importing it from `build` would have been circular.
- **Determinism is a design choice, not a default.** Site artifacts and worksheets carry no
  timestamps; dates live in the records, so regeneration does not churn diffs.
- **The record pin and the tracked-file revision are different things.** Zivtech's record pin
  is `f3493f7`; the `a11y-test` file this node monitors was reviewed at `d5fb7e5`. Rendering
  them as one number would have invented a claim; the worksheet labels each.
- **Tracked files make a better review target than a repo root.** Adding them to the worksheet
  came from noticing the registry already knew the file paths.
- **`installable: false` is not decoration.** It is the machine-readable version of the charter
  boundary, and it is the first thing a tool author will look for.

## Governance and process

- **The owner merges; the agent proposes.** PRs 13, 14 and 16 were merged by the owner at times
  of their choosing, which moved `main` twice under this session. Rebase, regenerate, re-verify.
- **Mechanical does not mean self-approving.** Applying a revision pin is routine, but it edits
  published records, so it waited for an explicit instruction and a reviewer note that stated
  the limit.
- **Human work is now a first-class artifact.** `docs/HUMAN-TODO.md` lists the three reviews
  with the specific questions, the pinned links and the closing commands. AGENTS.md, STATUS and
  `docs/SKILL-REVIEW.md` point at it.
- **Off-repo communication stays unsent.** The Fabric outreach note is a draft in
  `local/drafts/`, not an issue or a discussion. That was not asked for.
- **The charter boundary held.** No marketplace, no installation, no execution, no new skill
  format, no runtime AI.

## Open at wrap-up

- **Three skill reviews are open human tasks** (`docs/HUMAN-TODO.md`): `accessibility-skills`,
  `mai-skills`, `zivtech-skills`. Each needs a person to read the upstream at the pinned
  revision and decide whether the record's summary and position are honest.
- **No field for "read, no change".** A review that finds nothing to change cannot be recorded
  as a review; it closes by note. Deciding whether to add a `review_history`-only update is an
  ADR-sized question.
- **The skill records remain `unverified`.** The pins say which version was described, not that
  anyone vouched for it.
- **Manual accessibility testing is behind the build.** The axe run predates the four skill
  pages; they have not had a keyboard, screen-reader or forced-colours pass.
- **Fabric interop is documented, not exercised** against a real Fabric install. The outreach
  note is unsent.
- **Seven GDHF records are pending**, merged as content for review in PRs 12, 15 and 17. They
  are unpublished until approved.

## Checklist for the next session

1. `git fetch`, `git status`, current branch and `origin/main`; confirm whether a merge landed
   since the last count, and do not edit a doc another open PR introduces.
2. `python3 -m unittest discover -s tests -b`, `validate`, `build`, `doctor`.
3. Read `docs/HUMAN-TODO.md` before touching a skill record; if reviewing, read the upstream at
   the pinned revision, not the default branch.
4. Regenerate worksheets after any pin change: `python3 scripts/oln.py skill-review`.
5. Update STATUS last, from the commands, and assert every scripted replacement.
6. Delete merged branches and prune; leave other sessions' worktrees alone.
