# Link-check and review-stream lessons — 2026-12-16

What closing the link-check thread and building the review streamline taught, after the
[2026-12-13 wind-down note](2026-12-13-wind-down-lessons.md) and the
[2026-12-16 session-hygiene note](2026-12-16-session-hygiene-lessons.md). Only what was new, or
recurred in a new way, is here.

## A staged fix does not move a check that reads records

`check-links` reads top-level `sources` and `evidence`; a staged update keeps its proposal under
`set_fields`. Twice a merged pull request was treated as clearing the check — the three link
corrections (#127), then the FDA path correction (#138). The FDA correction only cleared after
`approve --update` was run by hand, and that step was missing from the merge instructions.

**Rule:** instructions for any staged change include the apply step, not only the merge.
**Guard:** none for the gap. A check that reported "staged but unapplied" would close it; it has
not been built.

## A hash input list is part of the schema

Adding `claims`, `evidence`, `verification` and `verification_note` to `CONTENT_FIELDS` (`625f6ec`)
changed every record's `content_hash`, so every staged update's base became unmatchable and every
approval would have been refused as stale — although no record had changed. `updates` still
printed `[pending]`.

**Rule:** changing what is hashed re-baselines the outstanding bases in the same change.
**Guard:** `updates` prints `[stale]` when a base no longer matches, a comment at `CONTENT_FIELDS`
names the coupling, and `tests/test_updates.py` covers the display.

## A green workflow can mean the check found failures

`link-check.yml` succeeds whether or not links fail: it writes failures into the issue and exits
0. A green run with step 4 ("Report failures as one issue") present is a failing check. The
opposite misread also happened — a run was described as having closed the issue when step 5 was
skipped.

**Rule:** read the steps, not the badge. Step 5 ("Close the issue") is the only evidence of a
clean check.
**Guard:** none.

## A rolling issue closed by hand is renumbered

Closing #6 and #139 by hand made the next failing run open a new issue (#141, #145), because the
workflow looks for an *open* issue with that title. Each new number lost the comment history.

**Rule:** leave a rolling issue to its workflow; it closes itself on a clean run.
**Guard:** `.github/workflows/link-check.yml` closes only on a clean run.

## Runner blocks, not rot, dominated the failures

18 of 19 entries in `config/link-check-exceptions.json` are hosts reachable for a person and not
from GitHub Actions. The failures were the check's vantage point, not the web. One exception per
host converges slowly; a second vantage point is the durable fix.

**Rule:** an `unreachable` URL that resolves outside CI is a vantage problem, and the answer is a
second vantage point, not another exception.
**Guard:** none.

## Slow is not dead

`sparked.csiro.au` returned 200 in 18.8s and 34.5s against the workflow's 20s timeout, and the
checker's retry reused 20s, so a slow host could never pass.

**Rule:** a retry at the same limit cannot rescue a slow host. Timeouts now get
`max(3 × timeout, 45)` seconds on the second pass (#140).
**Guard:** `tests/test_links.py` covers the longer retry.

## Examples are part of the interface

Three command failures came from the examples rather than the code: an inline `#` comment was not
a comment in the owner's zsh, so `[pending]` was globbed and the command never ran; an `<ids...>`
placeholder was pasted literally; and `--class` was used before its pull request merged. The
zsh-comment point was already written in `docs/REVIEW-ON-FLIGHT.md`, and the examples still
carried inline comments.

**Rule:** commands written for the owner are copy-pasteable: real ids, no angle-bracket
placeholders, no inline comments, and a check that a new flag is on the branch before showing it.
**Guard:** none.

## Review batching works when the decision is recorded

The 2026-12-12 batch published 13 records with `needs_review` in one decision; `--class` and
`review-log` make that decision sampleable later; and the tiered note
([pending-2026-12-11.md](../review/pending-2026-12-11.md)) put effort where a wrong reading would
cost most. A week of per-item review pressure became one question about which records were safe
to publish unreviewed.

**Rule:** batch by class, label unreviewed content, and sample later rather than reading
everything now.
**Guard:** `review-log` shows the class of every decision and whether the record is still
labelled `Needs review`.

## A push after the merge is lost

One commit — the better `approve` error and examples (`d8756e4`) — was pushed about ten minutes
after its pull request merged, so it never reached `main` and was recovered later by cherry-pick.
The 2026-12-13 wind-down records the same pattern; this was one more instance.

**Rule:** push before asking for the merge, and confirm the head SHA that was merged.
**Guard:** none.

## What was left at the close

- One open pull request: #146, the `docs.scs.community` runner-block exception. Merging it and
  dispatching the link check closes #145.
- The human queue is unchanged: 17 unpublished records (11 Tier 2, 6 Tier 3), 66 published with
  `needs_review`, and the Worker deploy.
- The guards named above that do not exist yet: a "staged but unapplied" report, a second
  vantage point for the link check, and a check that new flags are on the branch before examples
  use them.
