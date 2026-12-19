# Handover: listing is normal, review is optional (2026-12-18)

Owner direction: this is a side project for keeping track of resources. One person cannot
review every source that arrives, may add dozens in a week, and can review a handful.
Human review should be an optional elevation, not a queue that has to be cleared.

## What changed

- [ADR 0027](../adr/0027-optional-human-review.md) records the new model. It supersedes the
  review-queue milestone and intake cap from ADR 0023 and the wind-down lessons.
- `review` now reports optional unreviewed listings separately from the two decisions that
  await a person (unpublished records and staged updates). `--sample N` offers a few records
  to consider, `--all` lists every id, and `--strict` counts only unpublished records and
  staged updates. It is no longer called "review debt".
- The public interface says "not yet reviewed" or "human-reviewed" rather than using
  "approved" as a content judgement. The public audience note no longer calls every record
  "Reviewed public knowledge". The note is now neutral rather than a warning.
- GOVERNANCE, WORKFLOW, HUMAN-TODO, AGENTS, STATUS and the record schema descriptions use
  the same distinction. Publication still needs a person; review is still not verification.
- 657 tests pass; `validate` reports 0 errors and the same 2 terminology warnings. The MCP
  fixtures were regenerated for the changed generated guidance.
- [The lessons note](../audit/2026-12-18-human-review-lessons.md) records what the change
  showed about review debt, labels, generated surfaces, data, branch ancestry and cleanup.

## State

- The review-model change is `9fb27e4` and is pushed to `origin/main`. The old
  `feat/external-knowledge-collections-main` checkout had tracked an obsolete remote branch;
  switching to `main` and fast-forwarding to `c7f85f6` lost no work.
- 201 public approved records: 89 human-reviewed and 112 listed without a recorded human
  review. 0 pending records; 2 staged source updates. The two collection metadata entries
  remain pending.
- Cleanup removed two clean worktrees whose commits are in `main`; 15 fully merged or
  patch-equivalent remote branches and 6 local branches; and added the local `.codex/` agent
  configuration to `.gitignore`. Four local branches and six non-main remote branches remain
  for their unique patches; the two older stashes remain because they have not been shown to
  be redundant. Private `local/` content was not touched.
- The `gh-pages` branch published the site from `9fb27e4`. The remote MCP Worker was not
  rechecked. No record, evidence item or review was approved and no staged update was applied.

## What remains

The two staged updates and the optional human reviews are opportunities, not debt. Older open
decisions in `docs/HUMAN-TODO.md` remain available; they are optional review work. The
remaining unique branches and stashes need a human decision before deletion.
