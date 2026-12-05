# Block 1 — the nine staged updates, one worksheet each

Written 2026-12-05. Nine updates were `pending` when this was written. **Eight have since been
applied** (sections 1, 2, 3, 4, 5, 7, 8, 9). **One remains held deliberately**:
`fhir-openehr-shared-vocabulary` (section 6) waits for the terminology decisions, because it
changes that record's conclusion. This document is a reading aid, not an approval and not a
change to any record.

Each section says what the update changes, which sources it adds inline, what a reviewer has to
decide, and the command that applies it. Read the section, decide, apply one update at a time.

```sh
python3 scripts/oln.py approve <record-id> --update \
  --reviewer "Mike Gifford" --note "<what you checked>"
python3 scripts/oln.py validate
python3 scripts/oln.py build
```

Do not apply several in one commit: each creates its own applied update and review-history entry.

## Summary and an order

| # | Record | What it changes | Risk | Recommendation |
|---|---|---|---|---|
| 1 | `gdhf-2026-summary` | Adds the whole day-three section, a claim, evidence and 21 links | largest diff; agenda-derived prose | **applied 2026-12-05** |
| 2 | `health-open-health-stack` (applied) | Adds the Linux Foundation and Google launch posts | must keep "intent to launch" | applied 2026-12-05 |
| 3 | `dpg-maturity-assessment` (applied) | Adds what the self-assessment landing page says | questions still behind login | applied 2026-12-05 |
| 4 | `gdhf-2026-policy-dialogue` (applied) | Adds WHO wallet initiative and EB160 documents | carries WHO's wording, not Thailand's | applied 2026-12-05 |
| 5 | `gdhf-2026-ai-commons-day-two` | Adds the published procurement deck and Calibrate | keeps the `indian` validator warning | **applied 2026-12-05** |
| 6 | `fhir-openehr-shared-vocabulary` | Adds Sparked/AUCDI and changes the conclusion | changes a shared-vocabulary finding | **held** for the terminology block |
| 7 | `oln-automated-checks-experiment` (applied) | Adds two links | none public until GovStack is approved | applied 2026-12-05 |
| 8 | `procurement-ditap` (applied) | Adds one link | none public until GovStack is approved | applied 2026-12-05 |
| 9 | `wsg` (applied) | Adds two links | none public until GovStack is approved | applied 2026-12-05 |

All sections except 6 are applied. Section 6 stays held until the terminology block.

---

## 1. `gdhf-2026-summary` — the day-three section

**Applied 2026-12-05.** The four editorial readings were accepted as editorial, and the two
approval-status statements were checked against the records they name. The section below is kept
as the reasoning that led to it.

**Staged** 2026-12-04. **Base** approved. **Origin:** "add a day-three section".

### What changes

The summary gains a sentence naming day three's records. The notes gain 30 paragraphs and
bullets: the day-three sessions captured on the day, the conversations, desk research done that
day, the programme read from the agenda data, and four editorial readings. `next_steps` drops "Day three
… is not yet covered". `verification_note` says the day-three section draws on pending records
and agenda data, and that programme entries are scheduled, not attended.

Two small factual corrections ride along:

- The day-two paragraph said the captured records "is a pending record that has not yet been
  reviewed". It now says *"All four records have since been approved."* **I checked this**: the
  four day-two captured records are `gdhf-2026-ai-commons-day-two`, `gdhf-2026-open-models-panel`,
  `people-led-ai-in-health` and `dpg-registry-health`, and all four are now approved.
- The day-three paragraph says *"The first is an approved record; the others are pending."* Also
  correct: `gdhf-2026-ohs-foundation-session` is approved; `kobotoolbox-qualitative-ai-workflows`,
  `gdhf-2026-pacific-digital-health-academy`, `gdhf-2026-ai-evals-four-levels` and
  `gdhf-2026-pacific-clinical-data-workshop` are pending.

### Sources

