# Human TODO

Things only a person can do. An agent may generate a worksheet, run the commands and draft
wording; it must not tick these items, supply evidence, or approve an update. The procedure is
in `docs/SKILL-REVIEW.md`.

Open: **3 skill reviews**, the surface typing in item 4, reviewing the 30 published GovStack records and clearing `needs_review` in item 5, the Open Contracting resources in item 6, the cluster order and confidence gate in item 7, the US spelling policy in item 8, the accessible clinical authoring demonstrator in item 9, and the link-check decisions in item 10. Last written 2026-12-09.

Reviewing without a network, for example on a flight: `docs/REVIEW-ON-FLIGHT.md`.

## How an item closes

1. Run `python3 scripts/oln.py skill-review --record <id>`.
2. Read the upstream at the pinned revision, not the default branch.
3. Either stage the wording you would change, or record that you read it and found nothing to
   change.
4. Run `python3 scripts/oln.py validate` and `python3 scripts/oln.py updates`.

There is no field for "read, no change" yet (it is one of the open questions in
`docs/SKILL-REVIEW.md`). Until there is, a review that finds nothing to change is closed by a
commit message or a note on the pull request, not by the tool.

---

## 1. Review `accessibility-skills`

**Pinned at** `3f7adea` (2026-11-12), `mgifford/accessibility-skills`, AGPL-3.0.
**Record says:** “Topic-specific agent skills with reviewed upstream synchronization.” The
`position` still reads “Source reference; description requires maintainer review.”

**What the repository contains at that commit:** 31 directories under `skills/` and 33
`SKILL.md` files, including `ai-workflows/critic` and `ai-workflows/planner`; `evals/` (66
entries), `responses/` (55), `roles/` (40), `perspectives/` (15), `tests/` (8); `docs/`
including `OPERATING_MODEL.md`, `SYNC_WORKFLOW.md`, `ROLE-CURATION_GUIDE.md`,
`ARCHITECTURE.md`, `AI_AUDIT_GUIDE.md`, `LEARNINGS.md`; root `ACCESSIBILITY.md`, `AGENTS.md`,
`README.md`, `LICENSE`.

