# Capturing and sharing: the two-tier workflow

You keep detailed notes. Strangers read a condensed claim. OLN supports that split without
keeping the same content twice.

```
detailed local note  ──promote──▶  public record (pending)  ──approve──▶  published
(local/drafts/, private)           (knowledge/, public)                 (site/)
```

The public record is a **reduction**, not a copy. `promote` refuses to run until you write
`public_summary`, and the only body section it copies is `## Public notes`. That is the no-redundancy rule:
one document holds the detail, one holds the claim, and the link runs only from private to
public, so a published file never points at a private path.

`local/` is gitignored. Nothing in it is committed or deployed, and the public build never
reads it.

For sharing learning from any agent or manual workflow, see the
[capture, reduce, review, reuse protocol](CAPTURE-AND-REUSE.md) and its copyable
start-of-task and end-of-task prompts.

## At a conference: the loop

The reusable before/during/after guide is [EVENTS.md](EVENTS.md), with a one-page
[checklist](EVENT-CHECKLIST.md) and a copyable
[capture template](../examples/event-capture-template.md).

```sh
# 1. Capture while it is fresh (offline, no network call)
python3 scripts/oln.py draft "Session: accessible forms in health services" \
  --source https://example.org/talk --topic health --topic accessibility

# 2. Open the note and write the detail
$EDITOR local/drafts/session-accessible-forms-in-health-services.md

# 3. Condense the one thing worth sharing, then promote
python3 scripts/oln.py promote session-accessible-forms-in-health-services

# 4. Review and publish
python3 scripts/oln.py review
python3 scripts/oln.py approve <record-id> --reviewer "Mike Gifford" \
  --note "Source checked at the session; licence is the event page."
```

Steps 1 and 3 are the only ones that touch data; step 4 is the same gate as everything else.

To publish a record as a listing before a full review, add `--needs-review` to `approve`.
The page says "Not yet reviewed" until you approve the record again without the flag.
That is a normal public state, not a draft or a debt; see
`docs/adr/0027-optional-human-review.md`.

## The draft format

Plain text, no YAML parser, fast to type on a phone-sized editor:

```
# Session: accessible forms in health services

id: session-accessible-forms-in-health-services
type: lesson
captured_at: 2026-11-29
topics: health, accessibility
source: https://example.org/talk
public_summary: Form errors in clinical services need to name the field and keep entered data.

## Context
...

## Learnings
...

## Public notes
Two or three paragraphs that can stand alone in public.

## Evidence
...

## Open questions
...
```

- `public_summary` is required for promotion. One or two sentences that stand alone.
- A `## Public notes` section is copied verbatim into the public record as `notes`, so it can
  carry two or three shareable paragraphs. **No other section is copied.** If the section is
  absent, the public record has no notes.
- `source:` may repeat; at least one absolute http(s) URL is required to promote.
- `topics:` use ids from `config/topics.json`; links on the site point at
  `topics/<id>.html`.
- `type:` defaults to `lesson`. `resource`, `question`, `experiment` and `practice` work too.
- `outcome:` accepts `worked`, `failed`, `mixed`, `unknown` for lessons.
- `learning:` optionally lists how the record teaches: `domain`, `research`, `ai` or
  `synthesis`. Omit it for the legacy type-based defaults described in ADR 0028.
- `relationship:` accepts the vocabulary in `schemas/record.schema.json`.

The section names match the handoff format you already use in `ai-home` (Context,
Learnings, Evidence, Open questions), so condensing is a reduction rather than a rewrite.

## Linking projects and licences

A reader should be able to reach a project's own page from the first place it is named. That is
the rule; the rest is detail.

- **Link the project at first mention** — its website or its repository, not a licence file. A
  named but unlinked project is a dead end, and obscure projects are the ones that need it most.
  Later mentions may link again; the first one is mandatory.
- **A licence source is evidence about licensing, not the project's introduction.** Its label
  should say so: "GPL-3.0, licence file read" rather than "Tupaia: LICENSE: …". The GPL is the
  GPL; a reader rarely needs to visit it.
- **Record when the licence was checked.** Licences change rarely, so the date matters more than
  the link: put it in `sources[].revision` and repeat it in the `position` that names the licence.
  "GPL-3.0, checked 2026-12-02" is more useful than a link with no date.
- **Review a licence claim quarterly at most, annually by default.** More frequent checks add
  nothing and crowd the queue. A licence change is a reason for an update, not a routine one.
- **The link may stay** where the licence itself is the subject, or where a reader would
  reasonably want the terms. It is optional evidence, not the project link.

Two approved records carry this problem most heavily — `gdhf-2026-exhibit-leads` and
`gdhf-2026-open-source-repositories` — so they are fixed through staged updates, not edits.

## Where the detail lives

For a private session checkpoint, use `draft --from-handoff PATH`.
The path and hash stay in the local draft. Enter these fields above the first
second-level heading, one per line.

- `public_title:` is required for linked drafts, including older ones. An explicit
  title on the draft command fills it in. Without one, the inferred heading remains local.
- `public_id:` optionally chooses a public ID. Linked drafts otherwise derive it from
  the public title. Check for an existing approved ID, which stages an update instead.
- `public_context:` optionally supplies the record's context. The private `## Context`
  section stays local. Write a separate description that is safe to share.
- `series:` optionally groups the record into a guide. Use a lowercase ID such as
  `working-with-ai`. No series is inferred from a private reflection.

Review the title, ID, sources, topics, other metadata and public text before promotion.

Do not put in a draft's `public_summary` anything that names a patient, a participant, a
colleague or an unannounced partner. If the learning only exists because of a private
conversation, publish the general principle and record the context privately.

