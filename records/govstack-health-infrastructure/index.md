# GovStack and health DPI: shared horizontal capabilities, separate clinical standards

- Record: `govstack-health-infrastructure`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-11
- AI assistance: DeepSeek Harness (deepseek-flash): Read the WHO/ITU DPI-H draft, searched it for GovStack and standards references, read the FHIR, openEHR, OpenHIE and SMART pages, and drafted the record; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 health-infrastructure qualifications; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-health-infrastructure/>

## Summary

WHO and ITU's draft DPI for Health reference architecture sets out two layers and twelve components organised around seven health goals, recommends FHIR for exchange and names openEHR archetypes, IHE profiles and WHO SMART Guidelines for clinical content and conformance. It cites GovStack once, in a footnote about the Information Mediator, and no implementation evidence of a GovStack-DPI-H integration was found. The two frameworks overlap on horizontal capabilities such as identity, consent, registries, messaging and workflow, while clinical information models, terminology and longitudinal records remain healthcare-specific. Open Care Commons, a separate draft, chooses openEHR as its clinical information foundation and FHIR as an interoperability mechanism. Those are OCC's architectural choices, not GovStack, WHO or ITU mappings, and they do not establish interoperability or endorsement.

## Notes

The DPI-H draft. The WHO and ITU document is Draft V1.0 for public comment and runs to 254 pages. It defines a two-layer reference architecture: metadata registries and foundational components, and a business services layer. It uses TOGAF as its methodological foundation and says it builds on the WHO-ITU Digital Health Platform Handbook and the OpenHIE Architecture, which it does not duplicate. It explicitly excludes point-of-service applications such as electronic medical records, order-management platforms, warehouse-management tools, forecasting applications and disease-specific programme tools: those consume shared infrastructure rather than constitute it.

The twelve components. The foundational layer contains a Client Registry, Health Facility Registry, Health Workforce Registry, Product Registry, Lifelong Health Record, Terminology Service and Logical Information Model Repository. The business services layer contains a Computable Decision Support Engine, Supplier Registry, Benefits Package Registry, Health Management Information System and Public Health Surveillance Platform. In OLN's reading, some are close to generic government capabilities, such as the client, facility, workforce and product registries; others are health-specific, such as the terminology service, logical information model repository, longitudinal health record, decision support and surveillance platform.

The seven goals. The architecture is organised around trusted data foundations; a capable and well-distributed health workforce; quality and continuity of care; trusted personal health records; optimised supply chain management; efficient and equitable health financing; and climate and epidemic resilience. Each goal is traced through capabilities and components, so a component can be justified by the goal it serves. The draft also says the benefits anticipated in design are not always borne out in practice, and that implementation should be evaluated as it proceeds.

The standards it names. FHIR is described as the recommended framework for services and transactions, alongside established clinical standards. openEHR archetypes and templates are named for clinical content, and the draft shows that the same clinical concept can be published as a FHIR StructureDefinition or as an openEHR archetype. IHE profiles are referenced for exchange and privacy patterns. WHO SMART Guidelines are treated as computable guidance, with Digital Adaptation Kits and FHIR Implementation Guides. OpenHIE is the prior health information exchange architecture the draft builds on. These standards address different layers: exchange format, clinical information model, content profile, testable guidance and architecture pattern.

The single GovStack citation. A search of the draft found one GovStack mention, in a footnote to the Information Mediator: the footnote points to the building block's description, cross-cutting requirements for standardised interchange formats and asynchronous publish/subscribe, and functional requirements for distributed access points, signed and timestamped message logs, audit, monitoring and data-sharing-agreement governance. The draft does not adopt GovStack as its architecture, does not map its components to GovStack building blocks, and does not report an implementation that combines the two. This is an absence of evidence, not evidence that no such implementation exists.

Conformance in DPI-H. The draft distinguishes three questions: whether the systems that realise the architecture correctly implement the expected capabilities, services and standards; whether an architecture is well formed and aligned with the reference, with deviations and gaps explicit; and whether the architecture is achieving its goals, assessed through outcomes traced back through capabilities and components. It proposes minimum conformance requirements for each component and a testing mechanism, points to an openly available interoperability test bed with validators, simulators and test-management tooling, and suggests that conformance certification against published profiles could be a condition of procurement.

