# Reference Architecture and Guidance for Digital Public Infrastructure for the Health Sector (DPI-H), Draft V1.0 for public comment

- Record: `who-dpi-h-reference-architecture`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-02
- Updated: 2026-12-04
- AI assistance: Claude Code (Claude): read the draft and the pages cited, searched for later versions and for the authors, and drafted this record; the maintainer supplied the PDF link and the recollection about the authors
- AI assistance: Claude Code (Claude): read the reference architecture's Architect's Guide and added its contributor list; the maintainer identified Umer Nisar as co-author
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>

## Summary

A WHO and ITU draft, released for comment from July to September 2026, that sets out a two-layer reference architecture for national digital health: foundational digital public infrastructure shared across sectors, and a health layer of twelve components organised around seven health goals. It recommends FHIR for exchange, names openEHR, IHE and SMART Guidelines for content and conformance, and treats AI as depending on governed data. On 3 December 2026 no final version had been found. The draft names no authors, but WHO's companion implementation guide lists eight contributors to the core architecture, among them Jordi Piera-Jiménez and Umer Nisar.

## Notes

Recorded on 2 December 2026 from the maintainer's link to the public-comment draft. The PDF, read in full as extracted text, is marked 'DRAFT V1.0', runs to 254 pages, and its file metadata gives a creation date of 8 July 2026. Its full title is 'Reference Architecture and Guidance for Digital Public Infrastructure for the Health Sector: A Digital Transformation Handbook for Digital Public Infrastructure for Health (DPI-H)'. Counts of words below come from searching that extracted text, not from a reading of every table.

What it is. The draft says WHO and the International Telecommunication Union developed it jointly with a technical working group, using the TOGAF and ArchiMate enterprise architecture methods. It builds on the OpenHIE architecture, the 2020 WHO-ITU Digital Health Platform Handbook and WHO's Digital Implementation Investment Guide. It separates foundational DPI shared across sectors (identity, data exchange, payments) from health-specific DPI. The health layer is organised around seven priority goals: trusted data foundations; a capable, well-distributed health workforce; quality and continuity of care; trusted personal health records; supply chain management; efficient and equitable health financing; and climate and epidemic resilience. It defines a minimum core, Resilient Essential Data and Digital Health Infrastructure (REDDHI), and twelve application components. Seven are registries and foundational components: client, health facility, health workforce and product registries, a Lifelong Health Record, a terminology service and a Logical Information Model Repository. Five are business services: a computable decision support engine, supplier and benefits package registries, a health management information system and a public health surveillance platform. It recommends HL7 FHIR for exchange services and transactions, and says a FHIR profile represents a governed logical model rather than replacing it. openEHR archetypes and templates, the openEHR Clinical Knowledge Manager, IHE profiles and WHO SMART Guidelines appear as content and conformance standards; EHRbase, HAPI FHIR, OpenCR, OpenCDS, DHIS2, OpenELIS and Snowstorm appear as illustrative tools. Country examples are Australia, Denmark, Estonia, India, Kenya, Nigeria, Rwanda, Spain and Catalonia, Tanzania, Uganda, England and the United States. The Philippines appears once, among countries that piloted SMART Guidelines decision logic.

Cross-border care. Section 3.6.4 describes cross-border exchange as federated through national gateways rather than a central store of personal data. It uses the European patient summary and ePrescription services as its example, and the WHO Global Digital Health Certification Network for trust between countries.

Status and versions. WHO's call for comments, dated 9 July 2026, ran the consultation from 9 July to 6 September 2026 and said publication was expected by the end of 2026. It said comments would not be attributed, and that substantive contributors might be named in the acknowledgements with their agreement. On 2 December 2026 no later version was found: not on WHO's pages, not in web searches, and not on WHO's companion FHIR implementation guide, also titled 'Reference Architecture'. Its version list shows 0.1.0 as the current published draft, dated 1 July 2025, plus a continuous-integration build that changes often. WHO's document repository (IRIS) and the content of that build were not checked.

