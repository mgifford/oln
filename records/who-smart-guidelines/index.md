# WHO SMART Guidelines: five layers, licensing and an AI authoring package

- Record: `who-smart-guidelines`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research, ai
- Captured: 2026-12-02
- Updated: 2026-12-07
- AI assistance: Claude Code (Claude): read the WHO repositories, licence files and pages cited and drafted the record; the licensing reading is the maintainer's; did not verify or approve it
- AI assistance: Claude Code (Claude): read WHO's SMART Guidelines page, the DAK two-pager and the antenatal care requirements spreadsheet, and added them; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/who-smart-guidelines/>

## Summary

WHO SMART Guidelines turn WHO recommendations into five layers, from narrative guidance to machine-readable FHIR implementation guides and agent skills. The implementation guides are published under CC BY-NC-SA 3.0 IGO. WHO's CC0 smart-skills repository holds only draft conformance checks, and the WHO-specific AI skills are 30 authoring aids on an unmerged branch of the starter kit, most of them placeholders. Neither the authoring procedures, those skills, nor the 69 non-functional requirements in WHO's antenatal care adaptation kit mention accessibility for disabled users. WHO is a non-voting observer on the Open Health Stack foundation's board.

## Notes

WHO's SMART Guidelines brochure, handed out at the Global Digital Health Forum 2026 (see gdhf-2026-exhibit-leads), describes five layers: L1 narrative norms and standards, L2 operational Digital Adaptation Kits, L3 machine-readable FHIR implementation guides, L4 executable software and L5 agentic 'agent skills', with each localised layer traceable to the WHO recommendation it came from. The brochure's L5 example is clinical logic, such as when the next antenatal contact is due, applied by an AI model through an MCP server or command-line tool.

The work is public on GitHub under the WorldHealthOrganization organisation: the smart-ig-starter-kit template that every SMART implementation guide starts from, guide repositories such as smart-anc, smart-immunizations and smart-trust, a series of smart-dak repositories (community health, tuberculosis, immunisation, postnatal care and others), smart-ccc for an emergency-care reference application, and smart-skills. GitHub detects no standard licence on most of them because the licence is published as an HTML page rather than a recognised licence file.

WHO's own description. WHO's SMART Guidelines page expands SMART as Standards-based, Machine-readable, Adaptive, Requirements-based and Testable, and calls the content software-neutral by design. It lists guidelines available for antenatal care, HIV, family planning, TB, child health in humanitarian emergencies, immunizations, birth defects surveillance, self-monitoring of blood pressure during pregnancy and postnatal care, with STI, community health and campaign payments in development. It says SMART specifications let governments require a minimum of functionality and quality content from vendors, reducing the potential for vendor lock-in. The page does not mention licensing, open source or accessibility. It lists a journal article, 'Experiences in aligning WHO SMART guidelines to classification and terminology standards', which was not read.

The layers have been renamed. WHO's two-page summary of Digital Adaptation Kits (a PDF created in March 2022) labels them L1 narrative guideline, L2 digital adaptation kit, L3 machine-readable content, L4 reference software and L5 precision health model. The 2026 brochure's L4 executable software and L5 agent skills replace the last two. The summary lists eight components of a kit, among them core data elements coded to ICD and other terminology standards, and functional and non-functional requirements.

Licensing. The starter kit's licence page puts the implementation guide under Creative Commons Attribution-NonCommercial-ShareAlike 3.0 IGO: copy, redistribute and adapt for non-commercial purposes with attribution, adaptations under the same or an equivalent licence, no suggestion of WHO endorsement and no use of the WHO logo. The maintainer's reading, recorded at the forum: the non-commercial term restricts reselling the content itself; it does not stop a business from using the guidance or referring to it. The smart-skills repository is CC0, a public-domain dedication. The brochure itself is CC BY-NC-SA 3.0 IGO.

What the agent skills are today. On its main branch smart-skills contains only the CC0 licence, committed on 25 August 2026. Its content is a first draft on an unmerged branch (4 September 2026): five deterministic conformance checks against specifications WHO does not own, namely BPMN 2.0.2, DMN 1.3, the HL7 FHIR R4 validator, the IG Publisher's quality report and an ArchiMate 3.2 and JSON-LD graph check. Its README says deliberately that these would be identical if SMART Guidelines did not exist, and that skills which know what a Digital Adaptation Kit is live in the starter kit. They do, on the starter kit's aipackage branch (2 September 2026): an 'AI-ready package' that binds the 51 authoring procedure pages and 36 authoring processes to 30 skills for authoring L2 and L3 content (business processes, decision logic, data dictionaries, CQL, value sets, profiles, test scenarios) plus governance of concepts and identifiers, with roles, gates and a registry for agents to read. Four of the 30 are specified; 26 are marked placeholder, meaning their input and output schemas accept anything. These are skills for writing guidelines content. The clinical agent skills the brochure describes, which an AI model would call at the point of care, were not found in either repository.

Accessibility. The L2 non-functional requirements authoring skill is a placeholder that defers to the L2 DAK authoring procedure, and neither that skill nor any authoring procedure page on the branch mentions accessibility, WCAG, disability or assistive technology; the two pages that use 'accessible' mean available. The antenatal care Digital Adaptation Kit's Web Annex D (WHO/SRH/21.4, 2021, CC BY-NC-SA 3.0 IGO), read on 2026-12-04, lists 69 non-functional requirements: 32 on security and 37 on system requirements. Its eleven usability requirements cover low computer literacy, error messages and tool-tips, multiple languages, consistent industry-standard interface practices and small screens. None mentions accessibility for disabled users, WCAG, assistive technology or screen readers. In the annex's functional requirements, 'accessible' appears twice, both times meaning health information appropriate for lay people. The requirement annexes of the other kits were not read.

