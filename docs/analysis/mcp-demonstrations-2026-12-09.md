# MCP demonstration library (deterministic retrieval)

Generated 2026-12-09; snapshot 12cd206c4c90.111a131c1b37.

Actual local MCP calls for three questions. No model was called and no MCP Dojo replay was produced. These show the evidence an agent would receive; they do not show that an agent used it correctly.

These are **not MCP Dojo recordings**. No model was called. They show the evidence an agent would receive for each question, with the exact query, snapshot and result size so a person can reproduce the call.

## How do openEHR and FHIR complement each other?

- Query: `openEHR FHIR complement`
- Tool: `get_research_bundle` with `{"query": "openEHR FHIR complement", "limit": 4, "depth": 0}`
- Snapshot: `12cd206c4c90.111a131c1b37`
- Result: 41937 bytes, 4 records, 18 claims, 0 challenging evidence items, 28 source references
- Purpose: Multiple sources, claim-level evidence and distinct architectural responsibilities.

Records:
- `govstack-health-standards-division-question` — How can FHIR, openEHR and GovStack specifications be used together without duplicating responsibilities? (`https://mgifford.github.io/oln/records/govstack-health-standards-division-question/`)
- `fhir-openehr-shared-vocabulary` — Is there a shared dictionary of FHIR and openEHR terms, and what would one need? (`https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/`)
- `sparked-csiro` — Sparked (CSIRO): Australia's FHIR accelerator, built on openEHR archetypes (`https://mgifford.github.io/oln/records/sparked-csiro/`)
- `govstack-health-infrastructure` — GovStack and health DPI: shared horizontal capabilities, separate clinical standards (`https://mgifford.github.io/oln/records/govstack-health-infrastructure/`)

Claims with evidence:
- `fhir-openehr-shared-vocabulary#oln:mgifford-oln:claim:fhir-openehr-shared-vocabulary:composition-two-meanings`: FHIR and openEHR both define a 'Composition' with different scope: in openEHR it is the primary data container and the unit of modification, transmission and attestation of the record; in FHIR it is the basic structure from which documents are built.
- `fhir-openehr-shared-vocabulary#oln:mgifford-oln:claim:fhir-openehr-shared-vocabulary:fhir-comparison-hl7-only`: FHIR R5's comparison appendix covers FHIR's relationship to other HL7 standards and does not mention openEHR.
- `fhir-openehr-shared-vocabulary#oln:mgifford-oln:claim:fhir-openehr-shared-vocabulary:fhirconnect-scope`: FHIRconnect, an Apache 2.0 mapping language and engine, maps 24 openEHR international archetypes to 15 FHIR profiles and pairs a small set of data types between the standards.
- `fhir-openehr-shared-vocabulary#oln:mgifford-oln:claim:fhir-openehr-shared-vocabulary:hl7-openehr-joint-groups`: HL7 International and openEHR International have held joint meetings in 2025 and 2026 with joint working groups on aligning their standards.
- `fhir-openehr-shared-vocabulary#oln:mgifford-oln:claim:fhir-openehr-shared-vocabulary:openfhir-terminology-licence`: openFHIR's documentation says its terminology translation service, which uses FHIR ConceptMaps, is not included in the standard licence.
- `fhir-openehr-shared-vocabulary#oln:mgifford-oln:claim:fhir-openehr-shared-vocabulary:sparked-openehr-to-fhir`: Australia's AUCDI starts most of its data groups from openEHR archetypes, and the AU Core FHIR implementation guide represents the core data groups as FHIR artefacts.

Recorded limitations:
- The cited public sources were read on 2026-12-04. The question is framed by OLN; no interview or experiment was conducted, and no answer is claimed.
- Read on 2026-12-04: the FHIR R5 comparison, glossary and Composition pages; openEHR's EHR Information Model and Terminology component; the FHIRconnect paper on arXiv; both FHIR Connect specification READMEs; openFHIR's terminology documentation; and two openEHR press releases. Searches that day for a joint HL7 and openEHR glossary found none. Absence in what was read is not proof that none exists. Added 2026-12-04: Sparked's AUCDI and openEHR, and AUCDI, FHIR and AU Core pages, and its glossary spreadsheet.
- Read on 2026-12-04: Sparked's home page, its AUCDI, AUCDI and openEHR, and AUCDI, FHIR and AU Core pages, and its glossary spreadsheet; AEHRC's 2024 podcast post; CSIRO's June 2026 release, home page and copyright notice. Not read: the podcast episodes, AUCDI Release 3 itself, the AU Core and AU Patient Summary implementation guides, or their licences. Contact details in the CSIRO release were left out.
- The WHO/ITU DPI-H Draft V1.0 PDF was downloaded and searched on 2026-12-04; the component appendix, goals section, conformance sections, standards references and the single GovStack footnote were read. FHIR R4, openEHR, OpenHIE and SMART landing pages were read. Individual building-block specifications were not read. The division-of-responsibilities analysis is OLN's, not the draft's. On 2026-12-08 the evidence layers and the OCC choice were separated; the OCC public draft was read. The OLN mapping remains a proposal and no GovStack-DPI-H implementation was found.