**Read first** (at the pin, not `main`):
- [Repository tree](https://github.com/mgifford/accessibility-skills/tree/3f7adea8127056fbff1e00ba6784acf39cf9cd81)
- [`docs/OPERATING_MODEL.md`](https://github.com/mgifford/accessibility-skills/blob/3f7adea8127056fbff1e00ba6784acf39cf9cd81/docs/OPERATING_MODEL.md)
- [`docs/SYNC_WORKFLOW.md`](https://github.com/mgifford/accessibility-skills/blob/3f7adea8127056fbff1e00ba6784acf39cf9cd81/docs/SYNC_WORKFLOW.md)
- [`README.md`](https://github.com/mgifford/accessibility-skills/blob/3f7adea8127056fbff1e00ba6784acf39cf9cd81/README.md)

**Decide:**
- Does the summary describe **the skills**, or the **synchronisation model**? “Reviewed upstream
  synchronization” names a process; the record may be pointing at `SYNC_WORKFLOW.md` rather
  than at the 31 skills.
- If the process is the subject, should the record's source become
  `docs/SYNC_WORKFLOW.md` at this revision, with the repo URL kept as the collection?
- Is “topic-specific” accurate for 31 skills across `roles/` and `perspectives/`? If not, what
  is the one-line replacement?
- Is AGPL-3.0 confirmed by `LICENSE` at this commit, as `config/sources.json` claims?

**Close with:**
```sh
python3 scripts/oln.py skill-review --record accessibility-skills
# after reading, stage the wording you would change
python3 scripts/oln.py updates
```

## 2. Review `mai-skills`

**Pinned at** `5ca6fcf` (2026-11-11), `mikemai2awesome/agent-skills`, MIT.
**Record says:** “Native-first frontend and platform-specific coding guidance; adapt to project
context.”

**What the repository contains at that commit:** `skills/` only, with 10 skills —
`brightcove-player`, `format-storybook`, `frontend-a11y`, `frontend-conventions`,
`frontend-design-2010s`, `grill-my-design`, `ios-a11y`, `more-css`, `socratic-provocateur`,
`tiny-css`. There is no repository-level `docs/`, but 9 of the 10 skills carry an
`evals/evals.json` and 5 carry `references/` (for example `frontend-a11y/references/*.md`).
Root: `README.md`, `ACCESSIBILITY.md`, `LICENSE`.

**Read first:**
- [Repository tree](https://github.com/mikemai2awesome/agent-skills/tree/5ca6fcf3a2d8a181ad597825dc799a250ccae7cd)
- [`README.md`](https://github.com/mikemai2awesome/agent-skills/blob/5ca6fcf3a2d8a181ad597825dc799a250ccae7cd/README.md)
- [`skills/frontend-a11y/SKILL.md`](https://github.com/mikemai2awesome/agent-skills/blob/5ca6fcf3a2d8a181ad597825dc799a250ccae7cd/skills/frontend-a11y/SKILL.md)
  (the file this node tracks)

**Decide:**
- Does “native-first” and “platform-specific” describe what the 10 skills say at this commit,
  or is that the record's summary of an impression? Quote the line you relied on.
- Is “adapt to project context” the project's own instruction (check the README), or the
  record's inference? If it is an instruction, the wording should be attributed.
- Nine of the ten skills ship `evals/evals.json`. Are those runnable evaluations, fixture
  prompts, or assertions about behaviour? The record says nothing about them; decide whether
  it should, and whether one of them is evidence worth attaching.
- `ios-a11y` has no `evals/`. Is that a gap worth naming, or not the record's business?
- Which is the canonical entry point: the collection, or `frontend-a11y`?

**Close with:**
```sh
python3 scripts/oln.py skill-review --record mai-skills
python3 scripts/oln.py updates
```

## 3. Review `zivtech-skills`

**Pinned at** `f3493f7` (2026-11-27), `zivtech/accessibility-skills`, GPL-3.0.
**Record says:** “Accessibility planning, testing, critique and evaluation benchmarks.”

**What the repository contains at that commit:** `.agents/skills/` with 9 skills —
`a11y-content-judgment`, `a11y-critic`, `a11y-planner`, `a11y-role-audit`, `a11y-test`,
`acr-reporting`, `bug-reporting`, `maintain-accessibility-skills`, `perspective-audit`;
`.claude/` (72 entries), `.codex/`, `docs/` (224 entries, including evaluation-report and
evidence-finding contracts), `evals/` (3,387 entries), `scripts/` (15), `plans/` (12),
`ollama/` (48).

**Read first:**
- [Repository tree](https://github.com/zivtech/accessibility-skills/tree/f3493f7ecee0fabfbdce62186f52b140fdb0e7ea)
- [`docs/README.md`](https://github.com/zivtech/accessibility-skills/blob/f3493f7ecee0fabfbdce62186f52b140fdb0e7ea/docs/README.md)
- [`.agents/skills/a11y-test/SKILL.md`](https://github.com/zivtech/accessibility-skills/blob/d5fb7e591de9a27d5252a38a5e4e9e1da7393dab/.agents/skills/a11y-test/SKILL.md)
  (the file this node tracks, at its own reviewed revision `d5fb7e5`)

**Decide:**
- Is “evaluation benchmarks” accurate for what `evals/` contains, or does it overstate? If it
  is a benchmark suite, say so with a link; if not, replace the word.
- “Planning, testing, critique” maps to `a11y-planner`, `a11y-test`, `a11y-critic`. Should the
  record name those three, or the nine?
- The repository carries tool-specific scaffolding (`.claude/`, `.codex/`, `ollama/`). Is that
  part of what the record describes, or should the record stay on the skills?
- Is GPL-3.0 confirmed by `LICENSE` at this commit, as `config/sources.json` claims?
- The tracked file is at `d5fb7e5`, the record pin is `f3493f7`. They differ. Is the tracked
  file the right one, and should its revision follow the pin?

**Close with:**
```sh
python3 scripts/oln.py skill-review --record zivtech-skills
python3 scripts/oln.py updates
```

---

## 4. Type each project's surfaces

The records do not yet say which repository belongs to a project, or which API or MCP server it
exposes. Those are ownership judgements, so they are here rather than in a script:

```sh
python3 scripts/oln.py surfaces
```

At 2026-12-03 that reports seven approved projects with no `repository` role and three skill
records with no `skills` role (an eighth project is pending review). For each one:

- Find the project's **own** repository — not a dependency, not a licence file it cites. Note
  who owns it in the position line.
- Record an `api` or `mcp` role only where a source says the project exposes one. The position
  is the claim; exercising the endpoint would be evidence, with a method.
- Stage the change with `set_sources` carrying `role`, `position` and a revision if known.
- If the project genuinely has no repository (a standard, a programme, a community), say so in
  the position rather than pointing at something that merely mentions it.

Done when `surfaces` shows no unexplained gap.

## 5. Review the published GovStack records and clear `needs_review`

**Records:** 30 GovStack records were published with `needs_review` on 2026-12-08 (16 candidates
and 14 revised records). `govstack-evaluation-framework` remains pending as an OLN `practice`.
The manifest is `docs/review/govstack-publication-manifest-2026-12-08.md`.

**Decide:**
- Which of the 30 `needs_review` labels can be removed after the remaining checks.
- Whether the unresolved items are adequately stated: the reason a particular compliance row is
  NA, GovStack's internal compliance mapping, and whether reuse permission exists outside the
  eight scanned draft repositories.
- Final disposition of `govstack-evaluation-framework`.
- Whether any record needs further correction before the label is removed.

**Read first:** `docs/review/govstack-2026-12-05.md`,
`docs/review/govstack-publication-manifest-2026-12-08.md`, the record-level
`verification_note` and `limitations`, and `reports/repositories/govstack.json` and
`reports/mcp/specs.govstack.global.json` where cited.

Publication with `needs_review` is not verification. An agent must not remove the label, mark a
record verified or claim the review happened; that decision and the reviewer's name belong to a
person.

## 6. Review the Open Contracting Partnership resources for the procurement guide

**Source:** <https://www.open-contracting.org/resources/>

The Procurement guide (`config/guides.json`, series `procurement`) and the procurement records
currently cover DITAP, GovStack procurement, open-source procurement and related policy. The
Open Contracting Partnership publishes practical resources on the contracting process and open
contracting data; those are a likely gap in the guide's account of what happens after a
requirement is written.

**Decide:**
- Which resources are guidance, standards, case studies or advocacy, and which are current.
  Keep the distinction in the source `position`; do not treat a case study as independent
  evaluation.
- Whether the guide should describe the contracting lifecycle explicitly — planning, tender,
  award, contract and implementation — and where disclosure and re-use of contract data fit.
- Whether a new pending record (for example an Open Contracting resource record) is justified,
  or whether the existing procurement records should cite specific resources through staged
  updates.
- Which claims, if any, need evidence beyond the Partnership's own description of its work.
  The Partnership is a source, not an independent evaluator of its own approach.

**Read first:** the resources index above, then the existing procurement records
(`procurement-ditap`, `gov-oss-procurement`, `govstack-procurement`) and the Procurement guide
intro. Check the publication date and licence of each resource before citing it.

**Close with:**
```sh
python3 scripts/oln.py capture <resource-url> --public
python3 scripts/oln.py validate
python3 scripts/oln.py updates
```

A record created this way is `pending`. Do not approve it in the same step; the source still has
to be read and its `position` and limitations recorded.

## 7. Review the roadmap and set the manual review gate

The capability work has run ahead of the human review queue. On 2026-12-05 `doctor` reports
**145 records (87 approved, 58 pending) and 7 staged updates**. Issue #45 has been refreshed to
the same figures and `docs/STATUS.md` is current; `HANDOVER.md` is the dated 2026-12-04 note, not
a live count.

**Decide:**
- **What is next?** Settled on 2026-12-05 in
  `docs/adr/0023-review-queue-before-capability.md`: the review queue is the milestone and weekly
  reflection is a practice that rides on it. No new capability block starts until the terminology
  and GovStack records have a decision or a named deferral. This bullet no longer asks for the
  choice.
- **Which cluster gets the first block?** Clinical terminology (13), GovStack (31), GDHF/health
  (7) or the remainder. The terminology and GovStack records carry the highest licence and
  compliance consequence; the GDHF records are the ones only the maintainer can check against
  photos and memory.
- **Which staged updates can be applied as-is**, which need amendment, and which should be
  rejected. Run `python3 scripts/oln.py updates` for the current list; do not trust the stale
  issue #45 count.
- **What is the confidence gate before more capability work?** The Worker is deployed and
  verified with 12 tools (#63 and #70); the remaining gate is the day-three summary decision,
  a keyboard/screen-reader pass, and the owner actions below.

**Manual checks before confidence:**
- Done: `workers/mcp` is deployed and verified. The Inspector and `npm run verify` see 12
  tools, natural-language search and record-page citations; re-run after future changes.
- The day-three `gdhf-2026-summary` staged update was applied on 2026-12-05, so that decision is
  made. An alternative version is preserved in the `discoverability` branch and in
  `local/gdhf-2026-summary-applied.patch`; it was not merged. Compare it and discard it if it
  adds nothing.
- Update or close issue #45; its "8 staged updates" is now 7.
- Keyboard walk and at least one screen-reader pass on `/`, `/api/`, a record page and the
  topics index. The axe run is not a conformance claim.
- Owner actions: origin-root `robots.txt` and sitemap, GitHub repository topics; MCP Registry is published
  publication, and the 660 KB homepage decision.

An agent must not tick this item or choose the next milestone for the owner.

## 8. Decide and apply a US English spelling policy

The node's own prose mixes British/Commonwealth and US spellings: *organised*, *programme*,
*behaviour*, *colour*, *centre*, *recognise*, *summarise*, *prioritise*, *modelling*, *labelled*
and *licence*. A reader should not have to wonder whether the difference is meaningful.

**Decide the scope before changing text:**

- **Change:** OLN-authored prose — summaries, positions, notes, docs, UI copy, code comments and
  commit messages. Use US English (*organize*, *program*, *behavior*, *color*, *center*,
  *recognize*, *summarize*, *prioritize*, *modeling*, *labeled*, *license*).
- **Do not change:** quoted source titles and quotations, proper names, official organisation
  names, legal terms, Indigenous terms covered by `docs/TERMINOLOGY.md`, URLs, record ids,
  slugs, or existing citation links.
- **Field names are a separate decision.** `licence` is a public record field used throughout
  `knowledge/`, `config/`, the schema, exports and MCP. Renaming it to `license` is a data-model
  and API break: it needs a schema version, a migration of every record, staged updates for
  approved records, contract changes and tests. Keeping `licence` for compatibility while using
  US spelling in prose is a valid outcome; if so, document that exception explicitly.

**Work:**

1. Add a short style section to `docs/TERMINOLOGY.md` or a new `docs/STYLE.md` with the variant
   list and the exclusions.
2. Add a deterministic checker for authored fields. It must skip `title`, `sources[].title` and
   quoted text; report the exact variant and field.
3. Apply the change to pending records directly. Approved records are immutable: stage updates
   and review them as content, not as a bulk rewrite.
4. Update docs, fixtures and tests that assert the old spellings. Do not rename public ids,
   URLs or field names without the schema decision above.
5. Add the policy to `AGENTS.md` and the contribution guidance so new text does not reintroduce
   the mix.

**Close when:** the checker passes on OLN-authored prose, the documented exceptions are
explicit, and the `licence`/`license` field decision is recorded (or a migration is planned).

An agent may build the checker and prepare a list, but must not bulk-edit approved records or
choose the field-name migration.

## 9. Review the accessible clinical authoring demonstrator

**Page:** `/authoring.html`. **Configuration:** `config/authoring-demonstrator.json`.
**Status:** maintainer-approved draft (2026-12-08), not a record, finding, clinical guidance or
conformance claim. Clinical and accessibility practitioner review is still not recorded. It adds
no evidence and no claim.

The page brings 11 approved records into an 8-item checklist and reports, for each item, whether
the named records hold public evidence, claims without public evidence, or no linked claim.

**Decide:**

- Is a patient-facing clinical intake form, represented as a FHIR Questionnaire, the right
  artifact for this demonstration, or is another clinical artifact more useful?
- Are the eight checklist items the right ones? In particular, is the split between interface
  accessibility, clinical semantics, terminology and provenance right?
- Read the sources behind the items marked “public evidence present”. Does the evidence actually
  support the item, or only a neighbouring point? The page deliberately reports record-level
  evidence, not item-level proof.
- What must a clinician and an accessibility practitioner add before the artifact could be used
  with patients? Record the gaps rather than filling them from memory.
- Should this become a public question, methodology and experiment record? If yes, that is a
  separate review with its own evidence; do not publish the draft as a finding.

**Close when:** a clinician and an accessibility practitioner have reviewed the page and either
recorded the changes they want or recorded that they read it and found nothing to change. An
agent may apply the wording changes and stage a record, but must not approve it or claim the
review happened.

## 10. Apply the 2026-12-09 link-check updates

Issue #6 stays open until a `check-links` run reports no `broken`, `error` or `unreachable` URL.
Five updates are staged on `main` (PR #127 and #129) and awaiting approval. Staging does not
clear the check — `core/links.py` reads records, not updates — so applying them is the step
that does:

| Record | What the update does |
|---|---|
| `terminology-server-comparison` | OpenMRS Talk moved to `talk.openmrs.org` (same topic 45537) |
| `govstack-health-infrastructure` | GovStack architecture page moved to `/architecture/6-cross-functional-requirements` |
| `govstack-accessibility-requirement-disagreement` | 6.4 Quality moved to `/6.4-quality` |
| `gdhf-2026-open-source-repositories` | Drops the two dead Tamanu URLs, withdraws the dual-licence claim, records why |
| `gdhf-2026-exhibit-leads` | Drops the dead Tupaia URL, withdraws the GPL-3.0 claim, records why |

```sh
# Staged updates are committed to main; a feature branch cut before them will not have them.
git switch main && git pull

# One line per staged update. The first word on the line is the record id.
python3 scripts/oln.py updates
```

Then approve each one by its record id — never by a pull-request number:

```sh
python3 scripts/oln.py approve terminology-server-comparison --update \
  --reviewer "Mike Gifford" --note "OpenMRS Talk moved to talk.openmrs.org; same topic 45537"
python3 scripts/oln.py approve govstack-health-infrastructure --update \
  --reviewer "Mike Gifford" --note "Architecture page moved to /architecture/6-cross-functional-requirements"
python3 scripts/oln.py approve govstack-accessibility-requirement-disagreement --update \
  --reviewer "Mike Gifford" --note "6.4 Quality page moved to /6.4-quality"
python3 scripts/oln.py approve gdhf-2026-open-source-repositories --update \
  --reviewer "Mike Gifford" --note "BES repositories removed; unverifiable licence claim withdrawn"
python3 scripts/oln.py approve gdhf-2026-exhibit-leads --update \
  --reviewer "Mike Gifford" --note "BES repositories removed; unverifiable licence claim withdrawn"
```

If `updates` prints "No staged updates", you are almost certainly on the wrong branch. Check
`git status -sb` and `git log --oneline -3`; the updates are on `main`, and a branch cut before
them will not have them.

The BES wording needs your reading, not just approval. The update withdraws two licence claims
that were read on 2026-12-02 from repositories that now return 404, and records that BES's own
page states Tamanu is GPL v3. Public copies of Tupaia (`ainsofs/tupaia`, `software4health/tupaia`)
carry the older "Tupaia Open Source License" of July 2020, so they cannot corroborate the GPL-3.0
reading and are not cited. Details in `docs/review/link-check-2026-12-09.md`.

The GovStack MCP endpoint is now excepted in `config/link-check-exceptions.json`; you reproduced
the 405 and are reporting it upstream. `ospo-alliance.org` responds again and needs nothing.

**Close when:** all five updates are applied and the next Monday run is clean. `canada.ca`,
`sac-isc.gc.ca`, `www.gdhf.digital` and `www.digitalhealthtraining.org` did not connect from the
maintainer network on 2026-12-09 but were fine earlier that day or on the 2026-12-07 runner; the
runner's run decides those.

## What is already done, so a reviewer does not redo it

- All three records are approved public records with a pinned revision and a readable source
  title (applied 2026-12-02, agent baseline).
- `skill-review` writes a worksheet per record with the pinned links, the tracked files and the
  staging commands.
- Validation reports 0 errors, 0 warnings.

## What an agent must not do

- Tick these boxes, claim a review happened, or write the answers.
- Attach evidence it did not read, or change `verification`.
- Approve an update to these records.
