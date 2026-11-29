# 4. Evidence and verification are separate from publication approval

Date: 2026-11-29
Status: accepted

## Context

Every record carried `review_status`, and all 34 records were `approved`. The page displayed
"Status: approved" beside the claim, and no record carried evidence. A reader could not tell
whether a claim had been tested or simply published, and the strongest reading of the site
implied verification that did not exist. This is the misalignment the November audit ranked
first.

## Decision

Two independent questions, two fields:

- `review_status` answers "did a person allow this text to be published?"
- `verification` answers "how far has the claim itself been checked?" with `unverified`,
  `partially-verified` or `verified`. Absent means `unverified`.

`partially-verified` and `verified` require at least one evidence item **and** a
`verification_note` saying what was and was not checked. Evidence items carry a closed type
(`standard`, `research`, `primary-documentation`, `professional-assessment`,
`lived-experience`, `practice-guidance`, `manual-at-test`, `automated-test`, `experiment`) and
a stance (`supports`, `challenges`, `informs`), plus a limitation that must be stated where
one exists.

The site renders verification in the record metadata, a "What supports this" section listing
each item with its stance and limitation, and — for unverified records — the sentence
"Approval means a person published this text; it does not mean the claim was tested or
verified."

## Consequences

- No record claims more certainty than its evidence. Unverified is the default and is shown,
  not hidden.
- `verified` is hard to reach: it needs evidence and a note, and the validator refuses the
  record without them, so the build fails closed.
- Evidence types are closed, so a new kind of evidence requires a deliberate schema change
  rather than an ad-hoc string.
- Verification is exported in `resources.json` alongside approval, so a consumer sees both.
- Three records were seeded through the staged-update workflow, so the change is visible in
  each review history rather than applied silently.

## Limits

Verification is a maintainer judgement recorded against evidence; it is not an independent
certification. The schema cannot prevent an inflated self-assessment, which is why the note
and limitations are required. There is no expiry: a verified record does not become
unverified when its sources change, and connecting source-change alerts to verification state
is still open work.
