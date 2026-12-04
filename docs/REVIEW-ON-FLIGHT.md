# Reviewing OLN on a flight

A long flight with no network is good time for the work only a person can do: reading pending
records against their sources, deciding, and reflecting on what you learned. Almost all of OLN
works offline. This guide covers what to do before you leave, on board, and after landing.

Every `oln.py` command below was run with the network cut off on 2026-12-04. The ones marked
**network** belong before departure or after landing.

## What works offline

| You want to | Command | Offline |
|---|---|---|
| Read pending records as readers would see them | `preview`, then open `preview/index.html` | yes |
| See what is waiting | `review`, `updates`, `questions`, `drafts` | yes |
| Read the sources behind them | `local/offline/index.html` (made before you leave) | yes |
| Check a record after editing it | `validate`, `doctor` | yes |
| Approve or reject a record, apply or reject a staged update | `approve`, `reject`, `approve --update` | yes, see [Deciding](#deciding) |
| Prepare a skill review | `skill-review --record ID` | yes, with the upstream cloned beforehand |
| Reflect | `reflect`, `draft`, `capture`, `question`, `lesson`, `graph build`, `graph suggest` | yes |
| Run the tests | `python3 -m unittest discover -s tests -b` | yes |
| Save source copies | `offline-pack` | **network** |
| Check that sources still resolve | `check-links` | **network** |
| Push, open a pull request, ask an AI assistant | `git push`, Claude Code | **network** |

OLN has no runtime AI (`ai.provider: none`). The local MCP server runs offline but shows only
approved records, and an assistant needs a network to use it.

## Before you leave (about 20 minutes, with a network)

```sh
git switch main && git pull                 # the latest records and this guide
python3 scripts/oln.py preview              # preview/ includes pending records
python3 scripts/oln.py offline-pack         # copies of their sources, in local/offline/
export OLN_REVIEWER="Mike Gifford"          # approve and reject refuse to run without a name
```

`offline-pack` saves one copy of every source and evidence URL cited by pending records and
staged updates (on 2026-12-04: 17 records and 110 sources; about 30 MB from a network that
blocked a fifth of them, so expect more on yours). It skips files over 25 MB
(`--max-mb` changes that), and a rerun fetches only what is missing. Open
`local/offline/index.html` before you leave. A site that refused the request is listed as
**Not saved**; open those links in a browser and save the page or PDF yourself if you need
it. The pack never commits, builds or publishes the copies, and each source keeps its own
licence: they are for your reading only.

GitHub pages save poorly. Clone the repositories you will read instead, into `local/` so
nothing is committed (about 75 MB in all):

```sh
mkdir -p local/upstream && cd local/upstream
# Skill reviews (docs/HUMAN-TODO.md items 1-3), at the pinned revision, not main
git clone -q --filter=blob:none https://github.com/mgifford/accessibility-skills
git -C accessibility-skills checkout -q 3f7adea
git clone -q --filter=blob:none https://github.com/mikemai2awesome/agent-skills mai-agent-skills
git -C mai-agent-skills checkout -q 5ca6fcf
git clone -q --filter=blob:none https://github.com/zivtech/accessibility-skills zivtech-accessibility-skills
git -C zivtech-accessibility-skills checkout -q f3493f7
# GovStack records (item 5): the specifications and the GovSpecs 2.0 repositories they cite
for r in specifications specification-framework govstack-process govstack-registry \
         transition-specs govstack-skills; do
  git clone -q --depth 1 "https://github.com/GovStackWorkingGroup/$r" "govstack-$r"
done
# The Calibrate deck, to check the AI evaluation record's paraphrases against the slides
git clone -q --depth 1 https://github.com/dalmia/gdhf-aho
cd ../..
```

`govstack-skills` has no licence: read it, but do not copy from it into a record.

Also copy your conference photos to the laptop, outside the repository. Several records
paraphrase slides, and you are the only reviewer who can check a paraphrase against the photo.

## On the flight

### Reviewing a record

Open the card in `preview/index.html` and the record's sources in `local/offline/index.html`
side by side. The governance checks (`governance/GOVERNANCE.md`), as far as they can be done
offline:

1. **The summary matches what the sources say.** Read the saved copy, not the record's
   description of it. Each source's `position` should say what that source says, kept separate.
2. **Each claim's evidence supports it** with the stance it gives (`supports`, `informs`,
   `contradicts`), and the `limitations` are honest.
3. **Slide paraphrases match your photos.** Text read from a photo is a draft, not a quotation.
4. **Licence and redistribution position are known**, and `ai_processing` is right.
5. **Nothing private:** no contact details, no personal data beyond someone's public role, no
   identifiable faces in attached images, no browser bookmarks or notifications in screenshots.
6. **Editorial readings are labelled** as such, and Indigenous terms follow
   `docs/TERMINOLOGY.md`.
7. **Relations:** a `documented` relation names a claim with supporting evidence; `proposed`
   and `hypothesis` relations read as "not a finding" on the card.
