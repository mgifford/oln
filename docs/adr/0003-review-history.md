# 3. Review history is append-only and recorded in the record

Date: 2026-11-29
Status: accepted

## Context

`review_status` was a single mutable string. Approving a record erased the fact that it
had been pending, who approved it, when, and on what basis. The governance text requires
human accountability, and the brief requires distinguishing a source's claims from
reviewed conclusions.

## Decision

Every review decision appends an entry to `review_history` with `status`, `at` (ISO date),
`by` (reviewer name, defaulting to `$OLN_REVIEWER` or `unknown`) and an optional `note`.
The current `review_status` must equal the latest entry's status. `approve` refuses to act
on a record that fails validation, is not public, or has no summary, and it supports
`--yes` for non-interactive use plus `--note` and `--reviewer` so the history is meaningful.

## Consequences

- A record's public status always has a recorded human decision behind it.
- Approval cannot be anonymous by accident: the history shows `unknown` rather than
  implying a person reviewed it.
- Rejecting is not yet exposed as a command; the field accepts it and the validator checks
  it, but only `approve` writes history today. Deferred to the next slice.
