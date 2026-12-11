# 26. Claim review is its own axis; evidence revalidation flags rather than invalidates

Date: 2026-12-09
Status: proposed (owner review pending)

## Context

ADR 0004 separated publication approval from record verification. ADR 0009 attached evidence to a
claim and left two limits: a claim has no status of its own, and a record's verification does not
expire when its sources change. ADR 0024 made claims addressable but deliberately refused to
inherit verification. The result is honest about the record and silent about the individual claim:
a reader cannot tell whether anyone checked a claim, who checked it, how, or whether the source
still says what the evidence quotes.

The Research Archive Template makes three distinctions OLN lacked: a point is not checked because
it was extracted; a fact is not verified because a source exists; and a changed source makes a
point stale without making the earlier copy disappear. Those are useful. The upstream tools and
schema are not required to get them.

## Decision

1. **A claim carries its own review.** `claims[].review` has `status` (`unreviewed`, `confirmed`,
   `qualified`, `challenged`, `rejected`), `method` (`person`, `deterministic-software`,
   `ai-assisted`, `other`), `independent`, `by`, `at`, `note`, `limitations`, `source_revision`
   and an optional `question`. `qualified`, `challenged` and `rejected` require a note.
2. **History is append-only.** A replaced review moves to `claims[].review_history` with
   `replaced_at` and an optional `reason`.
3. **Review is not revealed by approval.** The claim index never inherits the record's
   `verification` or `review_status`. An approved record can hold an unreviewed claim, and the
   claim index and page say so.
4. **A blind packet precedes the review.** `review-packet` gives the claim, its evidence,
   quotations, source revisions, question and limitations, and deliberately omits the record
   summary, notes and earlier reviewer conclusions.
5. **A second model is not a second reader.** An `ai-assisted` review is recorded as such and is
   not independent by default. Deterministic software may confirm a mechanical property; it may
   not confirm truth.
6. **Evidence carries provenance and revalidation state.** Optional fields: `quote`, `locator`,
   `accessed`, `content_hash`, `last_checked`, `retrieval_status` and `revalidation`
   (`unchanged`, `evidence-intact`, `source-changed`, `passage-changed`, `passage-removed`,
   `source-unavailable`, `source-gone`, `contradiction-found`).
7. **Revalidation flags; it does not rewrite.** `revalidate` makes one conditional request per
   distinct URL, compares a content hash and the recorded passage, and writes a report of affected
   claims. It never edits a record. A temporary failure, a refusal or a rate limit is
   `source-unavailable` and never a change. A changed source does not invalidate every claim.
8. **Review and revalidation go through the update path.** On an approved record they are staged
   as `claims`/`evidence` changes and require the normal approval. On a pending record they are
   written directly.
9. **No facts database.** A checked claim is not a global fact. A report cites claims and evidence;
   `check-reports` validates mechanically against them.

## Consequences

- Record and claim pages show review state, method, independence, quotation, source revision and
  revalidation. A reader can see the difference between "approved", "verified" and "reviewed".
- The schema is extended additively. Existing records remain valid; absent review means
  `unreviewed`, absent revalidation means `not-revalidated`.
- `claims.json` and the MCP bundle carry the new fields; both local and remote servers are updated
  together and the fixtures are regenerated.
- The staged-update content hash now covers `claims` and `evidence`, so a claim review cannot be
  applied to a published record without review.
- Revalidation is an opt-in network action, not a build step. It is proportionate and cached; it
  is not scheduled.
- The corpus has no approved challenge evidence, so the review state will show many unreviewed
  claims. That is a research task, not a schema defect.

## Rejected

- Inheriting record verification for a claim: convenient and false.
- A new facts table or a global claim store: a second source of truth, and a schema OLN does not
  need.
- Replacing evidence on recapture: destroys the earlier record and the reason for the flag.
- An LLM deciding whether a page changed: non-deterministic, unexplainable and unnecessary.
- Treating an AI agreement as independent verification: the same failure modes, the same text.

## Limits

A review is one reviewer's judgement at a recorded revision, not a certification. A matching
quotation does not make the source correct. Revalidation does not detect new contradictory
evidence by itself; that is research. The 30-day default is a proportionate schedule, not a claim
that a source cannot change in between.