Authors. The draft names no authors and has no acknowledgements section; it credits WHO, ITU and a technical working group. The working group's governance page provides for a WHO project lead, a chief architect who is WHO staff, and core architects and domain experts chosen through public notice; WHO's call for expressions of interest for the group is dated 26 June 2025. Two people are described as core architects in sources outside WHO. openEHR International's announcement of 1 April 2026, appointing Dr Jordi Piera-Jiménez as its Chief Executive Officer, says he is 'a core architect of the WHO's Digital Public Infrastructure for Health initiative'; a Digital Public Health conference speaker page says the same. Esteban Hebel, a Chilean radiologist and health informatician, lists himself on his own site as 'Core Architect, TWG on Reference Architecture for DPI-H' at WHO-ITU since 2025, 'co-authoring the global reference architecture'. WHO's own Architect's Guide for the reference architecture, version 0.1.0 generated on 1 July 2025, lists eight people 'contributing to the core architecture'. They are Carl Leitner (WHO), Esteban Hebel (Chile), Rada Hussein (LBG), José Costa Teixeira (Belgium), Anusree Jayakrishnan (Centre for Digital Public Infrastructure), Umer Nisar (CSIRO Australia), Eric Ramirez (El Salvador) and Jordi Piera-Jiménez (Catalan Health Service, Spain). The list is marked 'To Do: add your name' and predates the July 2026 draft, so it shows who contributed, not who wrote the PDF. The maintainer identifies Umer Nisar as the person who wrote the draft with Jordi Piera-Jiménez. That replaces the maintainer's earlier recollection of a co-author who had worked in the Philippines. No source read assigns the PDF's authorship. Umer Nisar is also a co-author, with Jordi Piera Jimenez, of the DPI-H Lab described below.

A related tool. DPI-H Lab is a workshop tool in which country teams map their DPI-H pathway. Its README says it is informed by the Draft V1.0 and is not produced or endorsed by WHO or ITU. It followed the Asia-Pacific Digital Health Interoperability Bootcamp in Sydney in 2026 and was supported by the Strengthening Standards Capability Project. Its authors are Umer Nisar (CSIRO SSCP), Rumanusina Maua (SPC) and Jordi Piera Jimenez. Its code is Apache-2.0 and its content CC BY 4.0.

Editorial reading, not a source claim. Open source and digital public goods: the draft names open-source tools only as illustrations, says the architecture 'is not limited to open-source realisations', and never mentions digital public goods in the Digital Public Goods Alliance sense. 'Public good' appears twice, for the facility registry and for logical models. Licensing of the components a country adopts is left to the country.

Editorial reading, not a source claim. Accessibility: the draft cites no accessibility standard; WCAG does not appear. Persons with disabilities are mentioned once, as a group for whom biometric identification can create barriers. The Lifelong Health Record has a 'Required' right for individuals to view their own record 'through an accessible interface' and to export it, but the draft does not say what accessible means there. As at the Global Digital Health Forum, 'accessible' mostly means available to authorised users.

Editorial reading, not a source claim. Sustainability: the word appears mostly about financing and continuity. Climate appears as the seventh goal, meaning climate's effect on health. Energy, carbon and emissions do not appear. Section 5.4.4 notes that AI models differ 'markedly in the computing resources they require', in a passage about cost and lock-in, not environmental impact.

Editorial reading, not a source claim. Sovereignty is framed as national ownership and control of health data and systems. Indigenous peoples and Indigenous data authority are not mentioned, which matters for this node's records on openEHR and Indigenous data governance. Relevant comments to WHO would now come too late for the consultation, but the published version and its acknowledgements are worth checking against these points.

## Claims

### WHO and ITU released the DPI-H reference architecture guidance as a draft for public comment from 9 July to 6 September 2026, with publication expected by the end of 2026.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.who.int/news-room/articles-detail/call-for-public-comments-and-invitation-to-review>): The page gives the eight-week window from 9 July to 6 September 2026 and says publication is expected by end of 2026.
  - Limitation: An expected date, not a commitment.

### The draft recommends HL7 FHIR as the framework for specifying and implementing health data exchange services and transactions.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>): Section 4.3.3, 'Services and Transactions: FHIR as the Recommended Framework', recommends HL7 FHIR for exchange services and transactions.
  - Limitation: A draft; the published text may differ.