Where the evidence stops. Six kinds of material are in play and should not be merged: the published WHO/ITU reference architecture; the published GovStack specifications; implementation evidence; OLN's proposed mappings between them; Open Care Commons' architectural choices; and research hypotheses. The draft cites GovStack once in a footnote and maps no components to building blocks. OLN's horizontal/clinical split is an OLN reading, not an official WHO, ITU or GovStack mapping. No implementation combining GovStack services with DPI-H components was found. That is an absence of evidence, not evidence that none exists.

Open Care Commons context. OCC, a separate discussion draft, treats openEHR as the clinical information foundation and FHIR as an interoperability mechanism. That is OCC's design choice; it is not a GovStack, WHO or ITU position, and it does not show that the components interoperate. The boundaries between horizontal capabilities and clinical standards overlap in some areas and are not universally fixed. FHIR supports exchange and clinical representations; openEHR provides clinical information models for longitudinal records; terminology systems and WHO SMART Guidelines address clinical meaning and computable guidance.

Horizontal versus healthcare-specific. OLN's reading is that the horizontal capabilities are identity, consent, registries, messaging, payments, workflow, information mediation and digital signatures. The healthcare-specific layer is clinical information models, terminology binding, longitudinal health records, clinical decision support, health-specific exchange profiles and clinical governance. A GovStack Identity building block, for example, might provide a foundational identity service, but a DPI-H Client Registry also carries health identifiers, demographic attributes and matching rules that are health-specific. The two can be complementary; they are not the same component.

National and project examples. India's Ayushman Bharat Digital Mission is a national-scale health DPI. OLN's existing record on the 2026 Global Digital Health Forum talk by the National Health Authority notes that government sources from mid-2026 give lower ABDM totals than the conference slides, and that some related initiatives had no public documentation yet; adoption figures need a source and a date. Open Health Stack is a FHIR-native foundation whose libraries are Apache-2.0 where checked, but OLN's existing record notes that its DPG registration describes the earlier Google-owned suite, expired in January 2026, and does not cover projects built on the stack. These examples show why a DPI-H component list and a DPG listing are not the same as evidence of a working national system.

Where GovStack could complement DPI-H. GovStack's cross-functional requirements, API contracts and conformance model could supply the horizontal, whole-of-government quality baseline that DPI-H assumes but does not specify, particularly for identity, consent, messaging, workflow and information mediation. DPI-H could supply the health goals, clinical content, terminology and outcome measures that GovStack lacks. FHIR could carry exchange, openEHR could carry clinical models, and SMART could carry computable guidance. This is a proposed division of responsibilities, not an existing integration.

Procurement implications. A health DPI procurement that combines these components has to contract for interoperability across at least four boundaries: horizontal identity and consent services, the health information exchange, clinical content and terminology, and the point-of-service application. That requires interface contracts, data governance and consent terms, portability and migration tests, a named owner for each interface, and long-term responsibility for updates when any standard or component changes. Buying each component separately without an owner for the seams is a known failure mode; the draft's architecture conformance question is one way to make the seams explicit.

What this record does not claim. It does not claim that GovStack and DPI-H are integrated, that any government has deployed the combination, or that FHIR or openEHR is mandatory in any particular country. It does not quote the draft as settled guidance: it is a draft for public comment.

## Claims

