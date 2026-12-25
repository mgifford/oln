# GDHF 2026: public code repositories and licences for the projects raised

- Record: `gdhf-2026-open-source-repositories`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-02
- Updated: 2026-12-11
- AI assistance: Claude Code (Claude): searched GitHub for the projects raised at the forum, read the licence files cited, and drafted the record; did not verify or approve it
- AI assistance: Claude Code (Claude): listed the Medtronic-LABS GitHub organisation, read two licence files and drafted the correction at the maintainer's request; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>

## Summary

An inventory of public GitHub repositories for projects raised at the Global Digital Health Forum 2026, with GitHub's licence detection and, for seven, the licence files read. DHIS2 is BSD-3-Clause, Open Health Stack and OpenSRP Apache-2.0, Bluesquare's IASO and OpenHEXA MIT, OpenFn Lightning LGPL-3.0 and Intelehealth MPL-2.0; WHO SMART guides are CC BY-NC-SA 3.0 IGO. Several projects, including Ayu 2.0, eZazi and the SNT Toolbox, have no repository found. BES's Tamanu and Tupaia repositories returned 404 on 2026-12-09; their licence readings are withdrawn because they can no longer be checked.

## Notes

Public code repositories for the projects raised in the GDHF 2026 records, found on 2 December 2026 by GitHub repository search and by following projects' own links. The licence shown is GitHub's detection unless a licence file is named as read; detection is metadata, not a legal reading. 'Not detected' means GitHub found a licence file it could not classify or none at all. Activity means a push in late 2026 unless a date is given. No GitLab repository was found for any of these projects.

Open Health Stack (ohs-foundation): android-fhir, fhir-data-pipes, kotlin-fhir, kotlin-fhirpath and fhir-app-examples are Apache-2.0; fhir-gateway is not detected by GitHub but its licence file is Apache-2.0 (see health-open-health-stack). The OHS Player repositories listed on the foundation's projects page were not checked.

OpenSRP (opensrp): fhircore, the OpenSRP 2 codebase, is Apache-2.0 (licence file read). Older OpenSRP client and server libraries are not detected. OpenSRP 3 code was not located. Ona (onaio), its partner, publishes onadata and fhir-web without a detected licence.

