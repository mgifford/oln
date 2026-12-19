# 27. Listing is the default; a full human review is optional

Date: 2026-12-18
Status: accepted (owner direction, 2026-12-18)

## Context

At `c7f85f6` this node has 201 approved public records. 112 carry `needs_review: true`;
89 do not. There are no pending records and two staged updates. One person maintains the
node, can review a handful of records a week, and may capture dozens in a week. Clearing
112 labels is neither likely nor a good use of that time.

The previous model, recorded in ADR 0023 and the wind-down lessons, made the review queue
the milestone and suggested capping intake to review capacity. It also used words that
made an unreviewed listing look broken: the command called it "review debt", the page said
"Treat it as a draft", the audience note called every exported record "Reviewed public
knowledge", and every record's metadata said "Status: approved".

Those are different facts, not one status. A short, source-linked listing is useful and
may be public before anyone has checked the source in depth. A full review is additional
work and should be visible as such. Neither is verification.

## Decision

1. **Listing and full human review are separate.** A **listed** record is public, has
   sources with positions, and has been approved for publication. A **human-reviewed**
   record additionally has a recorded decision that its sources, summary, licensing and
   sharing were checked. The public interface shows "not yet reviewed" or
   "human-reviewed" for that distinction, not the internal word "approved" for both.
2. **Review is optional.** An unreviewed listing is a normal public state, not a draft,
   a queue failure or a reason to stop adding sources. There is no cap on listing based
   on the number awaiting review. A person may review a small sample, a cluster or a
   single important record when it is useful; doing so is an elevation, not a duty.
3. **The existing field keeps its data meaning.** `needs_review: true` means no full human
   review is recorded. Approving the record again without the flag records that review
   and clears the label; it does not change the text or set `verification`. Records
   already approved without the flag retain their existing meaning. No record or review
   history is rewritten by this decision.
4. **The command reports possibilities, not debt.** `review` reports optional unreviewed
   listings alongside the two decisions that really do wait on a person: unpublished
   records and staged updates. `--sample N` offers a small reading sample; `--all` lists
   every unreviewed id. `--strict` exits 1 only for an unpublished record or a staged
   update, not for unreviewed listings.
5. **Review is still not verification, and publication still needs a person.** The
   publication gate in GOVERNANCE is unchanged. A person still approves publication and
   names themselves in `review_history`; a model still cannot approve or supply evidence.

This supersedes the parts of ADR 0023 that made clearing the review queue the milestone
and the wind-down lesson that would cap intake to review capacity. Those passages remain
the historical record. The rest of GOVERNANCE, including privacy, licences, AI disclosure
and the immutability of published records, is unchanged.

## Consequences

- 112 records stay `needs_review: true` after this change. No bulk edit is needed or
  wanted. A review clears one label when a person has actually done the checks.
- New listings can be published with `approve <id> --needs-review` in a batch and remain
  public unless someone chooses to review them.
- The homepage, record metadata, Markdown exports and search results use the review
  state rather than "approved" as a judgement about the content.
- Review tooling that assumes the queue must reach zero is no longer an operating rule.
  `review --sample` is the way to pick up a few records in a week without implying the rest
  are overdue.
