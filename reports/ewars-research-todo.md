# EWARS research todo

Date: 2026-12-04. Status: planning note; no OLN records created yet.

## What EWARS means, and why the name is ambiguous

The acronym covers at least three different things, and a record that conflates them will be
wrong:

1. **WHO's emergency surveillance system** — EWARS (Early Warning, Alert and Response System),
   delivered as **EWARS Mobile** (formerly EWARS-in-a-Box): a web application plus an Android
   app, a local server and a hardware kit, used in humanitarian emergencies.
2. **TDR/WHO's climate-sensitive disease forecasting tools** — **EWARS-csd** and **EWARS Plus**:
   R/INLA models and dashboards that predict dengue, chikungunya, Zika, cholera and malaria from
   climate and entomological indicators.
3. **Country implementations of EWAR** — the generic Early Warning, Alert and Response approach,
   sometimes integrated with or built in **DHIS2** (Bangladesh, Palestine, Nepal and others).

Any OLN record should say which one it means. The WHO operational guide uses **EWAR** for the
generic approach and **EWARS** for the system; EWARS-csd is a separate TDR product.

## Open-source projects around EWARS

Yes, but mostly around the modelling and DHIS2 edges, not the core EWARS Mobile app.

| Project | What it is | Licence | Evidence | Caveat |
|---|---|---|---|---|
| **EWARS-csd** (`Laith-hk/AUTO-EWARS-csd`) | R/INLA prediction tool for climate-sensitive diseases; WHO/TDR; deployed in 19 countries including Ethiopia | **GPL-3.0** | GitHub metadata; PATH Global Goods Guidebook Climate Annex (CC BY-SA 4.0) lists the source code and GPL-3.0 | A forecasting/model tool, not the emergency EWARS Mobile platform |
| **EWARS Plus** (`maquins/ewars_Plus_v2`, `ewars_Plus`, `ewars_dashboard`) | R/Shiny dashboards and models for dengue/climate early warning; TDR/WHO lineage | `ewars_Plus_v2` **GPL-3.0**; `ewars_Plus` and `ewars_dashboard` **no licence detected** | GitHub metadata and READMEs; TDR/PAHO material | Partial and uneven licensing; not the WHO emergency system |
| **`dhis2/ewarsconnector`** | R utilities to connect EWARS Local Plus with DHIS2 | **CC0-1.0** | GitHub metadata | A 2023 package stub with a placeholder README; little evidence of use |
| **`chap-models/chapkit_ewars_model`** | A modified WHO EWARS Bayesian INLA model packaged as a FastAPI service for DHIS2 CHAP | **GPL-3.0** | GitHub metadata | A forecasting model, not a surveillance platform |
| **DHIS2** | Open-source health information platform; used for EWAR/EWARS in some countries | **BSD-3-Clause** | GitHub metadata; WHO Bangladesh says EWARS was integrated with DHIS2; HISP Palestine describes e-WARS with DHIS2 | A platform, not EWARS itself |
| **Go.Data** | WHO outbreak investigation and contact tracing tool | **GPL-3.0** | GitHub metadata | Adjacent, not EWARS |
| **SORMAS** | Surveillance, outbreak response and management system | **GPL-3.0** | GitHub metadata | Adjacent, not EWARS |
| **DHIS2 CHAP** | Modelling platform that can run an `ewars_plus` optional service | **AGPL-3.0** | GitHub metadata; CHAP docs | A modelling platform, not the EWARS app |
| **EWARS Mobile** | WHO's Android app, distributed as an APK with the EWARS kit | **Not verified** | WHO mobile user guide (CC BY-NC-SA 3.0 IGO) links the APK; no public source repository or licence found | A 2023 comparison table says "Open Source Code: Yes" for EWARS, but gives no repository or licence. Do not repeat that claim without a source. |

**Bottom line:** EWARS-csd and parts of EWARS Plus are genuinely open source under GPL-3.0.
DHIS2, Go.Data, SORMAS and CHAP are open-source platforms in the same ecosystem. The core WHO
EWARS Mobile app does not appear to be publicly open source; the evidence is a distributed APK,
not a repository.

## Source status for the seven links

