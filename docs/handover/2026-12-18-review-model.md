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

## State

- The checkout is `main` at `c7f85f6`, fast-forwarded after the old
  `feat/external-knowledge-collections-main` checkout was found to track an obsolete remote
  branch. The review-model change is uncommitted in the working tree.
- 201 public approved records: 89 human-reviewed and 112 listed without a recorded human
  review. 0 pending records; 2 staged source updates. The two collection metadata entries
  remain pending.
- No record, evidence item, review was approved, no staged update was applied, and nothing
  was pushed or deployed.

## What remains

The two staged updates and the optional human reviews are opportunities, not debt. The
site/Worker deployment state was not refreshed in this session. Older open decisions in
`docs/HUMAN-TODO.md` remain available; they are optional review work.
