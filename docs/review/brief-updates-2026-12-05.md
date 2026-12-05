# One-page brief: remaining staged updates

Nine updates remain. The five below are the next batch. Read the diff and the named source before
applying. This is a recommendation, not an approval.

| Update | What changes | Read | Recommendation | Risk |
|---|---|---|---|---|
| `gdhf-2026-ai-commons-day-two` | Indian School clarification; published procurement deck; corrected procurement paragraph | The presenter's procurement deck and the updated paragraph | Apply only if the new paragraph matches the deck and the “institution in India” wording is precise | Highest: it changes a public correction and a sensitive description |
| `gdhf-2026-policy-dialogue` | WHO digital-health-wallet announcement; EB160 agenda and strategy papers | WHO announcement and the two EB160 PDFs | Apply if the text says **intent** or **initiative**, not an operating programme | Medium: new external sources |
| `gdhf-2026-summary` | Day-three section, claims, evidence and related links | The summary diff | Apply after reading the day-three summary; it is the largest diff | Medium: many links, easy to overstate |
| `dpg-maturity-assessment` | What the self-assessment landing page says; new claims and evidence | The landing page and the record's login boundary | Apply if the record still says the questions are behind a login | Medium: new claims |
| `health-open-health-stack` | Linux Foundation and Google launch announcements | Both announcements | Apply if “intent to launch” is preserved | Medium: “launch” can overstate |

## Apply

```sh
python3 scripts/oln.py approve <record-id> --update \
  --reviewer "Mike Gifford" --note "<what you checked>"
```

## After this batch

- `fhir-openehr-shared-vocabulary` — with terminology.
- `oln-automated-checks-experiment`, `procurement-ditap`, `wsg` — with GovStack.

Do not apply those four until their clusters are settled.