## Which Digital Public Goods were represented at GDHF 2026, and what does the evidence establish about their registration status?

- Query: `GDHF 2026 digital public good registration status`
- Tool: `get_research_bundle` with `{"query": "GDHF 2026 digital public good registration status", "limit": 4, "depth": 0}`
- Snapshot: `12cd206c4c90.111a131c1b37`
- Result: 47276 bytes, 4 records, 22 claims, 0 challenging evidence items, 41 source references
- Purpose: Historical versus current status, evidence limitations and avoiding an unsupported classification.

Records:
- `gdhf-2026-open-source-status` — What is actually open, and registered as a digital public good, in the GDHF 2026 poster projects? (`https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/`)
- `dpg-registry-health` — Digital Public Goods registry: the health subset, December 2026 (`https://mgifford.github.io/oln/records/dpg-registry-health/`)
- `gdhf-2026-summary` — Global Digital Health Forum 2026: what the forum covered (`https://mgifford.github.io/oln/records/gdhf-2026-summary/`)
- `gdhf-2026-exhibit-leads` — Global Digital Health Forum 2026: exhibit, handout, session and conversation leads from day one (`https://mgifford.github.io/oln/records/gdhf-2026-exhibit-leads/`)

Claims with evidence:
- `dpg-registry-health#oln:mgifford-oln:claim:dpg-registry-health:api-stale`: The DPGA's public registry JSON in dpg-api holds 165 records and has not been updated since January 2023.
- `dpg-registry-health#oln:mgifford-oln:claim:dpg-registry-health:dpi-collection`: The DPI collection has 18 DPGs, of which DHIS2 is the only health product.
- `dpg-registry-health#oln:mgifford-oln:claim:dpg-registry-health:health-count`: Of the 259 DPGs, 27 carry the Health sector tag, 89 list SDG 3, 74 mark SDG 3 as primary, and 60 are health or healthcare products on this record's reading.
- `dpg-registry-health#oln:mgifford-oln:claim:dpg-registry-health:org-hosts-no-health`: The DPGAlliance GitHub organisation has 17 repositories, nine archived, and none of them is a health product.
- `dpg-registry-health#oln:mgifford-oln:claim:dpg-registry-health:registry-count`: The registry listed 259 DPGs on 3 December 2026, and the sitemap lists the same number of detail pages.
- `dpg-registry-health#oln:mgifford-oln:claim:dpg-registry-health:renewal-gap`: Nine of the 60 health DPGs have a future review expiry date; the other 51 show no expiry date and were last reviewed more than a year ago.

Recorded limitations:
- Event facts - dates, venue, co-hosts, track names and format - were checked on gdhf.digital on 2026-12-02. The what-this-event-added reading is editorial, drawn from the seven linked records; it is not independently verified. The poster inventory is not verified in this record and is marked unverified there. Attendance and abstract numbers are the organisers' own and were not independently checked. The day-two section, added on 2026-12-04, draws on four linked records, all pending except the registry snapshot, and on the forum's agenda data read on 2026-12-03. Sessions taken from the agenda data are scheduled sessions, not attended ones. The day-three section, added on 2026-12-04, draws on the linked records, most of them pending, and on the agenda data read again on 2026-12-04. Its programme entries are scheduled sessions, not attended ones, and its editorial readings are not verified.
- Content was read from photographs supplied by the maintainer on 2026-12-02. The forum speakers page and the SDSC, Transform Health, AeHIN, MESA, TMI and DIDA pages, the Health Data Governance and OpenFn sites, and the OpenSRP FHIR Core, Tupaia, OpenHEXA, IASO and OpenFn licence files, were read the same day and are linked to the claims they bear on. Not read: the Transform Health progress report, the AeHIN white paper, any Intelehealth study or documentation (its wiki did not load), the Kenyan partogram study (the journal page did not load), the DPGA registry, any THIS page, any other repository or licence file, the WHO SMART site, OpenSRP's, BES's, Integral Global's, Palladium's, FHI 360's, Bluesquare's or BeeHyv's sites (Pax's home page was read), and any public page for the Chiang Mai or Prince of Songkla projects. Contact details in the photographs were deliberately left out.
- The event's own marketing page; it does not verify attendance or programme quality.
- The full session agenda is behind registration, so this page supports the track structure only.

