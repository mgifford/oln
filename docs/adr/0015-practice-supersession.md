# 15. A practice is superseded by a new record, not rewritten; approval is delegated with a maintainer veto

Date: 2026-11-30
Status: proposed

## Context

Practices exist as records of type `practice`. The `relationship` vocabulary already includes
`supersession`, but a record says only that *something* is superseded: there is no link to the
practice it replaces, no reverse label on the old page, and no policy for who may declare the
change. The November audit listed "practice evolution / supersession" as the last learning-loop
gap.

Two rules are already in force: an approved record is not rewritten (a change is staged in
`knowledge/updates/`), and a reviewer must be named (`governance/GOVERNANCE.md`). The tension is
between letting a community move quickly and keeping one accountable decision-maker who can
stop a bad replacement.

## Decision

### Data

The **new** practice declares what it replaces:

```json
"supersedes": [
  {"id": "old-practice", "at": "2026-12-01", "note": "Replaced after the 2026 audit."}
]
```

- The old record is **not edited**. The builder computes the reverse edge from approved public
  records.
- Supersession is **record-level** for now. Claim-level replacement is a separate design.
- `note` is required when the new record is public; `at` is an ISO date; each target must exist.
- Self-reference and cycles are errors. A missing target is an error locally, but a **warning**
  for an imported record with `origin`, because a peer may not have sent the older practice.

### Rendering

- The old record keeps its page and its place in topic and index lists, with a **"Superseded"**
  label and a banner: "Superseded by *new practice* on *date* — *note*."
- The new record shows a "Supersedes" line linking the old practice.
- Where a chain exists, the banner names the direct successor; the full chain is shown as a
  list. Nothing is hidden.
- The site never deletes a superseded practice. Its history is the evidence that the community
  changed its mind.

### Approval: two lanes, one accountable name

| Lane | Examples | Who may approve |
|---|---|---|
| **Routine** | A new resource, practice or question | Any **reviewer** who is not the author |
| **Structural** | Supersession, governance, schema, licensing, AI policy | A **maintainer**, or two reviewers plus the objection window |

- No one approves their own content. A model never approves.
- Every approval records the reviewer in `review_history`.
- **Notification:** the maintainer is notified through the pull request (CODEOWNERS or a review
  request), not by blocking every merge. A weekly `reflect` digest lists new approvals and
  supersessions for a maintainer who was away.
- **Veto:** before publication, reject the record. After publication, stage an update that
  removes or replaces the `supersedes` edge, and record the reason. The history stays; nothing
  is deleted.
- **Objection window:** for a structural change approved by two reviewers, the maintainer has
  seven days to object. If no objection is recorded, the change stands. Afterwards, changing it
  follows the normal staged-update path. The window is a policy, not a permanent veto.

### Phasing

- **Phase A (this ADR):** the data model, validation, rendering, export and veto mechanics. Until
  roles and notification exist, supersession still requires **maintainer approval**, as it does
  today.
- **Phase B (follow-up):** add `config/roles.json` (`maintainers`, `reviewers`), make `approve`
  check membership, add CODEOWNERS, and implement the two-reviewer path and the seven-day
  window. Until then no new permission is granted.

### Federation and export

`supersedes` is exported and imported with the record. A receiving node keeps a dangling edge
as a warning until it has the older record; it does not invent a local target. Local
annotations stay local.

## Consequences

- One review, one new record, no double bookkeeping; the old practice remains citable and
  visibly superseded.
- Delegation removes the maintainer as a bottleneck for routine work while keeping a cheap,
  visible brake on structural change.
- Phase A is conservative: the data model ships first, permissions later, so the policy is
  reviewed before anyone gains authority.
- Because the old record is untouched, an incorrect supersession is corrected by a staged
  update and a recorded decision, not by rewriting history.

## Limits

- Supersession is a judgement by the reviewer; it is not verification that the new practice is
  better.
- Nothing detects that a practice has become obsolete, and nothing expires a supersession.
- Notification depends on GitHub or the weekly digest; a local-only node has only the digest.
- The seven-day window needs a scheduled check; Phase B must implement it rather than assume it.
- Cross-node supersession is advisory: a peer may reject the edge or not hold the old record.

## Implementation checklist

Update 2026-12-01: items 1-3 and 5 are implemented on the guide branch (schema and model,
validation, rendering, tests). Item 4 (CLI flags) and Phase B remain. The checklist below is
kept as written.

Not part of this ADR, and not started:

1. `supersedes` in `schemas/record.schema.json` and `core/model.py`.
2. Validation: existence, self, cycles, date, note, imported-dangling warning.
3. Build: reverse edge, banner, "Supersedes" section, list label.
4. CLI: `promote --supersedes ID` and `capture --supersedes ID`, with a note.
5. Tests: rendering, cycle, missing target, import, no mutation of the old record.
6. Phase B: roles config, `approve` membership, CODEOWNERS, window check.