Contact details and sales material never go in public text. `promote` refuses a draft whose
summary or `## Public notes` contains an email address or phone number, and
`GOVERNANCE.md` sets the wider rule: no vendor pitches, pricing, prospect names, relationship
history or RFP/RFI material.

## Keeping the two tiers honest

```sh
python3 scripts/oln.py drafts   # what exists, and what has been promoted
python3 scripts/oln.py drift    # where a draft and its public record disagree
```

`drift` reports two things:

- the public record changed after promotion (someone edited it directly);
- the draft's `public_summary` changed after promotion (re-promote to publish the change).

Neither is fixed automatically. A public record is not regenerated from a draft: once
published, the record is the canonical public text, and the draft is the note it came from.

## Importing a compilation someone hands you

```sh
python3 scripts/oln.py import compilation.md --prefix health --topic health --dry-run
python3 scripts/oln.py import compilation.md --prefix health --topic health
```

The import is idempotent, because the same document will arrive more than once:

- sections are matched to existing records by title, then by source overlap;
- URLs already recorded are skipped rather than re-added;
- URLs in `config/import-exclusions.json` are never added, and the report says why;
- sources that vanish from the document are reported, not deleted;
- new records are `pending` with an auto-generated summary that needs rewriting.

Deliberate exclusions belong in `config/import-exclusions.json`, not in your memory between
sessions. That is what stops a vendor link you removed from quietly returning on the next
import.

## Updating something already published

A published record is not edited by an import or by a draft. The change is staged:

```sh
python3 scripts/oln.py import notes.md --dry-run   # what would change
python3 scripts/oln.py import notes.md              # stage only
python3 scripts/oln.py approve <record-id> --update --note "Why this is right"
```

The staged update lives in `knowledge/updates/`, never reaches the site or the JSON exports,
and records the content hash it was prepared against. If the record changed after staging,
approval refuses and marks the update `stale` — the published version is untouched. Rejecting
an update also leaves the record exactly as it was.

Editing a record by hand is still allowed, but it changes the base hash: any staged update
prepared before the edit becomes stale and has to be re-staged. That is the intended cost of
keeping the published version usable.

## Listing and reviewing

Listing and reviewing are different acts. A **listing** is a public record with sources and
positions: useful to find and cite, but not a claim that someone checked it in depth. A
**human-reviewed** record has a later decision recording that its sources, summary, licensing
and sharing were checked. Publishing still needs a person; having a full review recorded does
not. See `docs/adr/0027-optional-human-review.md`.

Review is optional. One person can keep adding sources at the rate they arrive without
acquiring a queue that must be cleared. Reviewing a few records is an elevation; it is not a
condition for keeping the rest. `approve` takes more than one target because publication is
often a batch:

```sh
python3 scripts/oln.py approve --staged --reviewer "You" --note "Five link corrections"
python3 scripts/oln.py approve record-a record-b record-c --needs-review \
  --reviewer "You" --note "OCC batch, published before review"
```

Both forms print the list and ask once. Batching does not change what the decision means: the
reviewer's name and note go into every `review_history` entry, and a batch note should say what
the batch was, not imply that every item was read. A batch published with `--needs-review`
stays listed without a full review until someone reviews it.

To record a full review when you have read the source, approve the record again without the
flag:

```sh
python3 scripts/oln.py approve <record-id> --reviewer "You" \
  --note "Read the linked source; summary, licence and sharing checked"
```

The wording does not change. The decision records who, when and what was checked in
`review_history`, and clears the "not yet reviewed" label. It does not set `verification` or
make the record a finding.

What still deserves a per-item read:

- a new claim, or a change to one;
- a licence statement, or a change to one;
- anything that names an organisation's policy or conduct.

Record what kind of decision it was with `--class`: `mechanical`, `batch-publication`,
`editorial` or `full` (the default). Then `python3 scripts/oln.py review-log --class mechanical`
lists those decisions with the note and whether the record is still labelled "not yet reviewed", so
a sample can be read later instead of everything now.

Everything else can be listed with `needs_review` and read later. That label is a statement to
readers and agents that a full human review is not recorded; it is not a queue failure.

```sh
python3 scripts/oln.py review --sample 5   # a few unreviewed records to consider
python3 scripts/oln.py review --all        # every unreviewed id
python3 scripts/oln.py review --strict     # exit 1 only for an unpublished record or staged update
```

`review` reports unreviewed listings as optional. The decisions that really wait on a person
are unpublished public records and staged updates; `review --strict` counts only those.

## Reviewing a skill record

A skill record needs a human read, not just a published summary. The procedure is in
`docs/SKILL-REVIEW.md`; the short version:

```sh
python3 scripts/oln.py skill-review --record <id>     # local/reviews/skills/<id>.md
# read the upstream at the pinned revision, answer the five questions, then stage:
python3 scripts/oln.py updates
python3 scripts/oln.py approve <id> --update --reviewer "You" --note "What you read"
```

The worksheet is a private working note under `local/`. Staging an update does not publish
anything; applying it is the same review gate as for any other record.

## Sharing as you go

```sh
python3 scripts/oln.py build
python3 -m http.server 8000 --directory site
```

Every topic in `config/topics.json` gets a stable page, including before its first record:
`topics/health.html`, `topics/accessibility.html`, `topics/drupal.html`,
`topics/open-source.html`. An empty topic says so and links to the contribution page rather
than returning 404, so a URL is shareable from day one and fills in as records are approved.
Those URLs are the thing to send to someone who asks what you learned, without sending them
your working notes.

Published records only appear after approval. Until then they are visible in `preview/`
locally, which is never deployed.