### The draft names no authors and has no acknowledgements; WHO said contributors might be recognised in the published guidance.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>): No author list or acknowledgements section was found in the extracted text; the introduction credits WHO, ITU and a technical working group.
  - Limitation: Based on text extracted from the PDF; images and the cover were not inspected separately.
- Informs — [primary-documentation](<https://www.who.int/news-room/articles-detail/call-for-public-comments-and-invitation-to-review>): WHO says contributors whose feedback shapes the final guidance may be recognised in the acknowledgements, with their agreement.

### Jordi Piera-Jiménez, CEO of openEHR International, is described as a core architect of WHO's DPI-H initiative.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://openehr.org/news-our-new-ceo-dr-jordi-piera-jimenez/>): openEHR International's CEO announcement says he is a core architect of the WHO's Digital Public Infrastructure for Health initiative.
  - Limitation: openEHR's statement, not WHO's; no WHO source naming the core architects was found.
- Supports — [primary-documentation](<https://dphconf.org/speaker/jordi-piera-jimenez/>): The speaker biography says he currently serves as core architect for WHO's Digital Public Infrastructure for Health.
  - Limitation: A conference biography, likely supplied by the speaker; no date was recorded from the page.

### Esteban Hebel describes himself as a core architect of the WHO-ITU technical working group on the DPI-H reference architecture.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://ehebel.github.io/>): His profile lists 'Core Architect, TWG on Reference Architecture for DPI-H', WHO-ITU, 2025 to present.
  - Limitation: Self-reported; not confirmed by WHO.

### WHO's reference architecture implementation guide (version 0.1.0, July 2025) lists eight people contributing to the core architecture, among them Jordi Piera-Jiménez, Esteban Hebel and Umer Nisar of CSIRO Australia.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://smart.who.int/ra/architects_guide.html>): WHO's own Architect's Guide names the eight contributors to the core architecture, with their affiliations.
  - Limitation: A working list in a draft implementation guide of July 2025, marked 'add your name'. It predates the July 2026 PDF and does not assign authorship of it.

### The draft names open-source tools only as illustrative examples and says the architecture is not limited to open-source realisations.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>): Appendix D lists open-source tools such as OpenCR, HAPI FHIR, EHRbase, OpenCDS, DHIS2, OpenELIS and Snowstorm as illustrations and says the architecture is not limited to open-source realisations.
  - Limitation: A text search; the Digital Public Goods Alliance is not mentioned, which is an absence, not a stated position.

### The draft cites no accessibility standard and mentions persons with disabilities once, in relation to biometric identification.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>): WCAG does not appear; 'persons with disabilities' appears once, in a note on biometric data; the Lifelong Health Record requires individuals to view their record 'through an accessible interface' without defining accessible.
  - Limitation: A search of extracted text for accessibility, disability and WCAG; not a full reading of every table.

### On 2 December 2026 no version later than the July 2026 draft was found.

- Claim review: unreviewed by none recorded, not dated
- Informs — [primary-documentation](<https://smart.who.int/ra/package-list.json>): The companion FHIR guide's version list shows 0.1.0, a draft dated 1 July 2025, as its current published version.
  - Limitation: This is the FHIR guide, not the PDF guidance; WHO IRIS and the continuous-integration build were not checked.

## Sources and positions

- [DRAFT V1.0 Reference Architecture and Guidance for Digital Public Infrastructure for the Health Sector](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>)
  - The draft itself: two-layer architecture, seven health goals, REDDHI, twelve components, FHIR as the recommended exchange framework, cross-border exchange, conformance, implementation and AI. It names no authors.
  - Revision: PDF last modified 2 September 2026; read 2026-12-02
- [Call for public comments and invitation to review - Draft Reference Architecture Guidance for Digital Public Infrastructure for Health (DPI-H)](<https://www.who.int/news-room/articles-detail/call-for-public-comments-and-invitation-to-review>)
  - WHO's consultation page, dated 9 July 2026: comments from 9 July to 6 September 2026, publication expected by end of 2026, comments not attributed, contributors possibly acknowledged with consent.
- [Governance and Operational Framework for the DPI-H Reference Architecture Technical Working Group (TWG)](<https://smart.who.int/ra/governance.html>)
  - The working group's structure: a WHO project lead, a chief architect who is WHO staff, and core architects and domain experts chosen through public notice. It names no members.
- [Reference Architecture (smart.who.int.ra) version list](<https://smart.who.int/ra/package-list.json>)
  - The companion FHIR implementation guide lists 0.1.0 (draft, 1 July 2025) as current, plus a continuous-integration build. It is evidence of no later published release of that guide, not of the PDF guidance.
  - Revision: read 2026-12-02
- [Reference Architecture: Architect's Guide (smart.who.int.ra 0.1.0)](<https://smart.who.int/ra/architects_guide.html>)
  - WHO's FHIR implementation guide for the reference architecture. Its 'Architects and Technical Writers' section says 'The following people are contributing to the core architecture': Carl Leitner (WHO), Esteban Hebel (Chile), Rada Hussein (LBG), José Costa Teixeira (Belgium), Anusree Jayakrishnan (Centre for Digital Public Infrastructure), Umer Nisar (CSIRO Australia), Eric Ramirez (El Salvador) and Jordi Piera-Jiménez (Catalan Health Service, Spain). The list carries a 'To Do: add your name' note, so it may be incomplete. It does not say who wrote the July 2026 draft.
  - Revision: version 0.1.0, generated 2025-07-01; read 2026-12-03
- [Call for expressions of interest: technical experts for WHO-ITU Technical Working Group on Reference Architecture for Digital Public Infrastructure for Health](<https://www.who.int/news-room/articles-detail/call-for-expressions-of-interest--technical-experts-for-who-itu-technical-working-group-on-reference-architecture-for-digital-public-infrastructure-for-health>)
  - WHO and ITU sought working-group members on 26 June 2025, for a DPI reference architecture toolkit under the Global Initiative on Digital Health.
- [NEWS: Our new CEO: Dr Jordi Piera-Jiménez](<https://openehr.org/news-our-new-ceo-dr-jordi-piera-jimenez/>)
  - openEHR International, 1 April 2026, appoints Jordi Piera-Jiménez as CEO and says he is a core architect of WHO's DPI-H initiative. The organisation's own statement about its CEO.
- [Dr Jordi Piera Jiménez](<https://dphconf.org/speaker/jordi-piera-jimenez/>)
  - A conference speaker biography saying he serves as core architect for WHO's Digital Public Infrastructure for Health and is an openEHR International board member.
- [Esteban Hebel, MD, MMSc](<https://ehebel.github.io/>)
  - A self-published professional profile listing 'Core Architect, TWG on Reference Architecture for DPI-H' at WHO-ITU from 2025, described as co-authoring the global reference architecture. Self-reported.
  - Revision: read 2026-12-02
- [DPI-H Lab](<https://github.com/sscproject/dpi-h-lab>)
  - A workshop tool informed by Draft V1.0, not produced or endorsed by WHO or ITU; authors Umer Nisar (CSIRO SSCP), Rumanusina Maua (SPC) and Jordi Piera Jimenez; Apache-2.0 code and CC BY 4.0 content.
  - Revision: README on the main branch, read 2026-12-02

## Related records

- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [gdhf-2026-policy-dialogue](<https://mgifford.github.io/oln/records/gdhf-2026-policy-dialogue/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [gdhf-2026-india-nha-abdm](<https://mgifford.github.io/oln/records/gdhf-2026-india-nha-abdm/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [openehr-data-sovereignty-fit](<https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)

## Next steps

Check WHO IRIS and the WHO digital health pages for the published guidance after December 2026, then compare it with this draft on open source, accessibility, sustainability and Indigenous data authority, and read its acknowledgements for the authors. Read the continuous-integration build of the FHIR guide; and ask Jordi Piera-Jiménez or Umer Nisar how authorship of the draft is to be credited, since the contributor list in the implementation guide is incomplete by its own note.

## Cite this record

Mike Gifford. "Reference Architecture and Guidance for Digital Public Infrastructure for the Health Sector (DPI-H), Draft V1.0 for public comment." Mike Gifford \| Open Learning Network, 2026-12-04. https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/

Stable identifier: `who-dpi-h-reference-architecture`
