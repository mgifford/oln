# Reviewing a skill record

A skill record says a skill exists, what it is for and where it comes from. Review is the step
where a person reads the skill and decides whether the record describes it honestly. This page
is the procedure. The record fields are in `schemas/record.schema.json`; the rendering decision
is ADR 0017.

The worksheet the procedure produces is a **local working note**. It is not evidence, it is not
published, and the build never reads it.

## When to review

- A skill record is approved but its `position` still says a maintainer review is needed.
- `python3 scripts/oln.py changes` names a newer revision of a tracked skill file.
- You are about to change `verification` on a skill record, or to reuse the record's wording
  somewhere that matters.

## 1. Generate the worksheet

```sh
python3 scripts/oln.py skill-review                          # every approved public skill
python3 scripts/oln.py skill-review --record mai-skills      # one record
python3 scripts/oln.py skill-review --out local/reviews/x    # elsewhere
```

It writes `local/reviews/skills/<id>.md`, which is gitignored. The worksheet restates what the
record claims, lists the evidence on record, and links the upstream at the pinned revision.

## 1b. What the collection publishes

`python3 scripts/oln.py skill-inventory --record <id>` reads the collection at its pinned
revision and writes `reports/skills/<id>.json`: every `SKILL.md` with the publisher's own
"use when" description, licence, version and path. Use it to shortlist before reading, and to
spot a collection that has changed shape (new, removed, renamed or relicensed skills). The
inventory is a catalogue of what is available; it is not a recommendation and not an adoption.

## 2. Read at the pinned revision

The worksheet links the repository tree and every file this node tracks for the record, each at
the revision the record pins. Read those, not the default branch: the default branch moves and
the record does not. When no revision is pinned, the worksheet says so and asks you to pin one
before reviewing.

A link is only built where the URL shape supports it. For other hosts the worksheet shows the
URL as given rather than guessing a revision URL.

## 3. Answer the questions

The worksheet asks five things, and the answers are the review:

| Question | What a useful answer looks like |
|---|---|
| Does the skill do what the summary says? | Yes / no / partly, with the sentence or behaviour you relied on |
| Does the position line overstate or understate it? | The exact phrase you would change, and to what |
| What does it assume about tools, models or context? | Assumptions a reader might not share |
| What should it warn about that it does not? | A known failure mode, a version limit, a missing evaluation |
| Is any part unverifiable from the skill alone? | Named, not smoothed over |

Unchecked boxes are a finding too. A worksheet with three answered questions and two open ones
is more honest than five confident ticks.

## 4. Stage what you found

Staging writes `knowledge/updates/<id>.json` for review. The published record does not change
until the update is applied, and neither the build nor the site reads the staged file.

```sh
python3 - <<'PY'
from core.updates import stage
stage('.', 'mai-skills',
      set_fields={'summary': '<proposed summary>'},               # optional
      set_sources=[{'url': '<upstream url>', 'revision': '<revision you read>'}],
      origin='review: read the skill at <revision> on <date>')
PY
python3 scripts/oln.py validate
python3 scripts/oln.py updates
```

One update per record. Staging is idempotent: staging the same change twice merges rather than
duplicating, and the original base hash is kept.

## 5. Apply the update

```sh
python3 scripts/oln.py approve mai-skills --update \
  --reviewer "Your Name" \
  --note "Read README and the skill file at <revision>; summary still matches; added one evidence item."
```

Applying re-checks the base hash first. If the record changed after you staged, the update is
marked `stale` and nothing is written. On success the record keeps its old text in
`review_history`, gains a dated entry with your note, and its `updated_at` moves.

After you have looked at a source that monitoring flagged, clear the flag:

```sh
python3 scripts/oln.py review-source <source-id> --record <record-id> --note "Read at <revision>"
```

## What counts as evidence

A pin is not evidence. The table is the rule, not a ranking:

| You have | Evidence type | Note |
|---|---|---|
| You read the skill file at the pinned revision | `primary-documentation` | Say which file and revision |
| A test you ran against a page using the skill | `automated-test` or `manual-at-test` | Record the tool, version, input and result |
| A specification or standard it implements | `standard` | Cite the clause |
| A published evaluation | `research` | Say what it measured and its limits |
| Your professional judgement | `professional-assessment` | Name the basis |
| A model's summary of the skill | none | Not evidence. A model may draft the note; it cannot verify |

Verification is a separate decision from approval, and it needs evidence and a
`verification_note` saying what was and was not checked.

## Roles

A model may generate the worksheet, draft the wording and propose the evidence list. A person
reads, decides and applies the update. Do not apply an update you have not read, and do not let
a model's confidence stand in for a source.

## What this procedure does not settle

These are open, and the worksheet does not pretend otherwise:

- **Who reviews.** One maintainer today. Whether a second reviewer is required for skills that
  inform accessibility or health work is undecided.
- **"Read, no change".** There is no field for a review that finds nothing to change. The only
  durable record is a staged update with a `reviewer note`, which today needs at least one
  proposed field. A `review_history`-only entry is not supported yet.
- **Disagreement.** Two communities may read the same skill differently. Annotations and
  reconciliation exist for that, but a skill-specific disagreement path does not.
- **Verification thresholds.** What must be true for `partially-verified` on a skill is not
  defined beyond "evidence plus a verification note".

## Open reviews

The three skill records that currently need this procedure are listed, with the specific
questions for each, in `docs/HUMAN-TODO.md`. Those items are human on purpose: an agent may run
the worksheet command and draft wording, but the reading and the decision are not delegable.
