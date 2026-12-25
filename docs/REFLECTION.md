# Weekly reflection

Reflection turns a week of activity into **questions**, not a summary. The `reflect` command
produces a deterministic inventory; it does not claim that anything was learned. The reading,
judgement and next question are human work.

Reflection is a weekly practice, not a milestone or a stage to start. Human review is optional
under [ADR 0027](adr/0027-optional-human-review.md); a week without a review is not a failed
week. Where a review does answer a question, record that as the week's question moved.
For the narrower "what deserves attention first?" list, use the read-only
[maintenance review](MAINTENANCE.md) command after the inventory; it does not replace this
reflection practice or add a scheduled job.

## Cadence

Run it once a week, on the same day, and keep the output private until reviewed:

```sh
python3 scripts/oln.py reflect --since 2026-12-01 \
  --write local/reflections/2026-12-05.md \
  --json local/reflections/2026-12-05.json
```

`local/` is gitignored. The report can name unpublished drafts, so it is not published as-is.

## What the inventory contains

- records captured and updated since the date;
- staged updates awaiting review;
- questions that are `open` or `testing`;
- experiments that are `incomplete` or `inconclusive`;
- tracked sources changed but not reviewed;
- drafts not promoted to records.

## Questions to ask of it

1. **What did we capture that we cannot yet judge?** Name the record and the missing source or
   decision.
2. **Which question moved?** If none moved, why not — was it badly framed, unowned, or waiting
   on access?
3. **Which experiment is still incomplete?** Is the next step a test, a source, or a decision to
   abandon it?
4. **Which source changed and was not reviewed?** Read it, or record why not.
5. **What did we avoid deciding?** This is the most useful question. A growing pending queue is
   an editorial choice, not a neutral backlog.
6. **What is the next question?** Turn an observation into a `question` record, or add an
   experiment with `hypothesis`, `method`, `expected`, `observed`, `limitations` and `result`.

## From inventory to learning

- A **question** carries `question_status`: `open`, `testing`, `answered` or `abandoned`.
  Changing it on an approved question goes through a staged update.
- An **experiment** points at a `question` and records the method and the result. The result is
  the maintainer's reading of `observed`, not an independent judgement.
- A **lesson** states what changed in practice. It is not a digest of the inventory.
- An **update** changes a published record. Reflection may reveal one; it does not authorise it.

Do not ask a model to turn the inventory into findings. It may format the inventory, find a
broken link or draft a question; a person supplies the interpretation and the review decision.

## First run

On 2026-12-05 the inventory since 2026-12-01 reported:

- 96 records captured and 3 updated;
- 14 staged updates at the time of the inventory; five were applied later that day, leaving 9;
- 19 open or testing questions;
- 1 incomplete experiment;
- 0 tracked sources changed but unreviewed;
- 5 drafts not promoted.

The first lifecycle repair was explicit: `occ-terminology-architecture` had no
`question_status`, so it was set to `open`. The default was already `open`, but the record now
states it.

See [ADR 0005](adr/0005-learning-loop.md), `docs/REVIEW-ON-FLIGHT.md` and the
`reflect` section of `docs/TECHNICAL.md`.