## How should AI agents evaluate and improve web accessibility?

- Query: `WCAG Drupal automated checks accessibility`
- Tool: `get_research_bundle` with `{"query": "WCAG Drupal automated checks accessibility", "limit": 4, "depth": 0}`
- Snapshot: `12cd206c4c90.111a131c1b37`
- Result: 21547 bytes, 4 records, 9 claims, 0 challenging evidence items, 8 source references
- Purpose: Connecting standards, practices, tools and experiments; separating automated checks from conformance and human evaluation.

Records:
- `govstack-accessibility-requirement-disagreement` — Accessibility in GovStack: different WCAG versions, obligations and scopes across software requirements and document guidance (`https://mgifford.github.io/oln/records/govstack-accessibility-requirement-disagreement/`)
- `oln-automated-checks-question` — Do this node's own pages pass automated accessibility checks? (`https://mgifford.github.io/oln/records/oln-automated-checks-question/`)
- `drupal-accessibility` — Drupal accessibility (`https://mgifford.github.io/oln/records/drupal-accessibility/`)
- `oln-automated-checks-experiment` — Automated checks on the generated site (`https://mgifford.github.io/oln/records/oln-automated-checks-experiment/`)

Claims with evidence:
- `drupal-accessibility#oln:mgifford-oln:claim:drupal-accessibility:site-not-automatic`: A finished Drupal site is not automatically accessible.
  - supports (approved): https://www.drupal.org/about/features/accessibility
    Limitation: A project statement; no audit of a specific site was made.
- `drupal-accessibility#oln:mgifford-oln:claim:drupal-accessibility:wcag-target`: Drupal core targets WCAG 2.2 AA for public and administrative interfaces, and uses ATAG 2.0 for authoring.
  - supports (approved): https://www.drupal.org/about/features/accessibility
    Limitation: The project's own statement, not an independent audit.
- `govstack-accessibility-requirement-disagreement#oln:mgifford-oln:claim:govstack-accessibility-requirement-disagreement:cfr-recommended`: Requirement #3 in the 2.x quality cross-functional requirements classifies WCAG 2.1 AA as RECOMMENDED for user-facing applications.
- `govstack-accessibility-requirement-disagreement#oln:mgifford-oln:claim:govstack-accessibility-requirement-disagreement:inconsistent-baseline`: GovStack's published instruments do not establish one accessibility baseline across software, documents and implemented public services.
- `govstack-accessibility-requirement-disagreement#oln:mgifford-oln:claim:govstack-accessibility-requirement-disagreement:legacy-absent`: The 1.0.0 GovStack cross-cutting requirements contain no WCAG or accessibility requirement.
- `govstack-accessibility-requirement-disagreement#oln:mgifford-oln:claim:govstack-accessibility-requirement-disagreement:playbook-must`: The Implementation Playbook's accessibility guidance says government documents must fulfil WCAG 2.2 AA requirements.

Recorded limitations:
- The 1.0.0 cross-cutting requirements, the 2.x quality requirements, the playbook inclusion page, the procurement evaluation page and the GovStack principles were read on 2026-12-04. WCAG 2.2 was read for its status. No building-block specification was searched for a stricter accessibility requirement, and no legal advice is given. On 2026-12-08 the record was revised to separate WCAG version, scope, obligation, evidence and object, and to distinguish an OLN recommendation from a GovStack requirement. No new GovStack source was read; the revision is an editorial reading of the same sources.
- The WCAG 2.2 AA and ATAG 2.0 targets are stated by the Drupal project itself. No independent audit of a specific site was made, and the record repeats the project's own warning that a finished site is not automatically accessible.
- The axe run was executed for this record. The result covers automated rules on four pages at one commit; it does not establish accessibility.
- Automated rules only. No keyboard walk, screen reader, forced-colours or participant testing. Four pages were sampled from one build of one commit.
- A project statement; no audit of a specific site was made.

## Limits

- Not a recording: there are no user, model or context events.
- Not an agent evaluation: no model selected these tools or wrote an answer.
- A person must review the evidence and the question before treating a demonstration as an educational example.
- The local snapshot differs from the deployed remote snapshot until the site is deployed and the Worker cache refreshes.
