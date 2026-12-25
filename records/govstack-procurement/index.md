# Procurement with GovStack: from service design to a requirement-by-requirement SRS

- Record: `govstack-procurement`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited procurement pages and drafted the record, including the product/service/commons analysis; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-procurement/>

## Summary

GovStack's Implementation Playbook describes a five-step procurement sequence: design the service, design the architecture, adapt GovSpecs to local needs, collect market insights, then evaluate software and service providers. The output is a Software Requirements Specification used as a procurement annex, with bidders answering each requirement and providing evidence. The playbook treats GovSpecs as a reference to adapt rather than a fixed standard, and it explicitly separates evaluation of the software from evaluation of the provider.

## Notes

The documented sequence. The procurement chapter sets out five steps. First, design the service: define user needs, objectives and the service journey. Second, design the architecture: identify the relevant building blocks, cross-functional requirements, data flows and integrations. Third, adapt GovSpecs to local needs: map them to local workflows, data models and regulatory constraints, define where local APIs differ and where adapters are needed, adjust functional and non-functional requirements, and document justified deviations for architecture governance. Fourth, collect market insights: use requests for information, supplier consultations, reusable government solutions, demonstrations, sandbox sessions or pilots, peer governments and standards mapping, and use GovMarket for discovery. Fifth, evaluate software and service providers against transparent criteria, using the adapted SRS as the primary reference.

The SRS is the hinge. The adaptation page says GovSpecs act as a reference rather than a standard. The adapted requirements become a Software Requirements Specification included as a procurement annex, and bidders must describe how their proposal meets each requirement and provide evidence. That is the point where a specification identifier can become a contract term, if the requirement identifiers are preserved and the specification version is pinned. The pages read do not prescribe that pinning format.

Separating software from services. The market-insights chapter says a technically strong solution can be delivered by a weak provider and a strong provider can offer a solution that does not meet GovStack's principles, so software and service providers should be evaluated separately even under the same procurement law. Software research covers technical specifications and functional performance, interoperability and open standards, compatibility and reuse, security, and licensing, ownership and long-term sustainability. Provider research covers qualifications and reliability, comparable public-sector experience, financial stability and risk, governance and ethics, delivery capacity and project management, and long-term maintenance, service levels and support. The evaluation chapter repeats the split for each of its eight criteria.

The eight criteria. The playbook lists technical capability and professional competence; interoperability and standards compliance; security and data protection; service delivery track record; financial and organisational reliability; ethical governance, transparency and accountability; sustainability, accessibility and inclusion; and innovation, collaboration and capacity building. For each, it gives separate expectations for software providers and service providers. Accessibility appears under the seventh criterion, with accessibility testing results and WCAG named as evidence, and environmental sustainability appears there as policies or certifications. Capacity building, training and knowledge transfer appear under the eighth.

What this supports well. The playbook does the following explicitly: starts from outcomes before technology; uses open standards and GovStack requirements as vendor-neutral requirement language; identifies reusable capabilities through building blocks; produces a traceable SRS structure; encourages market research before the tender; supports modular scoping through building blocks; separates software evaluation from provider evaluation; warns against tailored solutions that reduce competition or restrict interoperability; names licensing, ownership and long-term sustainability as software criteria; names maintenance, service levels and support as provider criteria; and asks for knowledge transfer and capacity building.

Where the guidance is thin. The procurement pages read do not set out a total-cost-of-ownership method, model contract clauses for maintenance and security, a standard acceptance-test procedure, a data-portability or migration test, or a model exit and transition plan. The offerings page lists a separate UX Switching and Handover Guide, which suggests transition guidance exists, but its content was not read. The security and deployment obligations live in the cross-functional requirements, not in the procurement chapter. The reproducibility of a compliance report as acceptance evidence is unresolved and is tracked in govstack-compliance-evidence-question.

Product, service and commons. OLN's reading distinguishes three things a government can buy. Purchasing a product buys a licence or subscription and the right to use and update software. Purchasing implementation services buys integration, configuration, training and support for a period. Investing in the digital commons funds the maintenance, documentation, testing and standards work that make the software reusable by others. GovStack's procurement guidance addresses the first two directly and touches the third through licensing, sustainability and capacity-building criteria, but it does not prescribe a funding model for the commons.

How procurement could fund maintenance. A government could include a maintenance line item that funds upstream work, require a share of effort to be contributed upstream, pool a multi-agency contract around a shared component, fund shared conformance testing, or pay for documentation and accessibility remediation that benefits every later adopter. These are OLN proposals, not GovStack requirements. Each needs a contractual mechanism, a evidence trail and a way to avoid paying twice for work that a vendor would have done anyway. The test is whether the contract leaves the shared project stronger than it found it.

