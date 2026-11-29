# Phase 3: reviewable updates to published records

Status as of 2026-11-29.

## The problem this fixes

`import` appended new sources directly to an existing record and kept its `review_status`.
Because the public build exports approved records, a routine re-import published a new source
under an earlier approval. Reproduced before the change: an approved record gained
`beta.example` and the next build rendered it, with the review history still showing only the
original approval.

Promotion from a local draft had the opposite failure: it refused to touch an existing record
at all, so the two paths disagreed about what "update a published record" means.

## The model

An update is a separate file, `knowledge/updates/<record-id>.json`:

```json
{
  "record_id": "health-interoperability",
  "status": "pending",
  "base": "<content hash of the approved record at staging>",
  "base_status": "approved",
  "created_at": "2026-11-29",
  "origin": "editorial: split a shared annotation",
  "add_sources": [],
  "set_sources": [{"url": "...", "title": "HL7 FHIR", "position": "..."}],
  "set_fields": {"notes": "..."}
}
```

It is not a record. `iter_records` skips `knowledge/updates/`, so it cannot reach the library,
a topic page, an event page, `resources.json` or `federation.json`. A test asserts that a
staged source appears in no public output.

`base` pins the update to the content it described: the hash covers title, summary, notes,
topics, sources, media, event, relationship, next_steps and related — everything an update may
change, and nothing about review metadata.

## Behaviour

| Situation | Result |
|---|---|
| Import matches a new section | Created `pending`, as before |
| Import matches an `approved` record | Sources staged; record unchanged |
| Import matches a `pending` record | Merged directly; it is not published |
| Import matches a `rejected` record | Skipped and reported |
| Draft promotes onto an approved id | Staged as an update, not refused |
| `approve <id> --update` | Applies, appends history with `change: update` |
| Record changed after staging | Refused; update marked `stale` |
| Proposed update invalid | Refused; published record untouched |
| `reject <id> --update` | Update discarded; record untouched |
| Same import run twice | No duplicate sources or duplicate updates |

Writes are atomic (`os.replace`), so an interrupted apply cannot leave a half-written record.

## Source titles

Sources gained an optional `title`. The schema, validator, importer, renderer and public JSON
projection changed together; a test fails if a known field is missing from the schema.

- A Markdown link label becomes the title when it says something: `[HL7 FHIR](…)` → *HL7 FHIR*.
- Placeholders (`link`, `here`, `source`, …) and labels equal to the URL are ignored.
- Records without titles still render the URL, so older records are unaffected.
- A row covering two links with one shared annotation keeps both links and both titles, and
  the shared annotation is reported for review rather than being split by guesswork.

The worked example is `health-interoperability`: one shared annotation covering HL7 FHIR and
SMART App Launch was split, through a staged update, into:

- **HL7 FHIR** — defines resources and interfaces for exchanging health data.
- **SMART App Launch** — defines how apps launch and request authorized access to FHIR APIs.

The caveat about versions and profiles moved to the record's notes, because it applies to both
and belonged to neither source.

## Editorial state removed from public content

Import used to write *"Edit the auto-generated summary, then review the sources before
approval."* into `next_steps`, which is a published field. That text is workflow state.

- The importer no longer writes it; imported records carry `summary_status: auto|written`,
  which is validated but not exported.
- The eight records that already contained it were corrected through staged updates, so the
  change is visible in each `review_history` rather than made silently.
- Substantive next steps — an experiment a reader could run, a comparison to try — are
  untouched.

## Limits

- An update applies all-or-nothing: there is no per-change selection within one staged update.
- `set_fields` covers record fields, `set_sources` covers fields of an existing source. There
  is no operation for removing a single source; that remains a direct edit and a reviewed
  commit.
- The base hash covers content, not order: reordering sources does not mark an update stale.
- Staged updates are public JSON in the repository. They must be suitable for public view even
  though they are never rendered; private notes belong in `local/`.