No new source URLs. One source position is revised (`https://ohs.foundation/` is not this
update's — see update 2). New evidence attaches to the new claim `gdhf-day-three-programme`
using the existing agenda file:

- `https://www.gdhf.digital/js/agenda-2026.js` — "The agenda data lists these sessions on 4
  December with their times, formats and descriptions: s110 (9:40), s121 (11:25) and s126
  (14:00) on…"

New claim `gdhf-day-three-programme`: "The forum's agenda for 4 December 2026 included sessions
on financing digital health after aid cuts, a workshop on validating AI applications for care,
WHO's implementation facilitation guide for SMART Guidelines digital adaptation kits, and a
closing plenary from 15:15 to 16:00."

### What a reviewer has to decide

1. **Do the four editorial readings stay?** They are the parts a person must own: power and
   ownership before technology; evaluation moving from the model to its use; "openness came in
   layers"; and who is counted, where accessibility is still rare. Each is marked
   "Editorial reading, not a source claim."
2. **Is the disclosure acceptable?** The openness reading ends with a disclosure that the
   section was drafted with Claude Code, and that Anthropic backs the OHS Foundation and is
   KoboToolbox's backup model. That is unusually direct; decide whether it is the right level.
3. **Agenda-derived sessions.** Several paragraphs describe sessions the maintainer did not
   attend, marked as scheduled. Decide whether that is clear enough, or whether they belong in
   a separate section.

### Risk

The largest diff in the block. It links 21 new records, several pending, so the public page will
show fewer links than the record holds until those are approved (the build filters them).

```sh
python3 scripts/oln.py approve gdhf-2026-summary --update \
  --reviewer "Mike Gifford" --note "read the day-three section, the editorial readings and the two approval-status statements"
```

---

## 2. `health-open-health-stack` — the launch announcements

**Staged** 2026-12-03. **Base** approved. **Origin:** "add the Linux Foundation and Google launch
announcements, at the maintainer's request".

### What changes

Notes gain two paragraphs: what the 9 July 2026 announcements say, and the collision between the
foundation's "AI Commons" pillar and CHAI's "AI Commons for Global Health". `next_steps` gains two
questions: whether the DPG registration moves to the foundation, and the Implementer Program's
terms. `related` gains four records. The `https://ohs.foundation/` source position is updated to
"read 2026-12-03".

### Sources added, inline

- `https://www.linuxfoundation.org/press/linux-foundation-announces-intent-to-launch-open-health-stack-software-foundation-to-advance-open-source-digital-health-innovation`
  — "Linux Foundation Announces Intent to Launch Open Health Stack Software Foundation…".
  Published 2026-07-09; read 2026-12-03. Position: *"The Linux Foundation's announcement, on 9
  July 2026, of its intent to launch the foundation as 'a vendor-neutral, community-led home'…
  Google will contribute the Open Health Stack project, 'including all code and assets', and
  Google.org a $3 million grant… No licence, charter text or launch date is given."*
- `https://blog.google/innovation-and-ai/technology/health/open-health-stack-software-foundation/`
  — "Building the future of global health, together (Google blog)". Published 2026-07-09; read
  2026-12-03. Position: *"Google's post of 9 July 2026, by Fred Hersch (Google Health) and
  Shravya Shetty (Google Research)… transferring its code and assets to the Linux Foundation,
  with a $3 million Google.org grant… The page also carries summaries it labels as generated by
  Google AI."*

### What a reviewer has to decide

1. **Is "intent to launch" preserved?** It is in both the source titles and the notes ("announced
   its intent to launch"). The handover flagged this as the thing to check. It holds.
2. **Is the editorial reading right that UNICEF's quote calls OHS "a Digital Public Good" while
   the registry entry describes the Google-owned suite and expired in January 2026?** That is the
   sharpest sentence in the update. Confirm it is a fair reading of the release.
3. **Name collision.** The record now says the foundation's AI Commons and CHAI's AI Commons for
   Global Health "share a name and partners but are described separately." Keep, or split into a
   separate record?

```sh
python3 scripts/oln.py approve health-open-health-stack --update \
  --reviewer "Mike Gifford" --note "checked that both posts say intent to launch; read the UNICEF and AI Commons paragraphs"
```

---

## 3. `dpg-maturity-assessment` — what the landing page says

**Staged** 2026-12-05. **Base** approved. **Origin:** "Record what the self-assessment site says,
now that its landing page can be read".

### What changes

The summary no longer says the site "could not be read here". It says the site was read on 5
December, names seven pillars and nine indicators, and says the questions sit behind a login. A
new paragraph quotes the landing page. New claim `dpg-maturity-seven-pillars` and new evidence on
`https://maturity.digitalpublicgoods.net/`. `next_steps` changes from "read the site in a
browser" to "ask the DPGA, or a product owner with a login, for the nine…".

### Source changed, inline

- `https://maturity.digitalpublicgoods.net/` — landing page read 2026-12-05, blocked 2026-12-03.
  Position: *"The DPGA's maturity self-assessment site, as supplied by the maintainer. On
  2026-12-03 direct requests got a Vercel security checkpoint; on 2026-12-05 the landing page
  was read. It names the 'Universal Software Maturity Self-Assessment Tool': nine indicators
  mapped to seven pillars in a three-step wizard… The questions behind the login were not
  read."*

### What a reviewer has to decide

1. **The login boundary is still stated** — in the summary, the notes and the source position.
   Confirm that is enough, or whether the record should stop asserting anything about the
   questions.
2. **Pillars vs indicators.** The update adds a claim distinguishing the seven pillars
   (governance, security and privacy, open standards, product roadmap, source code, total cost,
   composability) from the Standard's nine indicators. Check the list against the page.
3. **The accessibility conclusion** is unchanged: no source read names accessibility as an
   indicator. The new pillar list strengthens it. Keep as is.

```sh
python3 scripts/oln.py approve dpg-maturity-assessment --update \
  --reviewer "Mike Gifford" --note "read the landing page and checked the seven pillars against it; login boundary still stated"
```

---

## 4. `gdhf-2026-policy-dialogue` — WHO wallet and EB160

**Staged** 2026-12-05. **Base** approved. **Origin:** "Add what WHO's site shows on the wallet
initiative and the EB160 digital health items".

### What changes

A new paragraph records what WHO's site showed on 5 December. Two new claims and two new
evidence entries. `next_steps` and `verification_note` updated.

### Sources added, inline

- `https://www.who.int/news/item/23-03-2026-who-and-partners-launch-new-initiative-to-expand-use-of-digital-health-wallets`
  — "WHO and partners launch new initiative to expand use of digital health wallets". Published
  2026-03-23; read 2026-12-05. Position: *"…a three-year initiative with the Alliance for Health
  Policy and Systems Research and the Temasek Foundation to help ASEAN Member States move from
  paper records to digital health wallets, verified through the Global Digital Health
  Certification Network and built on HL7 FHIR and the International Patient Summary. It does not
  name the pilot countries."*
- `https://apps.who.int/gb/ebwha/pdf_files/EB160/B160_1-en.pdf` — "Executive Board 160th
  session: provisional agenda (EB160/1)". Dated 2026-11-19; read 2026-12-05. Position: *"Item 13
  is the draft global strategy on digital health 2028–2033, with 13.1 on safe and trustworthy AI
  in health. No item mentions health data interoperability or Thailand's proposal."*
- `https://apps.who.int/gb/ebwha/pdf_files/EB160/B160_14-en.pdf` — "Draft global strategy on
  digital health 2028–2033 (EB160/14)". Dated 2026-11-27; read 2026-12-05. Position: *"It calls
  for digital ecosystems built on open standards… avoiding proprietary or siloed architectures
  and lock-in. It does not mention Thailand's proposed resolution."*
- `https://www.gdhf.digital/js/agenda-2026.js` — agenda data, read 2026-12-05 (already cited;
  position added or revised).

### What a reviewer has to decide

1. **Who's claim, whose resolution.** The update keeps the distinction: WHO announced a wallet
   initiative but did not name Thailand or the pilot countries; the minister's slide is
   Thailand's. Confirm the record does not merge them. It does not, but it is close.
2. **"Draft strategy" vs adopted.** EB160/14 is the Director-General's report carrying a draft
   for WHA80. Check that nothing reads as adopted policy.
3. **New claim wording**, `who-dhw-initiative`: "In March 2026 WHO, the Alliance for Health Policy
   and Systems Research and the Temasek Foundation launched a three-year initiative…". It says
   "launched"; WHO's own headline says "launch". Accept?

```sh
python3 scripts/oln.py approve gdhf-2026-policy-dialogue --update \
  --reviewer "Mike Gifford" --note "checked that WHO's page does not name Thailand and that the strategy is still a draft for WHA80"
```

---

## 5. `gdhf-2026-ai-commons-day-two` — the procurement deck

**Applied 2026-12-05.** The owner accepted the standing `indian` warning on the official
institution name rather than dropping the name; the note in `review_history` records that
decision. The section below is kept as the reasoning that led to it. The lint fix is a separate
change.

**Staged** 2026-12-04. **Base** approved. **Origin:** clarify the Indian School of Business,
preserve the previously applied evidence list, add the published procurement deck and check the
procurement paragraph against it.

### What changes

The procurement paragraph is rewritten against the now-published 24-slide deck: it names the
method's numbers (experts agree 63%, the judge 50%, revised to 95%; 350 public examples, 2,000
private tests), the languages (Hindi, Kannada, Tamil) and Calibrate. A new claim
`ai-commons-procurement-own-evaluation` and new evidence. The evidence list is restored to 9
entries: **+1, −0** — nothing already applied is removed.

### Sources added, inline

- `https://www.amandalmia.com/ai-commons-gdhf-calibrate-procurement/` — "Procurement · Inside the
  AI Commons (The Agency Fund, slides)". Read 2026-12-05. Position: *"…a 24-slide web deck with
  speaker notes… No licence or date is shown."*
- `https://calibrate.artpark.ai/` — "Calibrate: AI agent evaluation for non-profits". Read
  2026-12-05. Position: *"It calls Calibrate open source, built by ARTPARK at IISc and funded by
  the Government of Karnataka, and names artpark-sahai-org/calibrate on GitHub as its full
  codebase."*

### The decision this one needs first

**The `indian` validator warning.** `validate` currently reports:

> `knowledge/gdhf-2026-ai-commons-day-two.json: notes contains 'indian': use Indigenous or the
> specific Nation; keep only inside an official name …`

Today that warning sits on a **pending** record. This update keeps the sentence *"the Indian
School of Business (a business school in India)"*. Applying it moves the warning onto an
**approved** record.

"The Indian School of Business" is the institution's official name, which the rule's own text
allows, but the check cannot tell. Three options:

1. Apply and accept a standing warning on an approved record (validate still passes: warnings are
   not errors).
2. Reword to avoid the string — but the name is the accurate fact, and this would lose it.
3. Fix the check to allow official names in a small allowlist, then apply. This is the honest
   fix but it is code work, outside this block.

My recommendation: 1 now, 3 as a follow-up issue, because blocking a content correction on a lint
is the wrong order of work.

### What a reviewer has to decide

1. The `indian` warning, above.
2. **Do the deck's numbers belong in the record?** The record now quotes 63%, 50%, 95%, 350 and
   2,000 from a slide deck. They are the author's own account of a method, not evaluated results.
   The paragraph reads as method, not findings. Confirm you are comfortable.
3. **Calibrate's licence.** The record says Calibrate "calls it open source" and names the
   repository "whose licence was not checked". Either check the licence or leave that sentence.

```sh
python3 scripts/oln.py approve gdhf-2026-ai-commons-day-two --update \
  --reviewer "Mike Gifford" --note "checked the procurement paragraph against the published deck; accepted the indian lint warning on an official name"
```

---

## 6. `fhir-openehr-shared-vocabulary` — Sparked as a bridge

**Staged** 2026-12-04. **Base** approved. **Origin:** "add Australia's Sparked/AUCDI approach as a
bridge between openEHR and FHIR".

### What changes

The summary's conclusion is extended, not replaced: no dictionary or crosswalk was found, and
Sparked bridges the standards another way. A new claim `sparked-openehr-to-fhir`, new evidence,
and an editorial reading that the shared vocabulary may not need to be a dictionary at all —
meaning can live in a clinician-governed national data set. Three sources added.

### Sources added, inline

- `https://sparked.csiro.au/index.php/products-resources/aucdi/aucdi-openehr/` — "AUCDI and
  openEHR". Checked 2026-12-04. *"openEHR archetypes are one of the inputs to Australia's AUCDI
  and the starting point for most of its data groups; new requirements go to openEHR as change
  requests."*
- `https://sparked.csiro.au/index.php/products-resources/aucdi/aucdi-fhir-and-au-core/` — "AUCDI,
  FHIR and AU Core". Checked 2026-12-04. *"AUCDI specifies what data is necessary, FHIR how it is
  exchanged; AU Core represents the core AUCDI data groups as FHIR artefacts."*
- `https://sparked.csiro.au/wp-content/uploads/2026/11/Sparked_Glossary-2-1.xlsx` — "Sparked:
  Acronyms & Glossary (XLSX)". File dated 2026-11; read 2026-12-04. *"About 100 programme terms…
  A list of terms, not a crosswalk."*

### Why hold

The handover's own order puts this with the terminology cluster, after the CIEL/OCL decisions,
because it changes the record's conclusion. `sparked-csiro` is already approved, so the source
layer is settled; what is not settled is whether this record should now say the "nearest thing"
is a programme rather than a mapping engine. Apply it after the terminology review so the two
records do not contradict each other for a week.

```sh
python3 scripts/oln.py approve fhir-openehr-shared-vocabulary --update \
  --reviewer "Mike Gifford" --note "read the Sparked pages and XLSX; applied with the terminology decisions"
```

---

## 7–9. The three GovStack links

**Staged** 2026-12-04, all approved base, all origin "Link the GovStack cluster (relationship
review needed)". Each changes only `related`. No sources, claims or evidence.