Relationship with Open Health Stack. The Open Health Stack foundation's governance gives WHO a non-voting observer seat on its Governing Board and participation in its Technical Advisory Council; its AI Commons pillar is described as 'with the WHO'; and its documentation says the Android FHIR SDK, now in maintenance, was developed in collaboration with WHO. The SMART brochure in turn names Open Health Stack and the Android FHIR SDK as direct users of L3 content and says its agent skills are aligned with the foundation's ecosystem.

Open questions for WHO, prepared for the forum: whether WHO will publish L2 and L3 under an open licence or explain how the non-commercial term applies to software that embeds guidance; when the AI package will be merged and its placeholders specified; whether Digital Adaptation Kits will carry accessibility requirements; whether the clinical L5 skills will be published and under what licence; how WHO treats digital public good status when advising ministries; whether the Global Strategy on Digital Health 2028-2033 will address open source; and whether known-answer test cases for AI evaluation will be openly licensed.

## Claims

### The SMART Guidelines implementation guide template is licensed CC BY-NC-SA 3.0 IGO.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### WHO's CC0 smart-skills repository holds only draft conformance checks against non-WHO specifications, on an unmerged branch.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DAK-aware AI skills are 30 authoring skills on the starter kit's unmerged aipackage branch, 26 of them placeholders.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### WHO is a non-voting observer on the Open Health Stack foundation's Governing Board.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### WHO lists SMART Guidelines as available for nine health areas, with STI, community health and campaign payments in development.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The antenatal care Digital Adaptation Kit's 69 non-functional requirements include eleven on usability and none on accessibility for disabled users.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [SMART IG starter kit: licence details](<https://raw.githubusercontent.com/WorldHealthOrganization/smart-ig-starter-kit/main/LICENSE>)
  - The implementation guide is licensed CC BY-NC-SA 3.0 IGO, copyright 2022 WHO, with attribution, share-alike, no endorsement and no WHO logo.
  - Revision: main branch; checked 2026-12-02
- [SMART IG starter kit: AI-ready package (aipackage branch)](<https://github.com/WorldHealthOrganization/smart-ig-starter-kit/tree/aipackage/ai>)
  - An AI-ready package binding the authoring procedures to 30 skills for L2 and L3 authoring and governance; 4 specified and 26 placeholders.
  - Revision: aipackage at 5363198 (2026-09-02); checked 2026-12-02
- [WHO smart-skills](<https://github.com/WorldHealthOrganization/smart-skills>)
  - CC0-licensed repository whose main branch contains only the licence; its README on a draft branch describes conformance checks against specifications WHO does not own.
  - Revision: main at 4352555 (2026-08-25); draft branch at 5f0432f (2026-09-04); checked 2026-12-02
- [Open Health Stack Software Foundation: governance](<https://ohs.foundation/foundation>)
  - WHO is a non-voting observer on the Governing Board and participates in the Technical Advisory Council.
  - Revision: Checked 2026-12-02
- [Open Health Stack: FHIR Foundations](<https://docs.ohs.foundation/fhir-foundations/>)
  - The Android FHIR SDK, now in maintenance, was developed in collaboration with WHO.
  - Revision: Updated 2026-11-27; checked 2026-12-02
- [SMART Guidelines (WHO Digital Health and Innovation)](<https://www.who.int/teams/digital-health-and-innovation/smart-guidelines>)
  - WHO's programme page: SMART means Standards-based, Machine-readable, Adaptive, Requirements-based and Testable; content is software-neutral; guidelines are available for nine areas with three in development; specifications for vendors reduce the potential for vendor lock-in.
  - Revision: Checked 2026-12-04
- [Digital Adaptation Kits: what are they and why should I use them?](<https://cdn.who.int/media/docs/default-source/digital-health-documents/who_dak_twopager_l5.pdf?sfvrsn=1f75b771_5>)
  - Two-page summary naming the layers L1 narrative guideline to L5 precision health model, and the eight components of a kit, including terminology-coded core data elements and functional and non-functional requirements.
  - Revision: PDF created 2022-03-17; read 2026-12-04
- [Digital Adaptation Kit for Antenatal Care: operational requirements for implementing WHO recommendations in digital systems](<https://www.who.int/publications/i/item/9789240020306>)
  - Publication page, 17 February 2021, listing the eight components and four web annexes, including Web Annex D on functional and non-functional requirements.
  - Revision: Checked 2026-12-04
- [Digital adaptation kit for antenatal care: web annex D: functional and non-functional requirements](<https://iris.who.int/handle/10665/339744>)
  - Spreadsheet, WHO/SRH/21.4, CC BY-NC-SA 3.0 IGO: 69 non-functional requirements, eleven of them on usability, none on accessibility for disabled users.
  - Revision: Issued 2021-02-18; spreadsheet read 2026-12-04

## Related records

- [gdhf-2026-exhibit-leads](<https://mgifford.github.io/oln/records/gdhf-2026-exhibit-leads/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)
- [gdhf-2026-open-source-status](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)

## Next steps

Ask WHO the open questions in the notes; read the requirement annexes of newer kits (immunizations 2025, postnatal care 2025) to see whether accessibility has been added since 2021; read 'Experiences in aligning WHO SMART guidelines to classification and terminology standards'; re-check smart-skills and the aipackage branch after they merge; read smart.who.int and the licence of individual guides such as smart-anc.

## Cite this record

Mike Gifford. "WHO SMART Guidelines: five layers, licensing and an AI authoring package." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/who-smart-guidelines/

Stable identifier: `who-smart-guidelines`