### The DPI-H draft organises national digital health infrastructure into a foundational metadata-registry layer and a business services layer.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The draft names twelve application components, including client, facility, workforce and product registries, a lifelong health record, terminology and information-model services, decision support, benefits and supplier registries, an HMIS and surveillance.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The draft recommends FHIR as the framework for health data exchange and services.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The draft names openEHR archetypes and templates, IHE profiles and WHO SMART Guidelines for clinical content, exchange patterns and computable guidance.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The draft cites GovStack once, in a footnote on the Information Mediator, and does not map its components to GovStack building blocks.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The draft distinguishes conformance of systems, conformance of the architecture and achievement of health goals.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OLN's mapping of GovStack horizontal capabilities to WHO/ITU DPI-H components is a proposal, not an official WHO, ITU or GovStack mapping; the draft cites GovStack once and maps no components.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Open Care Commons chooses openEHR as its clinical information foundation and FHIR as an interoperability mechanism; this is OCC's architectural choice, not a GovStack or WHO/ITU mapping.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Reference Architecture and Guidance for Digital Public Infrastructure for the Health Sector (Draft V1.0)](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>)
  - The WHO and ITU draft: a two-layer architecture with twelve components, seven health goals, FHIR as the recommended exchange framework, openEHR archetypes and templates for clinical content, SMART Guidelines as computable guidance, and three distinct conformance questions. Cites GovStack once, in a footnote on the Information Mediator.
  - Revision: Draft V1.0 for public comment; 254 pages; checked 2026-12-04
- [HL7 FHIR R4](<https://hl7.org/fhir/R4/>)
  - The FHIR 4.0.1 specification, a standard for health data exchange based on resources, profiles and implementation guides.
  - Revision: FHIR 4.0.1; checked 2026-12-04
- [openEHR Specifications](<https://specifications.openehr.org/>)
  - Describes openEHR as a model-driven specification with a reference model, archetypes and templates that separate clinical semantics from software; the archetype formalism is adopted by ISO 13606-2:2019.
  - Revision: Checked 2026-12-04
- [OpenHIE Architecture Specification](<https://guides.ohie.org/arch-spec/>)
  - The OpenHIE architecture specification, a prior health information exchange architecture that the DPI-H draft says it builds on.
  - Revision: Checked 2026-12-04
- [WHO SMART Guidelines](<https://smart.who.int/>)
  - Lists SMART Guideline publications with Digital Adaptation Kits (L2), their components and FHIR Implementation Guides (L3).
  - Revision: Page last updated November 2025; checked 2026-12-04
- [GovStack Building Blocks](<https://specs.govstack.global/technical-specifications/building-blocks>)
  - Lists the horizontal building blocks, including Identity, Consent, Information Mediator, Messaging, Payments and Workflow.
  - Revision: 26Q1.3; checked 2026-12-04
- [Open Care Commons: a practical vision for digital health](<https://mgifford.github.io/occ/>)
  - A separate discussion draft that treats openEHR as the clinical information foundation and FHIR as an interoperability mechanism; it claims no clinical readiness, endorsement or validated interoperability.
  - Revision: Draft v0.3, 4 December 2026; checked 2026-12-08

## Related records

- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)
- [openehr-data-sovereignty-fit](<https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>)
- [gdhf-2026-india-nha-abdm](<https://mgifford.github.io/oln/records/gdhf-2026-india-nha-abdm/>)
- [health-clinical-systems](<https://mgifford.github.io/oln/records/health-clinical-systems/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [govstack-dpi-architecture](<https://mgifford.github.io/oln/records/govstack-dpi-architecture/>)
- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [govstack-procurement](<https://mgifford.github.io/oln/records/govstack-procurement/>)
- [govstack-health-standards-division-question](<https://mgifford.github.io/oln/records/govstack-health-standards-division-question/>)

## Next steps

Link this record to the existing WHO/ITU DPI-H reference-architecture record, which captures the draft's provenance in more detail. Read DPI-H Appendix D on country examples and look for any published implementation that combines GovStack horizontal services with DPI-H components. Ask WHO and GovStack whether a mapping is planned. Relate this record to \`govstack-health-relationships\`, \`health-standards-map\` and \`fhir-openehr-shared-vocabulary\`; the upstream records already analyse the FHIR/openEHR division and should not be duplicated.

## Cite this record

Mike Gifford. "GovStack and health DPI: shared horizontal capabilities, separate clinical standards." Mike Gifford \| Open Learning Network, 2026-12-11. https://mgifford.github.io/oln/records/govstack-health-infrastructure/

Stable identifier: `govstack-health-infrastructure`
