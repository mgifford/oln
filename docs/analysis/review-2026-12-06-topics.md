# Review: the 2026-12-06 topic update (commits b83aed8, 11d12d1, PR #91)

Reviewed 2026-12-07 against `main` at `fc47f22`. The change was made by another agent (Claude)
and merged.

## What it does

- Adds two topics to `config/topics.json`: `ai-commons` and `open-health-stack`, each with a
  description and neither marked `generic`.
- Stages topic-only updates for five approved records: `health-open-health-stack`,
  `gdhf-2026-ohs-foundation-session`, `ohs-foundation-repositories`,
  `gdhf-2026-ai-commons-day-two` and `who-smart-guidelines`.
- Leaves every record file untouched. Approved records change only through
  `knowledge/updates/`, which is the rule.

## What is right

- **The mechanism is correct.** No approved record was edited directly; all five are staged
  updates with a base hash and an origin line. This is exactly what the workflow asks for.
- **The descriptions are accurate.** `ai-commons` says the foundation's pillar and the AI Commons
  for Global Health "share a name and partners but are described separately" — the distinction
  the OHS record already makes.
- **Nothing is half-applied.** The commit notes that both topic pages stay empty until the
  updates are applied, and that is how the build behaves.
- `validate` reports 0 errors (1 accepted warning); 508 tests pass.

## What a reviewer should know

1. **Two applied update files were replaced, not archived.**
   `knowledge/updates/gdhf-2026-ai-commons-day-two.json` and `health-open-health-stack.json` were
   `status: applied` with `applied_at: 2026-12-05`; they are now `pending` topic-only updates.
   The record's `review_history` still records the 5 December decision, so nothing is lost about
   *what* was approved — but the staged wording that produced it is gone.
   This is a property of the tool, not of the agent: `core/updates.py` keeps one file per record
   (`knowledge/updates/<record-id>.json`), so staging again overwrites. Worth an issue: archive an
   applied update under a dated name, or add an `applied_history` list. Until then, applied
   updates are not an audit trail.

2. **`who-smart-guidelines` tagged `open-health-stack` is a stretch.** WHO is a non-voting
   observer on the foundation's board and the record is about WHO's own SMART Guidelines. A topic
   is a browsing path, not a membership claim, but a reader following `open-health-stack` will
   land on a WHO record that is not part of the foundation. Either accept that topics are loose
   associations, or use the record's `related` links for this and keep the topic to the three
   foundation records.

3. **Two narrow product topics exist now.** `open-health-stack` and `ai-commons` join 18 others.
   They will start with 3–4 records each. That is defensible — they are specific, which is what
   the retrieval amendment asks for — but product names as topics tend to multiply. The decision
   to keep them is the maintainer's.

4. **The five updates have not been read.** They are topic-only, so there is little to check; but
   until applied, the public site still shows neither topic, and the count is now 6 staged
   updates (these five plus the held `fhir-openehr-shared-vocabulary`).

## Recommendation

- Accept the topics.
- Apply the five topic-only updates when the queue next moves; they are low-risk.
- Decide `who-smart-guidelines`: keep the tag, or move the association to `related`.
- File the applied-update archival issue; it will bite again the next time an approved record is
  updated twice.