Relationship to DITAP and to open-source procurement guidance. DITAP is a curriculum for acquisition professionals; GovStack supplies technical requirement artefacts. They are complementary but evaluate different things: DITAP develops the buyer's capability, GovStack supplies the specification the buyer can use. Neither substitutes for the other, and a government needs both a trained buyer and a defensible technical baseline. The international frameworks GovStack cites, the EU Public Procurement Directive 2014/24/EU, the UNCITRAL Model Law and the World Bank Procurement Framework, set procedural principles; OLN's gov-oss-procurement record collects national open-source procurement guidance from the UK, EU, Netherlands, Germany, Canada and the United States. GovStack aligns with those frameworks but does not replace their rules on competition, transparency or remedies.

A caution for reviewers. This record is general and public. It contains no request for proposals, no pricing, no supplier names and no client material. A real procurement decision needs legal review, a market-specific risk assessment and a named accountable owner.

## Claims

### GovStack's procurement guidance defines five steps: design service, design architecture, adapt GovSpecs, collect market insights and evaluate providers.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The adapted GovSpecs become a Software Requirements Specification used as a procurement annex, with bidders answering each requirement and providing evidence.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack says software and service providers should be evaluated separately even under the same procurement law.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack lists eight provider quality criteria, including interoperability, security, delivery record, financial reliability, accessibility and capacity building.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack describes GovSpecs as a reference to adapt rather than a fixed standard.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The procurement pages read do not set out a total-cost-of-ownership method, model exit clauses or a standard acceptance-test procedure.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Procure Software and Services](<https://specs.govstack.global/implementation-playbook/implementation/procure-and-launch-services/procure-software-and-services>)
  - Sets out the GovStack-aligned procurement process in five steps and says the SRS becomes the primary reference for evaluation.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [1\. Adapt GovSpecs to Local Needs](<https://specs.govstack.global/implementation-playbook/implementation/procure-and-launch-services/procure-software-and-services/1.-adapt-govspecs-to-local-needs>)
  - Says GovSpecs act as a reference rather than a standard, describes adaptation and deviations, and says the resulting SRS is a procurement annex that bidders answer with evidence.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [2\. Collect Market Insights](<https://specs.govstack.global/implementation-playbook/implementation/procure-and-launch-services/procure-software-and-services/2.-collect-market-insights>)
  - Describes early market engagement, GovMarket, and the separation of software-provider research from service-provider research, with a comparison table.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [3\. Evaluate Software and Service Providers](<https://specs.govstack.global/implementation-playbook/implementation/procure-and-launch-services/procure-software-and-services/3.-evaluate-software-and-service-providers>)
  - Lists eight quality criteria and, for each, distinguishes what is expected of software providers and of service providers; names WCAG testing and environmental policies under sustainability and inclusion.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [5.5 Specification Use](<https://specs.govstack.global/architecture/5-specification-framework/5.5-specification-use>)
  - Says governments can adopt specifications selectively and reference cross-functional requirements as a mandatory baseline in procurement; says donors can require compliance in funding agreements.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Implementation Playbook](<https://specs.govstack.global/implementation-playbook>)
  - The playbook entry point, covering strategy and management, service design, architecture and procurement and launch.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [Our Offerings](<https://govstack.global/offerings/>)
  - Lists the guides that sit beside the specifications, including the UX Switching and Handover Guide and the Security Guide.
  - Revision: Checked 2026-12-04

## Related records

- [procurement-ditap](<https://mgifford.github.io/oln/records/procurement-ditap/>)
- [procurement-open-practice](<https://mgifford.github.io/oln/records/procurement-open-practice/>)
- [procurement-posterity-global](<https://mgifford.github.io/oln/records/procurement-posterity-global/>)
- [gov-oss-procurement](<https://mgifford.github.io/oln/records/gov-oss-procurement/>)
- [gov-oss-evaluation-questions](<https://mgifford.github.io/oln/records/gov-oss-evaluation-questions/>)
- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-open-source-stewardship](<https://mgifford.github.io/oln/records/govstack-open-source-stewardship/>)
- [govstack-total-cost-question](<https://mgifford.github.io/oln/records/govstack-total-cost-question/>)
- [govstack-requirements-traceability-question](<https://mgifford.github.io/oln/records/govstack-requirements-traceability-question/>)

## Next steps

Read the UX Switching and Handover Guide and the Security Guide. Look for a published SRS or tender that uses GovStack requirements and check whether requirement identifiers and specification versions were preserved. Ask GovStack whether any procurement has included an upstream maintenance obligation.

## Cite this record

Mike Gifford. "Procurement with GovStack: from service design to a requirement-by-requirement SRS." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-procurement/

Stable identifier: `govstack-procurement`
