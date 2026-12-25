# Events: prepare, capture, synthesise, review

An event in OLN is a place where a record came from, or where a question is being
prepared. It is not a second knowledge store and it is not a copy of the programme
schedule. The record remains the canonical unit. Event pages group the same records by
learning view and by a small set of event-workspace filters.

`config/events.json` owns the event metadata. A record points to an event with its `event`
field. `config/events.json` can carry an optional `status`:

| Status | Meaning |
|---|---|
| `planned` | The event has not happened. The page can show public-schedule facts, preparation and source reading. It cannot show observations or outcomes. |
| `active` | The event is under way. Observations appear only after a person records and reviews them. |
| `completed` | The event has finished. Records can include observations, learning and synthesis. |
| `archived` | The event is kept for the record. Its records remain accessible and correctable. |

An event without a status stays valid; the page simply omits the status note. Older events
are not removed or re-pointed when a new event is added.

## Before the event

1. Add the event to `config/events.json` with dates, location, link and `status: planned`.
   Check the publisher's site and the public schedule on the day you record the facts.
   Put the check date in `schedule_checked`; do not copy a whole programme.
2. Add only verified public links and, when useful, a short `public_talks` list with the
   speaker page. A scheduled talk is a plan, not an outcome.
3. List existing records used as the baseline (`baseline_records`) and ready artifacts
   (`demonstration_records`). They are starting points, not event findings.
4. Write the research questions as ordinary `question` records. Tag them with `event`;
   add a `research_round` block to one or more questions to make the round visible at
   `/rounds.html`. New records start `pending`; a person reviews them before publication.
5. Put the expected observation and what would disconfirm the claim in the question's
   summary or scope. A question must not be stated as an answer.
6. Use the public-source capture template in `examples/event-capture-template.md`, not a
   private meeting record, for anything that may become public.

## During the event

Copy `examples/event-capture-template.md` into `local/drafts/` (or use the existing draft
command) and fill it in while it is fresh. It works on a phone or in any text editor,
offline, without AI, a scraper or a network.

```sh
python3 scripts/oln.py draft "Session: accessible forms in health services" \
  --event fosdem-2027 --source https://example.org/session \
  --topic accessibility --topic drupal
```

The draft has private detail in normal sections. `public_summary` is required, and only the
`## Public notes` section is copied to the public record. A talk's stated conclusion is a
**source claim** attributed to the speaker; it does not verify the claim. Record what you
tried and what you observed separately from what you heard. A failed observation is useful
evidence; a planned check is not an observation.

The template records: title, date, event, topic, public source, speaker/source attribution,
what I heard, what I tried, what I observed, open questions, explicit `public_summary` and
Public notes. No private detail belongs in a public record, and a pending file in a public
repository is already visible; never put sensitive fields in it.

`examples/event-after-synthetic.json` is a labelled synthetic past event (not a real
event or finding). Use it or copy its shape to test the after stage: a question, an
artifact, a failed check, a lesson and two synthesis versions.

A collaborator contributes from their own draft and opens a pull request with the sanitised
pending record. Nobody needs to read or edit someone else's private `local/` context.

## After the event

1. Review the draft for safe public content, write `public_summary`, then run
   `python3 scripts/oln.py promote <draft-id>` and `python3 scripts/oln.py review`.
   Promotion creates a `pending` record; a person decides whether to publish it.
2. Separate plans from observations and findings from open questions. Link the event
   question, the artifact, the check and the lesson with existing `related` or typed
   `relations` fields; a general link is not proof of a test.
3. Use `method`, `expected`, `observed`, `result` and `limitations` on an experiment. A
   complete result needs `observed`; use `result: incomplete` while the check has not run.
4. Add only sources that actually exist after the event (recording, slides, repository,
   issue or pull request). Keep the source revision or retrieved date when it matters.
5. Synthesise with an approved `lesson` or `practice`. For a substantial new synthesis,
   use a new record with `supersedes`, or stage an update through the normal review path.
   Do not silently rewrite an approved summary. Point `summary_record` at the current
   public synthesis.
6. Record follow-up issues, pull requests and the next experiment in `next_steps`. Do not
   claim attendance, outcomes, adoption or impact before they are observed.

## Event page filters

`_event_workspace_sections` derives five filters from the same record type and learning
view, so no second classification field is needed:

| Filter | Records it shows |
|---|---|
| Public-source reading | Records carrying the `domain` learning view |
| Project and presentation preparation | Projects and research-view records that are not experiments |
| Observations | Experiments, including failed and incomplete checks |
| Transferable learning | Lessons, practices and skills |
| Synthesis and open questions | Questions, disagreements and synthesis-view records |

A record can appear in more than one filter. These filters are a view of public records
only: pending, rejected, team and private records never appear. A missing filter result
means there is no public record for that part of the workflow yet; it is not a finding.

The page also lists `public_talks`, `baseline_records` and `demonstration_records` from
the event config when they are present. A planned event has no observations to report yet,
and the page says so.

## Follow through

Use `docs/EVENT-CHECKLIST.md`. It is deliberately one page: prepare, capture, synthesise,
review, then revisit sources and the next experiment. The checklist links to project
issues and pull requests where one exists rather than copying their content.

## Limits and privacy

- Organiser schedules and public speaker pages can change. The `schedule_checked` date is
  part of the record.
- A speaker's abstract is a claim about what they plan to say, not a result.
- Do not publish private meeting notes, participants, hotel details, access tokens or
  off-the-record conversations. `local/` stays gitignored; never move it into a record.
- This workflow has no automatic import, scraping, notification or publication.
