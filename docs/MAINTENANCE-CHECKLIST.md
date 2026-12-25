# One-page maintenance checklist

Use with [MAINTENANCE.md](MAINTENANCE.md). No automatic publication or approval.

## After a task or session

- [ ] Keep private reflection in the approved local store only if the owner asks.
- [ ] If asked for a public contribution, use `examples/end-of-task-reflection-prompt.md`.
- [ ] Name sources/revisions, what actually ran, observed results and limitations;
      disclose `assisted_by` only where known and authorized.
- [ ] Link the next experiment, issue or pull request. Never copy private paths or notes.

## After an event

- [ ] Complete [EVENT-CHECKLIST.md](EVENT-CHECKLIST.md).
- [ ] Write a synthesis only from sources that exist; keep plans versus observations and
      open questions separate.
- [ ] Archive the old synthesis and link supersession; do not rewrite approved text.

## Weekly or as appropriate

- [ ] Run `python3 scripts/oln.py maintain --since <date>` (read-only). Pick a few useful
      items; not every item needs action.
- [ ] Run existing `check-sources` only when choosing to inspect live changes; read the
      source and affected records before calling a change a finding.
- [ ] Review pending proposals through the normal gate; a pending lesson is not a lesson
      yet.
- [ ] Look for an existing issue/record before opening another. Link the upstream issue
      or PR in `next_steps` when there is one.
- [ ] If no evidence changed, record that briefly; do not fabricate a weekly insight.

## Monthly or as appropriate

- [ ] Re-check stale reviewed or high-impact guidance against its source revision.
- [ ] Update `config/how-oln-works.json` (or cite a dated review) if the capability table
      changed; keep unavailable and unverified status explicit.
- [ ] Curate or refresh a dated guide/learning synthesis and link older editions.
- [ ] Check that success signals have a denominator and limits; no adoption,
  productivity or training claims from counts alone.
- [ ] Keep incomplete phases labelled incomplete.

## Evaluate before merge or after a check

- [ ] Use an independent reviewer and the prompt in [MAINTENANCE.md](MAINTENANCE.md).
- [ ] Classify claims `confirmed`, `qualified`, `challenged` or `unknown`; record
      publication separately.
- [ ] State limitations, conflicts, URLs and accessibility checks; recommend
      merge/revise/hold. A human owner decides.