| Link | Read? | What it gives | Limits |
|---|---|---|---|
| [WHO EWARS page](https://www.who.int/emergencies/surveillance/early-warning-alert-and-response-system-ewars) | Yes | EWARS Mobile (formerly EWARS-in-a-Box); purpose-built software; 60 phones/laptops/local server; ~US$15,000; ~50 clinics/500,000 people; deployments and guidance | No source code, licence or architecture detail |
| [OpenWHO channel](https://openwho.org/channel/Early+Warning+Alert+and+Response+System/541847) | Page only | Course channel exists | The page is JavaScript-rendered; course content was not read |
| [PMC review, Rohingya 2017–18](https://pmc.ncbi.nlm.nih.gov/articles/PMC6199978/) | Yes | Web + Android app; 2015 origin; 60 phones/tablets/local server; ~100 alerts/week, most discarded; offline limitation; 151 facilities, ~700,000 people | A single implementation; no independent impact evaluation |
| [UNHCR operational guide (PDF)](https://emergency.unhcr.org/sites/default/files/2024-01/EWAR%20in%20emergency.pdf) | Yes | 208-page WHO EWAR guide: signal–event–alert–response, IBS/EBS, alert thresholds, software requirements, EWARS-in-a-box, preparedness checklists | Guidance, not an evaluation |
| [Springer review](https://www.springermedizin.de/a-review-of-the-performance-of-the-early-warning-alert-and-respo/51508400) | No | — | Redirects to an SSO/paywall; not read |
| [ClimaHealth Ethiopia case](https://climahealth.info/resource-library/developing-early-warning-alert-and-response-systems-ewars-to-combat-climate-sensitive-diseases-in-ethiopia/) | No (403) | — | The PATH Global Goods Guidebook Climate Annex PDF was read instead; it covers EWARS-csd, including Ethiopia |
| [WHO EWARS presentation (PDF)](https://cdn.who.int/media/docs/default-source/documents/emergencies/ewars-presentation.pdf?sfvrsn=9bf14b42_2) | Downloaded | Presentation material | Not yet read slide by slide |

## Research questions

1. **Definition.** What is the authoritative description of EWARS Mobile vs EWARS-csd vs EWARS
   Plus vs EWARS Local Plus vs EWARS-in-DHIS2? Which is current in 2026?
2. **Open source.** Which components are open source, under which licence, with which public
   repository and maintainer? Is the EWARS Mobile source available to implementing governments
   under a non-public licence?
3. **Implementation.** How have Bangladesh, Ethiopia, Nepal, Palestine, Mauritania, Mozambique,
   Fiji, Nigeria and Mexico implemented or adapted EWARS? What did they change?
4. **Evaluation.** What is the evidence on timeliness, sensitivity, positive predictive value,
   false-alert burden, cost per alert, and response? Are there independent evaluations, or only
   programme reports?
5. **Failure modes.** What breaks: connectivity, offline use, data quality, case definitions,
   alert thresholds, workforce turnover, supervision, funding, political transition?
6. **Interoperability.** How does EWARS exchange data with DHIS2, HMIS, IDSR, laboratories,
   event-based surveillance (EIOS), ICD-11 and FHIR? What APIs and data models are public?
7. **Sustainability.** What happens after the emergency? Is EWARS re-integrated into the national
   system, abandoned, or maintained as a parallel system? Who pays for the server and support?
8. **Equity and accessibility.** Who is excluded by a phone-based, text-based or English/French
   interface? What about low literacy, disability, gender, older users and community reporters?
9. **Procurement.** What does a kit cost, what is the licence and support model, and what should
   a government require in a contract for local ownership and exit?
10. **OLN structure.** Which parts belong in a resource, a question, a disagreement, or a lesson?

## Tasks

- [ ] **T1 — Define the family.** Write a one-page vocabulary of EWAR, EWARS, EWARS Mobile,
  EWARS-in-a-Box, EWARS-csd, EWARS Plus, EWARS Local Plus, EWARS-in-DHIS2, with a source for each.
- [ ] **T2 — Verify open-source claims.** For each repository, record the licence, owner, latest
  release, default branch and activity; check whether the code matches the deployed tool.
- [ ] **T3 — Ask WHO.** Whether the EWARS Mobile source is available to governments, under what
  terms, and whether the 2023 "open source" table entry is accurate.
- [ ] **T4 — Read the WHO presentation and the Springer review** (if access can be obtained).
- [ ] **T5 — Gather implementation evidence.** At least Bangladesh (Rohingya), Ethiopia
  (EWARS-csd), Nepal (EWARS in DHIS2), Palestine (e-WARS + DHIS2), Mauritania or Mozambique
  (kit deployment), and Fiji or Nigeria.
- [ ] **T6 — Gather evaluation evidence.** Search for independent evaluations of EWARS timeliness,
  sensitivity, PPV, false alerts and cost; separate programme claims from peer-reviewed work.
- [ ] **T7 — Map interoperability.** DHIS2 API, FHIR, ICD-11, NetCDF/HL7 FHIR in EWARS-csd,
  laboratory and IDSR links; identify what is public and what is undocumented.
- [ ] **T8 — Assess accessibility and equity.** Look for evidence on phone access, literacy,
  language, disability and gender; note what the guidance assumes.
- [ ] **T9 — Draft OLN records.** Proposed:
  - `health-ewars` — resource: the WHO EWARS/EWAR system, components, deployments, evidence and
    limits.
  - `health-ewars-open-source` — resource: the open-source landscape above, with licences and
    caveats.
  - `health-ewars-evaluation-question` — question: what evidence shows EWARS improves detection
    and response, and at what cost?
  - Relate them to `health-interoperability`, `health-standards-map`, `health-open-health-stack`,
    `who-dpi-h-reference-architecture`, `health-kill-the-clipboard` and the evaluation framework.
- [ ] **T10 — Check the licence and reuse position.** WHO guidance is often CC BY-NC-SA 3.0 IGO;
  the PATH guidebook is CC BY-SA 4.0; the EWARS-csd code is GPL-3.0. Do not copy text; cite and
  paraphrase.
- [ ] **T11 — Decide what not to claim.** No claim that EWARS is open source overall, that it
  improves outcomes, or that a country's deployment is representative, without evidence.

## Suggested record boundaries

- **`health-ewars`** should be about the system and the operational model, not the models.
- **`health-ewars-open-source`** should be about the code, licences, repositories and the gap
  between "open source" claims and public code.
- **`health-ewars-csd`** may deserve its own record if the climate-sensitive modelling evidence
  is strong enough; otherwise keep it as a section of the open-source record.
- **`health-ewars-evaluation-question`** should keep the impact question open until independent
  evaluations are found.

## Limits already visible

- The WHO pages describe the system, not its code or its evaluation.
- The Rohingya review is a single implementation and reports operational experience, not impact.
- The Springer review is paywalled/SSO-blocked.
- The ClimaHealth page is 403; the PATH guidebook is a proxy, not the country case itself.
- The 2023 comparison table's "EWARS: Open Source Code: Yes" is unsourced and conflicts with the
  absence of a public EWARS Mobile repository.
- No interviews, field visits or procurement documents have been obtained.
