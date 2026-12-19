# 23. The review queue is the milestone; weekly reflection is the practice

Date: 2026-12-05
Status: accepted (owner decision, 2026-12-05); narrowed by the amendment below

The review-queue milestone and the intake cap below are superseded by
[ADR 0027](0027-optional-human-review.md): listing is the default and full human review is
optional. This decision is otherwise kept as written.

## Context

Two current documents say different things about what comes next.

`docs/REFLECTION.md` and the 2026-12-05 handover put M5 first: pick one question, record what
would answer it. `docs/HUMAN-TODO.md` item 7 says the opposite: "The realistic next milestone
is clearing the review queue, not starting M5 reflection/questions, M6 multi-audience sharing
or M7 federation."

Both are describing different kinds of work with the same word.

- The queue is a **gate**. 58 of 145 records are `pending`, so the site, the graph and both MCP
  servers cannot see them: 31 GovStack, 13 terminology, 7 GDHF, 2 health, 5 others. Nine staged
  updates also wait. Every one needs a person to read a source before approval. Capability has
  run ahead of this, and it is the only thing that stops the node using what it already has.
- Reflection is a **practice**. The charter lists it as a function (item 4: "turning activity
  into questions, not summaries"; item 5: the question lifecycle), not as a stage. It runs
  weekly on the same day whether or not a milestone is open. Calling it "M5" made it look like
  a project to start, which is how the two documents came to disagree.

There is also an overlap the two documents missed: the first review block already contains the
decision that moves a question. The terminology packet asks for a decision on OCL and
Snowstorm, and it names the OCC question — `occ-terminology-architecture`, "Can OCC's
terminology layer be met by OCL, Snowstorm, or both?" — in the same list. Reviewing terminology
therefore advances the queue and the question lifecycle at once.

Principles touched: 5 (evidence-informed: an unreviewed record is not a finding), 9
(proportionate resources: review is existing work, not a new service), and 2 (personal
implementation first: the queue is this node's own material).

## Decision

1. **The active milestone is the human review queue.** No new capability block — not M5 as a
   workstream, not M6, not M7 — starts until the terminology and GovStack records have either a
   decision or a named deferral in `docs/HUMAN-TODO.md`, and the nine staged updates have each
   been applied, amended or rejected.
2. **Weekly reflection continues unchanged** as a practice: `reflect` on the same day, the
   inventory kept private, and the five questions in `docs/REFLECTION.md` asked of it. It is
   not a milestone and does not compete for the queue.
3. **The weekly question obligation is discharged inside review.** The first block that can
   answer a queued question does so — the terminology block answers `occ-terminology-architecture`
   — and the question's status is changed through the normal staged-update path. In a week
   where no review moves a question, the reflection records why rather than manufacturing a
   finding.

## Consequences

- PR #75 stays the vehicle. It is review material and may be merged as such; merging it does
  not approve a record or apply an update.
- No new records are drafted while the queue stands, except where a review needs one to hold a
  decision it cannot express otherwise.
- `docs/STATUS.md` is refreshed after each block, not after each push.
- The handover's "next M5 action" sentence is superseded by decision 3. The handover itself is
  a historical record and is not edited.
- `docs/HUMAN-TODO.md` item 7 stops being an open question once this is accepted; the milestone
  choice is made, and the remaining items there are review work, not sequencing.

## Acceptance

Accepted by the owner on 2026-12-05. The "What is next?" bullet in `docs/HUMAN-TODO.md` item 7
now points here, `docs/REFLECTION.md` says reflection is a practice rather than a milestone, and
the weekly question obligation is discharged inside review as decision 3 describes. The
remaining questions in item 7 — which cluster goes first, which staged updates to apply, and the
confidence gate — are review work, not sequencing, and stay open.

## Amendment, 2026-12-05

Decision 1 was written when the alternatives were starting M5, M6 or M7 as a workstream. Two
retrieval amendments arrived the same day and the owner directed them to proceed. The rule is
narrowed, not abandoned:

- The review queue remains the gate for **publication**. A capability merge publishes no record.
- Capability work may proceed in parallel when it is delivered in increments that publish
  nothing and do not depend on the queue clearing.
- A capability whose use depends on records that are still pending waits for the queue.

`docs/ROADMAP.md` records the resulting order: Track A is the gate, Track B is the parallel
capability work, Track D stays with the owner.
