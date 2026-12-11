# Claim review and review packets

Publication approval answers "may this text be published?". Verification answers "how far has this
record's claim been checked?". Claim review answers a third question: "what happened when someone
tried to confirm, qualify, challenge or reject this specific claim?" The three are separate on
purpose (ADR 0004, ADR 0009, ADR 0026).

## The claim review object

A claim may carry `review` in `schemas/record.schema.json`:

```json
{
  "id": "gps-access",
  "text": "The GPS needs no SNOMED CT membership or affiliate licence.",
  "review": {
    "status": "qualified",
    "method": "person",
    "independent": true,
    "by": "Reviewer name",
    "at": "2026-12-09",
    "note": "The licence page says this for the International Edition; national extensions can differ.",
    "limitations": "Read the licence page only; no national extension was checked.",
    "source_revision": "2026-03-01",
    "question": "snomed-gps-licence-question"
  }
}
```

| Field | Meaning |
|---|---|
| `status` | `unreviewed`, `confirmed`, `qualified`, `challenged` or `rejected`. |
| `method` | `person`, `deterministic-software`, `ai-assisted` or `other`. |
| `independent` | `true` only when the reviewer did not extract the claim and worked from the evidence, not the author's conclusion. |
| `by`, `at` | Who or what reviewed it, and when. An anonymous review cannot be weighed. |
| `note` | Required for `qualified`, `challenged` and `rejected`. |
| `limitations` | What the review could not establish. |
| `source_revision` | The version of the source the reviewer read. |
| `question` | Optional record id of the question the review was answering. |
| `visibility` | `public`, `team` or `private` for the reviewer name, note and limitations. Default `private`: the status, method, independence and date are public, but a reviewer's words are not published unless explicitly made public. |

When a later review replaces an earlier one, the earlier object moves to `review_history` with
`replaced_at` and an optional `reason`. The history is append-only; editing a review in place
would erase a significant revision.

A claim's `review.status` is never inferred from the parent record's `review_status` or
`verification`. An approved record can hold an unreviewed claim, and the page says so.

## Recording a review

A review is a content change. On a published record it goes through the staged-update path; on a
pending record it is written directly, because nothing is published yet.

```sh
python3 scripts/oln.py claim-review <record-id> <claim-id> \
  --status confirmed --method person --reviewer "Reviewer name" \
  --independent --note "Read the passage and the licence page at the recorded revision." \
  --visibility private
```

The command refuses an unnamed reviewer and requires an explicit method. `--method ai-assisted` is
recorded as such; the site and the index say that a second model agreeing with the first is not
independent verification of correctness. `--status qualified`, `challenged` or `rejected` requires
a note.

## The blind packet

```sh
python3 scripts/oln.py review-packet <record-id> <claim-id>
python3 scripts/oln.py review-packet <record-id> <claim-id> --json
```

The packet contains:

- the claim text;
- the evidence attached to that claim, with the quotation, locator, source revision, access and
  last-check dates, revalidation state and limitations;
- the record's source positions and record-level verification;
- the question being investigated, if recorded;
- known limitations;
- review instructions and the limits of the packet itself.

It deliberately **omits** the record summary, notes, outcome and any earlier review note. The
point is to let a reviewer examine the evidence before seeing the author's conclusion. Use
`--include-prior` to add an earlier review note, and `--include-private` only when the reviewer is
authorised to see private evidence; the default omits it.

## Independence, honestly

- The extractor must not check their own claim under another name. A fresh reviewer, a person or a
  separate agent given only the claim and evidence, is a check; the same model re-reading its own
  output is not.
- A different AI model agreeing with the first is **not** sufficient evidence of correctness. It
  can catch a slip, but it shares the same failure modes and the same source text. Record it as
  `ai-assisted`, not as `person`.
- Deterministic software can confirm a mechanical property (a quotation exists, a number matches,
  a hash is unchanged). It cannot confirm that a claim is true or that a source is right.
- Where independent verification is unavailable, say so. `unreviewed` is a valid, visible state,
  not a gap to hide.
- Reviewer metadata is private by default. A review can confirm a claim and still keep the
  reviewer's name, note and limitations out of the public export; set `--visibility public` only
  after checking that the note is safe to publish.
- Consequential claims deserve a person and a second source. Routine resource discovery does not
  need the full packet; do not turn every contribution into an audit.

## What a review is not

A review is not a fact. A quotation matching its source does not establish that the source is
correct. A confirmed claim is one reviewer's judgement on the evidence at the recorded revision;
the evidence and the limitations travel with it so a later reader can disagree.