BES (beyondessential): on 2 December 2026 the public repositories showed Tupaia under GPL-3.0 and Tamanu carrying two licence files, GPL-3.0 and the Business Source License 1.1, with the root package and three core packages (central server, database, shared) declaring 'GPL-3.0-or-later AND BUSL-1.1' and the rest GPL-3.0-or-later. Both repositories returned 404 on 9 December 2026: the organisation still existed and still listed sibling repositories, but \`beyondessential/tamanu\` and \`beyondessential/tupaia\` did not resolve, and no explanation was published. BES's own open-source page states that Tamanu is licensed under GNU GPL v3 and does not mention the Business Source License. Because neither licence file can now be read, those readings are withdrawn from this record's claims; what BES publishes about its own licensing is the only live statement, and it does not settle the Tupaia licence at all.

Bluesquare (BLSQ): iaso, openhexa and openhexa-app are MIT (iaso and openhexa licence files read). No SNT Toolbox repository was found. The related community code library for subnational tailoring is published by AHADI (ahadi-analytics) and is a separate project.

OpenFn: lightning carries the GPL-3.0 text as LICENSE and the LGPL-3.0 text as COPYING.LESSER, the usual way to apply LGPL-3.0, and GitHub detects LGPL-3.0. adaptors is GPL-3.0. kit (CLI, compiler, runtime) and docs have no detected licence.

DHIS2 (dhis2): dhis2-core, the Android capture app and SDK, the UI library and the dashboard app are BSD-3-Clause; the documentation repository has no detected licence.

WHO SMART Guidelines (WorldHealthOrganization): smart-ig-starter-kit, smart-anc, smart-immunizations, smart-trust and the smart-dak repositories are not detected by GitHub; the starter kit's licence page is CC BY-NC-SA 3.0 IGO. smart-skills is CC0. The emergency-care reference application, smart-ccc, has no detected licence. Details in who-smart-guidelines.

Intelehealth (Intelehealth): the health-worker mobile app, the doctor web app, middleware and backend service are MPL-2.0 according to GitHub; the licence files were not read. No repository for Ayu 2.0's AI decision support or for eZazi was found.

India: NHA-ABDM publishes UHI, an open protocol specification (CC0-1.0), and an ABHA app skeleton (MIT). The original Aarogya Setu Android app, released by NIC in 2020, has no detected licence and was last pushed in August 2024; no repository for Aarogya Setu 2.0, BODH, the NHA Secure Data Environment or the voice scribe was found. LAMISPlus, the Nigerian EMR in Palladium's brochure, has a lamisplus organisation whose active repositories have no detected licence and whose MIT-licensed main repository is archived; the current core was not found.

Systems that the handouts integrate with: OpenMRS (openmrs-core, not detected; OpenMRS 3 frontend core, not detected), OpenLMIS (AGPL-3.0), OpenCRVS (opencrvs-core, not detected), SENAITE (GPL-2.0), mSupply (open-msupply and mobile, not detected; Conforma, AGPL-3.0) and KoboToolbox (kpi and the installers, AGPL-3.0).

CSIRO (aehrc), raised in the policy dialogue: pathling, smart-forms, mcp-fhir-tools and fhir-tx-encoder are Apache-2.0 by GitHub's detection; some research repositories have no detected licence.

Medtronic LABS (Medtronic-LABS), added on 5 December 2026. This record first listed Medtronic LABS' platform as not found; that was wrong. GitHub's repository search returns 43 public repositories in the Medtronic-LABS organisation. SPICE, the platform the Digital Public Goods registry lists under BSD-3-Clause, is among them: spice-server, spice-android and spice-admin-web (created 2023), spice-fhir-adapter (2024), and the SPICE 2.0 server, Android and admin web repositories (created 2025, pushed in 2026) are BSD-3-Clause by GitHub's detection, and the licence files of spice-server and spice-2.0-server were read: BSD 3-Clause, copyright Medtronic LABS. Newer repositories (spice\_next\_facility, described as a SPICE facility layer on Frappe Health, frappe\_uhis and healthcare\_fhir\_gateway) are GPL-3.0. The MicroCoaching repositories (spice-coaching, spice-coaching-sdk, spice-coaching-android and spice-coaching-dashboard-ui), an AI-assisted coaching service for community health workers, have no detected licence, nor do the Care Coordination Network (ccn-) repositories. MicroCoaching may be the AI coaching for health workers that BeeHyv's brochure names (gdhf-2026-exhibit-leads, item 18); that was not confirmed. Why the search on 2 December missed the organisation was not established.

Not found: public code for the SDSC surgical video platform, Khushi Baby, Prince of Songkla University's DIDA tools, Palladium's multi-tenant EMR, BeeHyv's platforms, FHI 360's Nia and HarmonyParentBot, and the Chiang Mai projects. Absence from a search is not proof that no code exists.

Editorial reading, not a source claim. Where licences could be checked, most claims of 'open source' held, with two cautions: Tamanu's core is also under a source-available licence, and many repositories have no licence GitHub can detect, which leaves reusers to read the files themselves. A licence on a repository also does not cover the hosted service, the AI models or the data, which is where several of the forum's open-source claims actually sit.

## Claims

### OpenFn Lightning is licensed LGPL-3.0.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### DHIS2's core and main apps are BSD-3-Clause according to GitHub.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Medtronic LABS publishes the code of its SPICE platform on GitHub, and the SPICE server repositories carry the BSD 3-Clause licence.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [DHIS2 core](<https://github.com/dhis2/dhis2-core>)
  - DHIS2's core repository; GitHub detects BSD-3-Clause.
  - Revision: Checked 2026-12-02
- [Open Health Stack on GitHub](<https://github.com/ohs-foundation>)
  - Organisation repositories; GitHub detects Apache-2.0 for the main libraries.
  - Revision: Checked 2026-12-02
- [OpenFn Lightning: COPYING.LESSER](<https://raw.githubusercontent.com/OpenFn/lightning/main/COPYING.LESSER>)
  - GNU Lesser General Public License version 3 text, alongside the GPL-3.0 text in LICENSE.
  - Revision: main branch; checked 2026-12-02
- [Intelehealth health-worker app](<https://github.com/Intelehealth/intelehealth-fhw-mobileapp>)
  - GitHub detects MPL-2.0 for this and the other Intelehealth repositories.
  - Revision: Checked 2026-12-02
- [NHA-ABDM: UHI](<https://github.com/NHA-ABDM/UHI>)
  - Unified Health Interface open protocol specification; GitHub detects CC0-1.0.
  - Revision: Checked 2026-12-02
- [LAMISPlus on GitHub](<https://github.com/lamisplus>)
  - Organisation repositories; active ones have no detected licence and the MIT main repository is archived.
  - Revision: Checked 2026-12-02
- [Medtronic LABS on GitHub](<https://github.com/Medtronic-LABS>)
  - Listed through GitHub's search API: 43 public repositories, including the SPICE and SPICE 2.0 server, Android and admin web code (BSD-3-Clause by GitHub's detection), newer Frappe-based SPICE repositories (GPL-3.0), and MicroCoaching and Care Coordination Network repositories without a detected licence.
  - Revision: Listed 2026-12-05
- [SPICE 2.0 server licence](<https://raw.githubusercontent.com/Medtronic-LABS/spice-2.0-server/main/LICENSE>)
  - The BSD 3-Clause License, copyright 2025, Medtronic LABS.
  - Revision: main branch; read 2026-12-05
- [BES: Open source](<https://www.bes.au/about/open-source/>)
  - BES states that Tamanu is licensed under GNU GPL v3 and gives no licence for Tupaia. It does not mention the Business Source License file recorded on 2026-12-02.
  - Revision: checked 2026-12-09

## Related records

- [gdhf-2026-exhibit-leads](<https://mgifford.github.io/oln/records/gdhf-2026-exhibit-leads/>)
- [gdhf-2026-open-source-status](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [gov-oss-licensing](<https://mgifford.github.io/oln/records/gov-oss-licensing/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [gdhf-2026-policy-dialogue](<https://mgifford.github.io/oln/records/gdhf-2026-policy-dialogue/>)
- [gdhf-2026-dpg-presence](<https://mgifford.github.io/oln/records/gdhf-2026-dpg-presence/>)
- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)

## Next steps

Read the licence files where only GitHub detection is recorded; ask BES which Tamanu components the Business Source License covers and its change date; find the OHS Player, OpenSRP 3, LAMISPlus core and SNT Toolbox repositories; consider tracking the main repositories in config/sources.json. Ask Medtronic LABS which licence covers the MicroCoaching and Care Coordination Network repositories, and whether the Frappe-based SPICE repositories, under GPL-3.0, replace the BSD-3-Clause SPICE 2.0 code.

## Cite this record

Mike Gifford. "GDHF 2026: public code repositories and licences for the projects raised." Mike Gifford \| Open Learning Network, 2026-12-11. https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/

Stable identifier: `gdhf-2026-open-source-repositories`