| # | Record | Adds |
|---|---|---|
| 7 | `oln-automated-checks-experiment` (applied) | `govstack-compliance-evaluation` (pending), `govstack-compliance-evidence-question` (pending) |
| 8 | `procurement-ditap` (applied) | `govstack-procurement` (pending) |
| 9 | `wsg` (applied) | `govstack-accessibility-sustainability-question` (pending), `govstack-evaluation-framework` (pending) |

All five target ids exist. They are pending, so the public export drops these links until the
GovStack records are approved — `core/build.py` states that an approved record "can legitimately
name pending or private records while work is in progress; those names are removed from the
public representation rather than rendered as broken links."

### What a reviewer has to decide

1. **Is each link the right target, and is it understated?** e.g. `wsg` → the accessibility and
   sustainability question, and the evaluation framework. Those are broad. Confirm the record
   itself supports pointing there rather than at a narrower GovStack record.
2. Nothing else: there is no text change to read.

```sh
python3 scripts/oln.py approve oln-automated-checks-experiment --update \
  --reviewer "Mike Gifford" --note "checked both related ids exist and the link is not overstated"
python3 scripts/oln.py approve procurement-ditap --update \
  --reviewer "Mike Gifford" --note "checked govstack-procurement is the right target"
python3 scripts/oln.py approve wsg --update \
  --reviewer "Mike Gifford" --note "checked both related ids exist and the links are not overstated"
```

---

## After the block

- Refresh `docs/STATUS.md` counts (records, staged updates, links).
- If the day-three records behind worksheet 1 move, re-check the summary's
  "The first is an approved record; the others are pending" sentence.
- Issue #45 is stale either way; the block does not close it.
