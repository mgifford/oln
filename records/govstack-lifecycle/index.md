# GovStack's lifecycle and feedback loop: an OLN interpretation

- Record: `govstack-lifecycle`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public pages, drafted the record and interpreted the lifecycle; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Removed stale branch language during the 2026-12-08 A3 review; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-lifecycle/>

## Summary

An OLN interpretation of how GovStack's four offerings connect, from identifying reusable capabilities to procurement and feedback. The entry point for GovStack itself is the govstack record; this record adds an eleven-stage sequence, distinguishes documented process from interpretation, and argues that the feedback loop from implementation evidence to standards is not demonstrated.

## Notes

Scope. The upstream \`govstack\` record is the entry point for GovStack's surfaces and authority. This record is the lifecycle companion; its eleven-stage sequence is OLN interpretation, not a GovStack process.

Why a lifecycle. GovStack's public pages describe separate offerings: specifications, a testing service and simulation, learning material, and a marketplace. A reader can see the parts but not how an implementation moves between them. The eleven stages below are OLN's attempt to make that movement explicit and testable. Service patterns (version 0.3) sit beside the specifications as a service-design layer and are not a stage in this sequence.

The eleven stages. 1. Identify reusable public-sector capabilities, using the building-block catalogue and reference use cases. 2. Develop common architectural and functional requirements in working groups under the specification framework. 3. Publish versioned specifications and API contracts, with semantic versioning on the whole specification and OpenAPI for service APIs. 4. Develop or adapt software implementations, through new software, updated software or the adapter path. 5. Establish conformance evidence, using the deployment, requirement and API categories and the testing service's self-assessments. 6. Demonstrate interoperability through testing and simulation, with GovTest as the public surface and the specification template's requirement-to-test mapping as the documented expectation. 7. Enable market discovery through GovMarket's software, company and freelancer listings. 8. Prepare government institutions through GovLearn, the Enable Package and the playbook's strategy and capacity chapters. 9. Procure software and professional services through the playbook's five-step process and the adapted Software Requirements Specification. 10. Deploy, operate and evaluate services under the cross-functional requirements and the launch guidance. 11. Feed implementation experience back into standards and software communities through working groups, repositories, decision records and the playbook backlog.

What is documented and what is inferred. The artifacts behind stages 1-3 are documented in the working groups and the specification framework; stages 4-5 in the specification-use and compliance pages; stage 6 in GovTest and the template; stages 7-9 in GovMarket, GovLearn and the procurement chapter; stage 10 in the cross-functional requirements; stage 11 in the working groups and repositories. The sequence is inferred. GovStack does not publish this eleven-stage process, and a stage can run in parallel with or before an earlier one.

Where the loop is weak. The feedback channels exist, but the pages read do not describe a mechanism that turns operational evidence from a government deployment into a specification change, nor a public record of such changes. Working-group pages list meetings and specifications but not how implementation evidence is weighed. The playbook's version history records editorial restructuring, not implementation findings. The specification-framework's versioning chapter is a proposal that lists its own unresolved questions for the Architecture Working Group. This is an OLN assessment from the public documents, not a statement from GovStack.

How to use this record. Read it with govstack-working-groups for the group structure and decision records, govstack-specification-framework for the requirement model, govstack-dpi-architecture for the architecture, and the procurement, compliance, market and readiness records for the later stages. The lifecycle is a research aid: it should be tested against published country experiences before it is treated as a description of practice.

## Claims

### GovStack's offerings page groups its work as GovSpecs, GovTest, GovLearn and GovMarket.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 2026-12-04 the specifications documentation carried release label 26Q1.3 and the architecture document displayed version 2.2.0.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack published its GovSpecs 2.0 strategy for 2025-2027 on 19 August 2025.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's FAQ says the initiative does not develop software building blocks itself.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's FAQ says GovStack is part of the Digital Public Goods Alliance Roadmap.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack publishes a versioned Service Patterns document covering functional service journeys and reusable step patterns.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [GovStack: Accelerating the Digital Transformation of Government Services](<https://govstack.global/>)
  - Describes GovStack as an open technical blueprint for a sovereign digital state, names BMZ, GIZ, DIAL, ITU and Estonia as partners, and links the specifications, playbook, demonstration environment, learning hub and marketplace.
  - Revision: Checked 2026-12-04
- [Our Offerings](<https://govstack.global/offerings/>)
  - Groups the work as GovSpecs, GovTest, GovLearn and GovMarket, and separately as technical specifications, guides, eLearning, a demonstration environment and a marketplace.
  - Revision: Checked 2026-12-04
- [Frequently Asked Questions](<https://govstack.global/about/faq/>)
  - States that GovStack does not develop software building blocks itself, that it is part of the Digital Public Goods Alliance Roadmap, and that products based on its specifications are made available in a catalogue.
  - Revision: Checked 2026-12-04
- [GovSpecs 2.0 Strategy (2025-2027)](<https://govstack.global/news/govspecs-2-0-strategy-2025-2027-a-blueprint-for-future-ready-digital-public-services/>)
  - Dated 19 August 2025; sets out expansion of building-block specifications, service-design guides, implementation guides, more compliant software including open-source digital public goods, and AI-readiness from 2026.
  - Revision: Published 2025-08-19; checked 2026-12-04
- [GovStack Specification: Introduction](<https://specs.govstack.global/>)
  - The documentation entry point, carrying release label 26Q1.3 and the Apache-2.0 licence notice.
  - Revision: Release 26Q1.3; checked 2026-12-04
- [GovStack Architecture 2.2.0](<https://specs.govstack.global/architecture>)
  - Describes five areas: common terminology, nine principles, interoperability architecture, the specification framework and cross-functional requirements; says compliance is mandatory for projects applying GovStack principles and for solutions on GovMarket.
  - Revision: 2.2.0; checked 2026-12-04
- [Implementation Playbook: version history](<https://specs.govstack.global/implementation-playbook/annex/1-version-history>)
  - Lists the playbook's releases, including 1.0.0-rc (2 February 2026), 1.0.0 (26 March 2026), 1.0.1 (15 April 2026) and 1.0.2 (2 June 2026).
  - Revision: Checked 2026-12-04
- [Service Patterns 0.3](<https://specs.govstack.global/service-patterns>)
  - Defines functional patterns for common service journeys (apply, register, request, make a payment, report, book) and step patterns (collect information, verify identity, upload documents, match records, calculate fees, send notification) as starting points rather than rigid templates.
  - Revision: 0.3; checked 2026-12-04

## Related records

- [govstack-working-groups](<https://mgifford.github.io/oln/records/govstack-working-groups/>)
- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [govstack-dpi-architecture](<https://mgifford.github.io/oln/records/govstack-dpi-architecture/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-institutional-readiness](<https://mgifford.github.io/oln/records/govstack-institutional-readiness/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)

## Next steps

Read GovStack's published adoption reports and impact stories and test the eleven-stage lifecycle against at least two country experiences. Ask GovStack which working group owns each offering and whether implementation evidence has ever caused a specification change. Reconcile this record with the upstream \`govstack\` project record and \`govstack-specification-governance\`, which already map GovStack's surfaces; decide whether this is the lifecycle companion or is folded into them.

## Cite this record

Mike Gifford. "GovStack's lifecycle and feedback loop: an OLN interpretation." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-lifecycle/

Stable identifier: `govstack-lifecycle`
