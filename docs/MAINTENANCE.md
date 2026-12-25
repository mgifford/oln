# Maintaining the learning commons

Maintenance is a small human-led loop, not a content factory. The aim is to keep the
public explanation honest, correct or supersede records with evidence, and reuse what
works. It is fine to report that nothing changed. Do not invent a weekly insight.

This guide links the existing routines rather than creating a second set of alerts:
[reflection](REFLECTION.md), [working with AI / review](REVIEW-ON-FLIGHT.md),
[source monitoring](FEDERATION.md), [claim review](adr/0026-claim-review-and-evidence-revalidation.md),
[the capture protocol](CAPTURE-AND-REUSE.md), [events](EVENTS.md) and
[community nodes](COMMUNITY-NODES.md).

## Cadence

- **After a substantial task or an agent session:** write a private reflection in the
  owner's approved local store only if asked; if the owner explicitly requests a public
  contribution, prepare the public-safe reduction. Use the
  [end-of-task reflection prompt](../examples/end-of-task-reflection-prompt.md). Link the
  next experiment or follow-up issue; do not publish the private notes.
- **After an event:** finish the event's [checklist](EVENT-CHECKLIST.md), write a
  synthesis from evidence that exists, record limitations and open questions, and link
  the follow-up issue or experiment. A planned event has no outcomes.
- **Weekly or when useful:** inspect existing source changes and pending proposals. Pick a
  small number of useful, evidence-backed items. Run the existing checks; do not add a
  new service or email.
- **Monthly or when useful:** revisit stale high-impact guidance, update the monthly
  public capability table in `config/how-oln-works.json` from checked evidence, and curate
  a dated guide or learning synthesis. Link older editions instead of rewriting them.

There are no new scheduled jobs, emails or automatic publication in this guide. A person
chooses whether to run a check, read a source, propose a record, and approve it.

## One command for the review list

```sh
python3 scripts/oln.py maintain --since 2026-12-18 --stale-days 180 --limit 25
# optional: --write local/maintenance/2026-12-25.md --json local/maintenance/2026-12-25.json
```

`maintain` is a **read-only** prioritised list built from existing signals:

- changed tracked sources (detected revision differs from the reviewed one);
- unavailable sources (a fetch failed: unknown, not a change) and evidence marked
  `source-gone` or permanently unavailable (removed, different from inaccessible);
- challenged or rejected claim reviews, open reconciliations and evidence whose source
  changed or contradicted a passage;
- staged updates and pending proposals (including a pending lesson);
- new observed experiment results since `--since`; and
- approved records whose last review is older than `--stale-days`.

It omits unchanged sources and already reviewed signals. It shows record IDs and URLs
(where a record is public), any existing issue/PR links found in the record text, and a
possible GitHub issue search. It never writes a record, changes source state, calls a
network, approves or publishes anything. A changed source is a review task, unavailable
is not removed, stale is not false and a pending proposal is not approved.

The command is a triage aid. Read the source and record, follow the existing issue/link,
then use the normal review path. Use `python3 scripts/oln.py check-sources` when you choose
to check live sources; `maintain` itself does not call the network. For long
source/video material, use the existing reports and source-change tools rather than
creating another firehose. `reflect` remains the weekly activity inventory; `maintain`
answers the narrower "what deserves attention first?" question.

## Success signals

Measured and published only with a date, scope, denominator and limits. These are signs of
useful learning, not vanity totals:

- a source-to-lesson chain with an explicitly recorded check;
- a practice reused in another task or node with an observation of what happened;
- a documented failed or qualified approach that prevents a repeated mistake;
- a disagreement resolved with evidence, or kept clearly open;
- an upstream contribution or link to the issue/PR that followed the learning;
- time needed to find a useful answer, measured on a defined task; and
- stale or unknown status kept visible instead of being rounded to verified.

Never infer a productivity gain, participant count, adoption or model training from a
download, AI summary or one anecdote. A small negative result is useful evidence.

## A short public story to keep current

Use this shape only when evidence warrants it, and preserve the dated guide edition:

> **What was available:** [source-linked records, learning views and guide edition]
> **What we tried:** [scoped check, project or event]
> **What changed:** [record, guide or code version, with the source revision]
> **What we learned:** [transferable lesson or a clearly unresolved disagreement]
> **What remains open:** [question, limitation or missing independent review]
> **How to help:** [use the capture protocol, propose a correction or reproduce a check]

No new evidence means the previous public statement remains, with its date, rather than
a fabricated weekly insight. Link records, questions and project artifacts instead of
copying their text. The current capabilities and limits remain in the generated
`/how-oln-works.html` page and `docs/STATUS.md`. The source of the public capability
table is `config/how-oln-works.json`.

## Maintenance agent prompt

Copy this when asking an agent to prepare triage. It returns a review list; it does not
make or approve changes.

```text
Review the current node at the exact revision. Identify stale or contradicted guidance,
links/source revisions, newly observed results, unanswered research questions, missing
independent evidence and reusable practices. Check whether an existing issue/record
covers them. Propose the smallest set of meaningful updates or new questions with
source/record IDs, evidence, status, why it matters, reviewer and next check. Distinguish
inaccessible sources from removed sources and stale material from false claims. Do not
auto-approve, overwrite another node's record, turn an AI summary into verification, or
publish private material. Return an actionable review list.
```

For local triage, start with `python3 scripts/oln.py maintain --since <date>`. It is
read-only. An agent may format or explain the list, but a person verifies the source and
decides.

## Independent evaluation prompt

Use this for a candidate update from any contributor or agent. It is not self-approval.

```text
Use the exact candidate commit and clean baseline. Independently trace public sources;
inspect what the agent actually did; reproduce a scoped check; document observed output,
limitations, reviewer independence and what would change the conclusion. Classify each
claim confirmed/qualified/challenged/unknown, and publication separately. Check privacy
and exported states, accessibility, URLs and no regressions. Recommend merge/revise/hold;
human owner decides.
```

Record the reviewer, date, independence, known conflicts and the classification. A
model's agreement is not an independent human review. High-impact engineering, clinical,
security or compliance guidance needs qualified independent human review.

## Limits

- The list is deterministic but not intelligent: thresholds and source state can miss a
  relevant change or flag something harmless. It cannot tell whether a claim is true.
- There is no new subscription, alerting service, auto-sync or publication job.
- Phase 1–5 deliverables remain as documented. No completed FOSDEM event, independent
  community node or systematic skill evaluation is claimed as established adoption.
