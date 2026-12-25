# How can FHIR, openEHR and GovStack specifications be used together without duplicating responsibilities?

- Record: `govstack-health-standards-division-question`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public sources, drafted the question record; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Removed stale branch language during the 2026-12-08 A3 review; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-health-standards-division-question/>

## Summary

FHIR, openEHR, WHO SMART Guidelines and GovStack address different layers of a health DPI: exchange, clinical information models, computable guidance and horizontal government services. The DPI-H draft names all of them but does not map them to GovStack. This question asks how a government can assign responsibilities across them without duplicating clinical content or interface contracts.

## Notes

What each addresses. FHIR defines resources and exchange patterns for health data. openEHR separates a reference model from clinical archetypes and templates, so clinical semantics live in models. WHO SMART Guidelines organise guidance into Digital Adaptation Kits and FHIR Implementation Guides. GovStack defines horizontal building blocks and cross-functional requirements for government services.

Where duplication could occur. A clinical concept could be modelled in openEHR and in a FHIR profile; a consent flow could be specified in a GovStack Consent building block, a FHIR Consent resource and a national health consent register; an identity could be a GovStack Identity record and a health client registry entry; a terminology binding could live in a FHIR value set or an openEHR terminology binding.

What a division would need. A responsibility matrix naming the owner of each layer; a rule for which artefact is authoritative when two models overlap; interface contracts with versions; a mapping between health identifiers and foundational identity; a consent model that is legally and clinically valid; and test evidence across the seams.

What evidence would answer it. A published architecture that assigns each layer, with an implementation and a test result. The DPI-H draft is a starting point, but it does not map its components to GovStack and cites GovStack only once.

## Sources and positions

- [Reference Architecture for DPI for Health (Draft V1.0)](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>)
  - Names FHIR, openEHR, IHE and SMART Guidelines and cites GovStack once, without a component mapping.
  - Revision: Draft V1.0; checked 2026-12-04
- [HL7 FHIR R4](<https://hl7.org/fhir/R4/>)
  - The FHIR 4.0.1 specification for health data exchange.
  - Revision: FHIR 4.0.1; checked 2026-12-04
- [openEHR Specifications](<https://specifications.openehr.org/>)
  - Model-driven clinical specifications with a reference model, archetypes and templates.
  - Revision: Checked 2026-12-04
- [WHO SMART Guidelines](<https://smart.who.int/>)
  - Digital Adaptation Kits and FHIR Implementation Guides for computable guidance.
  - Revision: Page last updated November 2025; checked 2026-12-04
- [GovStack Building Blocks](<https://specs.govstack.global/technical-specifications/building-blocks>)
  - Lists the horizontal building blocks, including Identity, Consent and Information Mediator.
  - Revision: 26Q1.3; checked 2026-12-04

## Related records

- [govstack-health-infrastructure](<https://mgifford.github.io/oln/records/govstack-health-infrastructure/>)
- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [openehr-data-sovereignty-fit](<https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)

## Next steps

Draft a responsibility matrix for one health service and mark the authoritative artefact at each seam. Test a consent and identity flow across GovStack, FHIR and a health registry. Ask WHO and GovStack whether a mapping is planned. Compare this question with the upstream \`govstack-health-relationships\` question and merge or cross-link them so OLN does not carry two versions of the same inquiry.

## Cite this record

Mike Gifford. "How can FHIR, openEHR and GovStack specifications be used together without duplicating responsibilities." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-health-standards-division-question/

Stable identifier: `govstack-health-standards-division-question`
