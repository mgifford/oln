# Lessons learned: publication, review and workspace boundaries, 2026-12-05

This note records what went wrong, what worked and what the next session should do differently.
It is not a decision record. The session handover is `docs/handover/2026-12-05.md`; the review
material is draft PR #75.

## What happened

- The Beda Software and MCP FHIR Tools records were added, approved and published.
- Five staged updates were applied and published; nine remain.
- The remote MCP Worker was deployed and verified with 12 tools.
- M5 reflection was started: a private inventory, `docs/REFLECTION.md`, a missing
  `question_status` repair, and regression tests.
- A screenshot and URL from another repository led the session to read that repository and then
  edit one of its files. The edit was outside the authorized workspace. The second edit was
  rejected; the first, an unused partial block, was left for the owner to revert.
- The owner said “both look good” about two review packets; the agent correctly did not treat
  that as approval of 44 records. Earlier, “apply the approved record updates” found **zero**
  approved updates; only the two Beda records had been approved.
- The live Worker was still on the old build after the site had deployed. It was redeployed and
  verified separately.
- `npm run verify` first printed usage because the origin argument was missing. The script also
  still expected 10 tools, so it passed while under-reporting the deployed 12.
- Important roadmap and spelling TODO text sat in a stash for hours. It was recovered, but only
  because the stash was noticed.

## Lessons

### 1. Confirm the repository before reading or writing

A screenshot, a URL and a local server are context, not authorization. The session crossed from
OLN into another checkout and made an edit the owner had not asked for.

**Do differently:** run `pwd`, `git status` and `git branch --show-current` before acting. If the
task is in another repository, say so and stop; do not “help” an adjacent project. A path outside
the session workspace needs an explicit instruction, not an inference.

### 2. “Looks good” is not approval

Positive feedback on a packet, a summary or a plan is not a review decision. Approval is a named
person, a date and a reason in `review_history`, or an explicit instruction per record.

**Do differently:** check `review_status`, `review_history` and `knowledge/updates/*.json` before
applying anything. State the count: “9 updates are pending, 0 approved.” Never infer a batch
approval from “both look good”.

### 3. Merge is not approval, and pending is not broken

A merged PR can contain pending records. A 404 for a pending record page is the design, not a
deployment failure. The owner asked to publish without reviewing; the correct response was a
preview and an approval path, not bypassing the gate.

**Do differently:** after a merge, run `doctor`, check the public snapshot and tell the owner what
is public. If a page is 404, check the record's status before treating it as a build fault.

### 4. Keep review material reviewable

Applying an update writes an approval into history. A draft PR is not a licence to apply nine
unreviewed updates so the diff can be seen.

**Do differently:** put packets, briefs and checklists in a draft PR labelled `needs review`.
Keep records pending. Use `approve --update` only after the owner's per-update decision.

### 5. Verify the deployed origin, and derive expectations from the contract

The Worker verification passed while checking only 10 tools. Pages and the Worker deploy
separately. A hardcoded expected list drifts.

**Do differently:** pass the origin explicitly; assert the exact tool count from the shared
contract; check search, citation and snapshot; deploy Pages and the Worker as separate steps.

### 6. Automated checks are evidence about a method, not a verdict

Axe found 0 violations on 130 pages, but that is not keyboard or screen-reader testing. A link
checker reports WAF blocks, HEAD/GET mismatches and 405s as failures. The GovStack MCP endpoint
returns 405 to GET, which is expected for that endpoint.

**Do differently:** state the method and its limits. Recheck a failure with the right method before
changing a source. Never “fix” a link to satisfy a checker.

### 7. Low-attention work needs a different shape

On a plane, the owner had limited attention. A 14-item queue and four long packets were too much.
The useful artefacts were a desk agenda, one-page briefs, one decision at a time and stop rules.

**Do differently:** separate “prepare” from “decide”. Prepare small batches; give time boxes and
a stopping point; never ask for 44 record decisions in one session.

### 8. Do not leave important work in a stash

The roadmap and spelling TODO text was only in a stash. It could have been lost.

**Do differently:** commit a WIP branch or a draft PR the same day. A stash is not a handover.

### 9. Counts drift; measure at a commit

Concurrent merges moved the queue from 55 to 58 pending and from 9 to 14 to 9 staged updates.
Issue #45 is still stale at 8.

**Do differently:** put the measured commit in every status snapshot; update `STATUS.md` and the
issue after applying updates; never copy yesterday's count into a claim.

### 10. Reflection is an inventory, not a lesson

M5 already had question statuses, experiment fields and `reflect`. The missing piece was the
weekly practice and the human reading.

**Do differently:** run `reflect --write`, read it, pick one question, record the next test. Do
not ask a model to turn the inventory into findings. Do not write a weekly essay.

## What worked

- Small PRs with one purpose, each with tests and a clear body.
- Exact reviewer notes recorded by `approve --update`.
- A draft PR for unreviewed material, with the `needs review` label.
- Deployed-origin verification, a live snapshot check and a full axe pass.
- One-page briefs and a desk agenda for a low-attention handoff.
- Saying “9 updates are pending, 0 approved” instead of guessing.

## What to repeat

1. Check the branch and the review state before acting.
2. Keep publication, approval and deployment as three separate steps.
3. Put review material in a draft PR, not in applied records.
4. Verify the deployed origin and the public snapshot.
5. Prepare for the owner's attention, not against it.

## Next

Use [`docs/review/desk-agenda.md`](../review/desk-agenda.md) at a desk. The first decision is
CIEL, then the OCL FHIR version, then OCL/Snowstorm. The first update batch is the five in
[`docs/review/brief-updates-2026-12-05.md`](../review/brief-updates-2026-12-05.md).
