# Session hygiene lessons — 2026-12-16

Short lessons from closing the documentation session while another session was active in the
same checkout. They are about working in a shared repository, not about OLN's knowledge model.

## What happened

- A second session was editing `core/`, `schemas/` and a new `docs/audit/` file in the same
  worktree while this session was recording the concurrent-session warning.
- The checkout was on a local branch whose tree matched `origin/main` but whose commits were not
  ancestors of `origin/main` (the wind-down work had been merged as PR #144).
- The local working tree therefore contained both this session's handover edits and the other
  session's uncommitted code changes.
- The two private notes for Dan were still in `local/`, gitignored, waiting for Mike to extract
  them.

## Lessons

1. **Check `git status` before every commit or push.** In a shared directory, a clean status at
   the start of a session does not mean it is clean later. Other sessions can add files while you
   are drafting documentation.
2. **Never commit wholesale from a shared worktree.** Stage only the paths this session changed.
   `git add -A` or `git commit -a` would have committed another session's unfinished code.
3. **Compare trees, not branch names.** `git diff origin/main..HEAD` was empty even though the
   branch was two commits ahead and one commit behind in ancestry. The content was already on
   `origin/main` via PR #144. Checking the tree avoided a pointless push or a misleading report.
4. **Push from a temporary worktree based on `origin/main`.** This keeps the shared worktree,
   its branch and the other session's uncommitted changes untouched while producing a clean
   fast-forward commit for `main`.
5. **Do not clean another session's directory.** Only `/tmp` clones and a temporary worktree
   created by this session were removed. Existing `.claude/worktrees/`, `/tmp/oln-*` worktrees,
   branches, stashes and `local/` files were left alone.
6. **Private notes are not pushable and not documentation.** A gitignored file cannot be sent by
   `git push`; that does not make it safe to copy into a public record. The extraction belongs to
   Mike.
7. **Record the note before cleanup, then verify the commit contains only the intended files.**
   A docs-only commit should show `HANDOVER.md`, `docs/HUMAN-TODO.md`, the dated handover note and
   this lessons file, nothing else.
8. **Do not touch the branch pointer in a shared worktree.** Resetting or merging the checked-out
   branch to tidy the local view could disturb another session's work. Pushing the clean commit to
   `origin/main` is enough; the local branch can catch up later.

## What was cleaned

- Temporary clones and test tooling created during earlier review:
  `/tmp/research-archive-template`, `/tmp/mcp-dojo`, `/tmp/profile-validate`.
- The temporary push worktree created for this commit (removed after the push).

Not cleaned, because they belong to other sessions or to Mike:
`.claude/worktrees/*`, `/tmp/oln-*` worktrees, other local branches and stashes, and the two
private notes in `local/`.

## Limits

This was a documentation-only session. No tests or builds were run as proof of the lesson; the
lesson is about git and workspace hygiene. The other session's work was not reviewed, committed
or pushed here.
