# Lessons learned: clinical terminology and handover, 2026-12-04

This note records what went wrong, what worked and what the next session should do differently.
It is not a decision record. The handover is `HANDOVER.md`; the research synthesis is
`reports/clinical-terminology-interoperability-2026-12-04.md`.

## What happened

- PR #43 (27 GovStack/health records) and PR #44 (source tracking, Indian clarification,
  implementation report, PR summary, EWARS todo) were merged while follow-up work was still being
  prepared. The follow-ups went into PR #46 (compliance list) and PR #48 (terminology).
- The workspace branch was switched from `terminology-interop` to local `main` during the work,
  which briefly made the new records look missing. Switching back restored them.
- Staging the Indian clarification replaced an **applied** update file for
  `gdhf-2026-ai-commons-day-two`. The applied evidence was re-added to the pending update so no
  content was lost, but the applied metadata was overwritten.
- The terminology research hit access limits: OCL exposes a CapabilityStatement but returns 403
  for CodeSystem/ValueSet; Snowstorm public endpoints return 423; LOINC returns 403 to the source
  checker; the unauthenticated GitHub API rate-limited a source dry run.
- OCL's own materials disagree on the FHIR version: the 2023 post says R4, the IG says R4B, and
  the QA CapabilityStatement says 4.0.1. CIEL's licence is stated as CC BY 4.0 by DPGA and the
  Global Goods Guidebook, but an older OCL wiki page has non-commercial wording.

## Lessons

### 1. Check the PR state before pushing follow-ups

A merged PR cannot receive new commits. PR #43 and #44 merged while the next commits were being
prepared; the branch kept the commits, but `main` did not. A new PR was needed each time.

**Do differently:** before pushing to a branch with an open PR, call the API or open the PR page.
If it is merged, open a new branch/PR for the remaining commits. Do not assume a green branch is
still under review.

### 2. Check the branch before editing

The workspace was switched to `main` externally during a long task. The new records were absent
from `main`, so a validation run saw 67 records instead of 139. The branch was intact.

**Do differently:** start every editing step with `git branch --show-current` and `git status`.
After a long gap, re-check. If records look missing, check the branch before assuming loss.

### 3. Staging an update is not additive

`updates.stage` writes one file per record. It replaced an applied update file, removing the
`applied_at`/`applied_by` metadata and the applied evidence list. The record content was safe
because the evidence had already been applied, but the update file's provenance was lost.

**Do differently:** inspect `knowledge/updates/<id>.json` and its `status` before staging. If it
is `applied`, preserve its `set_fields` (especially evidence) in the new pending update, or use a
different record-level change path. Do not stage on top of applied history without a plan.

### 4. `needs_review: true` publishes; a label does not

The field means "publish before the full review". It is not a "review later" flag. The owner
wanted the work pushed and marked, not published. The correct state was `review_status: pending`
plus a PR/issue label `needs human review`.

**Do differently:** for a review handoff, keep records pending and label the PR/issue. Use
`approve --needs-review` only when the owner explicitly wants publication before full review.

### 5. Merging records is not approving them

PR #43 merged 27 records into `main`, but they remained pending and invisible to the public site
and MCP. A merge is a code change, not a content approval.

**Do differently:** separate "merge the branch" from "approve the records". After a merge, check
`doctor` and the public MCP; do not tell the owner the content is live.

### 6. Source checking needs a token and patience

The unauthenticated GitHub API rate-limited a `check-sources --dry-run` with 25 errors. Those
errors were not broken sources. LOINC separately returned 403 (Cloudflare), so it was disabled.

**Do differently:** set `GITHUB_TOKEN` for source checks; treat rate-limit errors as retryable,
not as source failures; keep a `note` on sources that are intentionally disabled.

### 7. Public metadata is not public content

OCL's QA CapabilityStatement is public, but CodeSystem and ValueSet requests returned 403. The
metadata was enough to confirm the operations and FHIR version, but not to run them. Snowstorm's
public endpoints returned 423, so its operation list still comes from documentation.

**Do differently:** separate "metadata reachable" from "content executable". Record the access
condition and do not upgrade a documentation claim to a live-test claim.

### 8. Compatibility is not integration

OCL and Snowstorm look complementary, but no evidence was found of a direct production
integration. A community report says Bahmni used both separately. That is not server-to-server
integration.

**Do differently:** label the relationship "complementary" or "candidate", not "integrated",
unless a source shows the integration. Distinguish "used in the same application" from "used
together".

### 9. Licence layers must be separated

Open-source server licences (OCL MPL-2.0, Snowstorm Apache-2.0) do not grant rights to SNOMED CT,
GPS, CIEL, LOINC, ICD-11 or UCUM content. Several content licences use NoDerivatives terms that
constrain translations and national extensions.

**Do differently:** for every terminology, record the software licence, the hosted-service terms
and the content licence separately. Record the date read and the exact release. Do not resolve
contradictions (CIEL) by choosing the more permissive text.

### 10. Lead with the decision, not the chronology

The owner skims. A long narrative that arrives at "the PR is merged" or "the source is blocked"
at the end is easy to misread. The most important state, blocker and next action belong at the
top.

**Do differently:** first line = state/decision; then the evidence; then the detail. Use short
tables for branch/PR/validation state. Put the todo before the history.

## What worked

- The review-gated model held: nothing was approved or published, even when PRs merged quickly.
- The records were split into distinct entities (OCL initiative/toolkit/hosting, SNOMED
  International/CT/GPS/Snowstorm, CIEL), which exposed the licence and capability differences.
- The synthesis report and the accessible layered diagram made the ecosystem easier to explain
  than a directory of links.
- The OCC analysis was kept as a question and hypotheses, not a commitment.
- The source dry run and CapabilityStatement probe produced concrete limits instead of
  overclaiming.

## Open process questions

- Should `updates.stage` refuse to overwrite an applied update, or create a second file?
- Should a merged PR automatically close its branch, and should the agent check that before
  pushing?
- Should source checks cache GitHub metadata to avoid rate limits?
- Should `needs human review` be a repository label (it is) or a record field that does not
  publish?
