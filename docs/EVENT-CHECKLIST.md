# One-page event checklist

Use with `docs/EVENTS.md` and the capture template at `examples/event-capture-template.md`.
The dates and source links are the only current facts; everything else must wait for a
reviewed record.

## Before

- [ ] Confirm the event's official dates, venue and public schedule on the publisher site.
- [ ] Add or update the event in `config/events.json`; set `status: planned`, a `url`, a
      date you checked (`schedule_checked`) and any verified public talk links.
- [ ] List the existing records that form the baseline and any prepared demonstrations,
      with their record IDs. They are starting points, not event results.
- [ ] Write open questions as `question` records tagged with the event. Add one or more
      `research_round` blocks and say what would disconfirm the claim.
- [ ] Confirm no older event, summary record, URL or ID was changed or dereferenced.

## During

- [ ] Copy `examples/event-capture-template.md` to `local/drafts/` or run
      `python3 scripts/oln.py draft ... --event <id> --source <url>`.
- [ ] Record the source and speaker attribution; mark reported statements as source
      claims, not verified facts.
- [ ] Separate what I heard, what I tried, what I observed and open questions.
- [ ] Write an explicit `public_summary`; put only public-safe text in `## Public notes`.
- [ ] Keep private detail in private sections or local storage. Never commit it.
- [ ] Note what failed or surprised you. Do not present a plan as an executed check.

## After

- [ ] Run `python3 scripts/oln.py promote <draft>`; it creates a `pending` record.
- [ ] Review and approve through the normal gate; `needs_review` and verification stay
      separate.
- [ ] Link the question, public artifact, experiment, evidence and lesson with existing
      record IDs and relations. Add only links that actually exist.
- [ ] Put `method`, `expected`, `observed`, `result` and `limitations` on experiments. Use
      `result: incomplete` until a check has run.
- [ ] Write or update the synthesis (often a `lesson`). Use a new record with `supersedes`
      for a substantial new version, or a staged update; do not rewrite approved content.
- [ ] Point the event's `summary_record` at the current synthesis and record follow-up
      issue/PR links and the next experiment in `next_steps`.

## Review later

- [ ] Re-check the event's public links and source revisions at a sensible interval.
- [ ] Read new evidence, challenges and disagreements before calling a synthesis current.
- [ ] Update the public capability/status table if the workflow changed.
- [ ] Keep the old record, URL and revision history available after a correction.
