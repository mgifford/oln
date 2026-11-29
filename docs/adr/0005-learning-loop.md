# 5. A question has a lifecycle, an experiment has a record, reflection is an inventory

Date: 2026-11-29
Status: accepted

## Context

The November audit found that OLN could capture and publish but could not show learning:
one research question, no experiments, and a `reflect` command that printed a list of
records. A question had the same status as any other record (`pending` or `approved`), so
"approved" said nothing about whether it was still open. An experiment could only be a
record with the word "experiment" in its `type`.

## Decision

- **Questions carry `question_status`**: `open`, `testing`, `answered` or `abandoned`. It is
  separate from `review_status` and only applies to records of type `question`. Changing it on
  a published question goes through a staged update like any other published change.
- **Experiments carry the fields needed to judge them**: `question` (the id of the question
  they investigate), `hypothesis`, `method`, `expected`, `observed`, `limitations` and
  `result` (`supported`, `refuted`, `inconclusive`, `incomplete`). They render as a
  definition list above the evidence.
- **`reflect` produces an inventory, not an interpretation**: records captured and updated
  since a date, staged updates, open and testing questions, incomplete experiments, tracked
  sources changed but not reviewed, and drafts not promoted. It states in its own output that
  it does not claim anything was learned.
- **Referenced ids must exist**: `related` and `question` are checked against the record set,
  so a link cannot dangle.

## Consequences

- The loop can now be traced end to end: a question is opened, an experiment points at it,
  the experiment records what was expected and observed, and answering the question is a
  deliberate state change.
- `answered` is a claim about the question, not about the answer's certainty; evidence and
  verification still apply to the experiment and to any record that states the answer.
- The first real loop was recorded about this node itself: whether its own pages pass
  automated checks. That is a narrow question with a reproducible method, chosen because the
  result could be measured rather than asserted.

## Limits

- `result` is the maintainer's reading of `observed`, not an independent judgement.
- Experiments do not store raw artifacts; they cite URLs and describe commands. A future
  change may attach the artifact, but only when one exists that can be published.
- Reflection is deterministic and cannot notice that a question is badly framed or that an
  experiment was poorly designed. Those remain human judgements.