8. **AI assistance is disclosed** in `assisted_by`, and the record does not claim verification.

The one check you cannot do offline is that each source is **real and reachable now**. That
waits for `check-links` after landing.

### Deciding

Choose one and use it for the whole flight:

- **Decide now, approve after landing.** Keep a private log, for example
  `local/review-log.md`, with one line per record: id, decision, and the note you will give
  `approve`. After landing, run `check-links`, then the approvals.
- **Approve on board, check before pushing.**
  `python3 scripts/oln.py approve ID --note "Sources read from offline copies saved 2026-12-04; links rechecked before push"`.
  Approval only changes files on your laptop. Nothing reaches the site until the commit is
  pushed and merged into `main`, so run `check-links` before you push.

To reject: `python3 scripts/oln.py reject ID --note "Why"`. The rejection stays in the record's
review history.

### Correcting a record

A **pending** record is an ordinary file: edit `knowledge/ID.json` in any editor, then run
`python3 scripts/oln.py validate`. An **approved** record is immutable. Write what should
change in your log, and stage it as an update after landing (or ask an assistant to).

### Staged updates

`python3 scripts/oln.py updates` summarises each change; the full proposal is in
`knowledge/updates/ID.json`. Their new sources are in the offline pack too. Apply one with
`approve ID --update --note "Why"`, or discard it with `reject ID --update`.

### Skill reviews

`python3 scripts/oln.py skill-review --record accessibility-skills` writes a worksheet to
`local/reviews/skills/`. Read the clone in `local/upstream/` (already at the pinned revision)
and answer the worksheet's questions. The procedure is in `docs/SKILL-REVIEW.md`.

## Reflecting

```sh
python3 scripts/oln.py reflect --since 2026-11-30 --write local/reflection-gdhf-2026.md
python3 scripts/oln.py questions
python3 scripts/oln.py graph build && python3 scripts/oln.py graph suggest
python3 scripts/oln.py draft "GDHF 2026: what I am taking home" --event gdhf-2026 --topic health
```

`reflect` lists what was captured since a date; it does not summarise. `graph suggest` offers
connections between records as candidates, not findings. `draft` writes a private note to
`local/drafts/`; `promote` turns the part you want to share into a pending record later.
`question` and `lesson` create pending records directly, so keep anything private in a draft.

Some questions the week's records raise:

- Where did accessibility appear, and where was it missing? The four-level evaluation framework
  does not name it; Calibrate lists voice testing; AUCDI Release 3 has a functional ability
  group with assistive devices.
- Where did governance come before the technology, and where after? The Pacific CDI workshop
  contrasted the two paths.
- What was called open, and what could you check? See `gdhf-2026-open-source-status`.
- Whose data is counted? Compare sex and gender data with women's health in AUCDI, and the
  forum's gender sessions.
- Which approaches were built for low-resource settings, and which were adapted downward?
- What will you ask each presenter for? Each record's `next_steps` lists the open questions.
- What changes for your own projects: Drupal, Open Care Commons, the OHS Foundation?

## After landing

```sh
python3 scripts/oln.py check-links                      # network; or --record ID
python3 scripts/oln.py validate
python3 -m unittest discover -s tests -b
git switch -c review-after-flight && git add -A knowledge && git commit -m "Review decisions"
git push -u origin review-after-flight                  # then open a pull request
```

If a link fails, decide whether the record still stands before you push. A blocked response is
advisory, not necessarily a dead link.

## This trip's queue (written 2026-12-04)

Run `review` and `updates` for the current list. Suggested order, freshest memory first:

1. **GDHF 2026 sessions and conversations you were part of:** `gdhf-2026-pacific-clinical-data-workshop`,
   `gdhf-2026-ai-evals-four-levels`, `gdhf-2026-pacific-digital-health-academy`,
   `gdhf-2026-gender-digital-health`, `alvin-marcelo-capacity-building`. Check them against
   your photos and memory.
2. **The staged update to `fhir-openehr-shared-vocabulary`**, alongside the Pacific workshop:
   both concern AUCDI as a bridge between openEHR and FHIR. Then the updates to
   `gdhf-2026-open-models-panel` and `health-open-health-stack`.
3. **The seven GovStack records** (`docs/HUMAN-TODO.md` item 5), with the clones.
4. `kobotoolbox-qualitative-ai-workflows` and `language-data-clear-global-common-voice`.
5. **The three skill reviews** (items 1 to 3), if there is time.

## Limits

- A saved copy shows what the source said when it was saved, not now. The record's revision
  and `check-links` are still needed.
- Some sites refuse automated requests. The pack records the refusal and does not work around
  it.
- The preview is a local build. It shows pending records that the public site does not, and
  staged updates appear only through `updates`.
- Copies, clones, drafts and logs in `local/` are private by convention, not encryption. Do not
  leave the laptop unlocked.
