# Lessons learned: winding down, 2026-12-13

This file closes the active phase that ran from 2026-12-01 to 2026-12-12. It does not repeat the
dated lessons files; it pulls out what they say more than once, adds what the wind-down itself
showed, and says what to change if the work restarts. The dated files remain the record and are
listed at the end.

Evidence: `main` at `7bc06d1`, the nine dated lessons files in `docs/audit/`, the nine dated notes in
`docs/handover/`, `docs/HUMAN-TODO.md`, GitHub pull request and branch state, and checks run on
2026-12-13 against the published site and the remote MCP server.

## The project in numbers

| | 2026-12-01 | 2026-12-13 |
|---|---|---|
| Knowledge records | 52, all approved | 172: 155 approved, 17 pending |
| Approved records marked `needs_review` | none recorded | 66 |
| Tests | 322 | 636 |
| Latest pull request | 11 | 143 |
| Commits on `main` since 2026-12-02 | | 337 |
| Open items in `docs/HUMAN-TODO.md` | file did not exist | 19, none closed |
| Dated lessons files / handover notes | 2 / 1 | 9 / 9 |

## The main lesson: review capacity set the pace, not build capacity

Agents added records, tools and documentation far faster than one person could review them. By the
end, 66 approved records carried `needs_review`, 17 records were pending, and all 19 human tasks
were open. The 2026-12-11 STATUS counted 0 verified records.

The rule that a model must not approve records, supply evidence or tick a human task held
throughout. That was right. But it means agent effort spent on intake grows the queue, and agent
effort spent on review tooling (batch review, review packets, the review log, review on a flight)
makes review cheaper without shrinking the queue. Only a person's time does that.

**If the work restarts, cap intake to review capacity.** For example: no new pending records while
more than a set number of approved records carry `needs_review`, and no new feature while
`docs/HUMAN-TODO.md` has more than a set number of open items.

## Lessons that recurred

Each of these appears in four or more dated files. Writing the lesson down again did not stop it
recurring; a mechanical check did, where one existed.

1. **Check the branch, the tree and the pull request state at every phase boundary.** This appears
   in seven files (2026-12-01 twice, 12-02, 12-04 terminology, 12-05, 12-07, 12-08). It recurred
   anyway: on 2026-12-07 work on a merged branch "repeated the morning's lesson". What worked was a
   branch-name guard in the same command as each commit. The wind-down found the residue: 18
   remote work branches, 11 worktrees besides the main checkout, 4 branches each holding a commit
   made after its pull request merged, a backup branch that never had a pull request, and one
   worktree with an uncommitted apply of four updates.
2. **Merging, publishing and approving are three different states.** This appears in four files
   (12-02, 12-04 terminology, 12-05, 12-08). Records were merged as pending, published with
   `needs_review`, and in both cases still unreviewed. "Looks good" in chat is not an approval
   either.
3. **Merged is not deployed, and deployed is not verified.** This appears in four files (12-01,
   12-05, 12-07, 12-08). The site deploys on every push to `main`; the MCP Worker does not. On
   2026-12-13 the Worker served current content but not the current tool contract (no `compact`
   bundle), which neither the 12-11 note nor STATUS described.
4. **Counts drift within a day; state the commit you measured at.** This appears in five files
   (12-01 twice, 12-02, 12-05, 12-08). At this commit rate a status table was stale within hours.
   On 2026-12-13 STATUS still said 142 approved and 30 pending (measured at `2e18fb6`), and the
   handover said the Worker's content was behind when it no longer was.
5. **A green check is evidence about the method that produced it.** This appears in four files
   (12-01 review fixes, 12-05, 12-07, 12-09). Tests encoded a bug and a page layout; string
   assertions could not catch a runtime loop; a push run and a pull request run disagreed on the
   same commit; a green pull request did not mean the scheduled check would pass.

## What worked and should be kept

- **A deterministic build with a content-hashed snapshot.** Because the snapshot id is a hash of
  the published resources, the wind-down verified the live site and the remote MCP server with
  two requests: both served `6babe5d6df3a.e70db27fb7d7`, the same id as a local build of `main`.
- **A written human boundary.** `docs/HUMAN-TODO.md` says what an agent must not do, staged updates
  keep approved records immutable, and no session approved its own work.
- **A failing test before each fix,** and checks run from a fresh copy of tracked files.
- **Asking the owner's questions together, early,** so the work did not stall on them one at a
  time.

## What to change if the work restarts

- **Keep one list of rules, amended in place, and use dated files only for events.** Nine dated
  lessons files repeated the same five lessons. A short rules list that a session reads at
  start, and that grows only when a lesson is new, would have been read more and written less.
- **Put the branch and pull request check in a script, not in prose.** A preflight that prints
  the branch, whether it is merged, and whether the tree is clean before any commit or push would
  have caught most of item 1 above.
- **Close the branch and worktree in the same step as the merge.** Leaving them for later produced
  the residue the wind-down had to sort.
- **Finish the deploy, or say in the same pull request that it is not done.** A contract change
  that needs a Worker redeploy should not merge silently.

## Lessons from the wind-down itself

- **"Not an ancestor of `main`" does not mean "not on `main`".** Squash merges and rebases leave
  branch commits that git reports as unmerged. Of the 5 remote work branches git called unmerged, 4
  had a merged pull request and the fifth was a backup. Each held one extra commit. One was
  already on `main` exactly. Three had a commit with the same subject on `main`, and the fourth's
  change (a type filter on the search page) came back in a later commit with a different subject
  (`bc306cf`). Most of their sampled lines were present. Check the pull request's merged
  head and the content before deleting or resurrecting anything.
- **Uncommitted work can be a superseded duplicate.** The 8 changed files in the `oln-approve`
  worktree all differed from `main`, which looked like lost work. Compared field by field, every
  content field matched `main`; only timestamps differed. Compare the fields that changed, not
  whole files.
- **A handover can go stale in the direction of good news.** The Worker had caught up on content
  without the note saying so. Re-check open items before carrying them forward, not only before
  closing them.

## Where the detail is

- `docs/audit/2026-12-01-lessons-learned.md`: graph, guides and the first deploy.
- `docs/audit/2026-12-01-review-fixes-lessons.md`: security and performance fixes.
- `docs/audit/2026-12-02-lessons-learned.md`: rendering skills, pinned revisions, the human TODO.
- `docs/audit/2026-12-04-govstack-lessons.md` and `2026-12-04-terminology-lessons.md`.
- `docs/audit/2026-12-05-lessons-learned.md`: publication, review and workspace boundaries.
- `docs/audit/2026-12-07-lessons-learned.md`: merge order, interface, search and theme.
- `docs/audit/2026-12-08-lessons-learned.md`: verification, licences, release boundaries.
- `docs/audit/2026-12-09-lessons-learned.md`: link checking and link rot.
- `docs/handover/2026-12-13.md`: the resting state and what is still owed.
