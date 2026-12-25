# Conformance, licensing, DPG status and community health are four different tests

- Record: `govstack-open-source-stewardship`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited GovStack, DPG and procurement sources, drafted the record and the proposed supplier evidence set; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Removed stale branch language during the 2026-12-08 A3 review; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-open-source-stewardship/>

## Summary

GovStack compliance does not require open source: the architecture principles recommend it to avoid lock-in, and the development cross-functional requirement for an OSI-approved licence is RECOMMENDED rather than REQUIRED. Digital Public Good recognition is a separate assessment of a solution's design against nine indicators, and the DPG maturity self-assessment is a product-owner exercise across seven pillars. None of these establishes that a supplier maintains the upstream project, contributes fixes, or can sustain the software after the contract ends.

## Notes

Six things that are often conflated. First, compliance with open standards: a software implementation satisfies a named version of a GovStack specification. Second, availability under an open-source licence: the repository carries an OSI-approved licence and the dependencies are compatible. Third, recognition as a Digital Public Good: the DPGA assesses the solution against its standard and lists it in the registry. Fourth, sustainability of the underlying software community: maintainers, funding, release cadence, security response and succession. Fifth, capability and conduct of a supplier: whether a particular company can deliver, maintain and contribute responsibly. Sixth, institutional ability to operate and govern the implementation: whether the government has the skills, mandate and funding to run it. A pass on one does not imply a pass on another.

What GovStack actually requires. The architecture's openness principle says specifications, guides and documentation are open under Apache 2.0 and recommends the Standard for Public Code, but says open source is not required for compliant software. The development cross-functional requirement \`govstack-cfr-development\#req-3\` is classed RECOMMENDED, EXTENSIBLE and AUDITABLE: every repository should include an OSI-approved licence at the root, third-party dependency licences should be compatible, and Apache 2.0 is the default for GovStack. Requirement \#9, also RECOMMENDED, recommends following the Standard for Public Code. A software product can therefore be GovStack compliant without being open source, and an open-source product can fail GovStack compliance.

What the DPG Standard assesses. The DPGA says the standard decides whether a digital solution conforms to the definition of a digital public good, using nine indicators: SDG relevance, open licensing, clear ownership, platform independence, documentation, mechanism for extracting data, privacy and applicable laws, standards and best practices, and the 9A/9B/9C indicators for data privacy and security, inappropriate and illegal content, and protection from harassment. The standard states that it focuses exclusively on the design of the core solution and does not evaluate local implementations. It is licensed CC BY-SA 4.0.

What the DPG maturity self-assessment assesses. The DPGA self-assessment tool covers seven pillars: governance, security and privacy, open standards, product roadmap, source code, total cost and composability. It maps nine indicators to those pillars, runs a three-step wizard, and reports maturity bands with confidence levels on a radar chart. Product owners must log in through the DPG nomination portal to submit an assessment. It is a product-owner self-assessment about a product and its community, not an assessment of a government institution or of a supplier's conduct.

What GovStack says about the relationship. GovStack's FAQ says GovStack is part of the Digital Public Goods Alliance Roadmap and supports governments to deploy, maintain and evolve DPGs for digital public infrastructure. The GovSpecs 2.0 strategy says it will increase the availability of compliant software options in GovMarket, including open-source digital public goods. The organizational link is real; it does not make a GovStack listing and a DPG listing the same assessment.

What the procurement guidance asks for. The playbook's sixth criterion asks software providers to show transparent development practices and clear licensing and update policies; the eighth asks for ongoing product innovation, published roadmaps, regular updates, openness to co-creation, training, collaboration and capacity building. These are sensible questions. The pages read do not provide a method for verifying the answers or for continuing to verify them during contract performance.

A proposed evidence set for supplier contribution. This list is an OLN proposal, not a GovStack rubric. It is deliberately qualitative and link-based rather than count-based. Accepted upstream contributions, with links to the pull requests and the maintainers' review. Meaningful issue reporting and triage, including reproduction steps and follow-up. Code review on others' changes, not only on the supplier's own. Documentation improvements. Automated and manual test contributions, including regression tests for fixed defects. Accessibility remediation, including manual and assistive-technology testing evidence. Security maintenance, including response times and advisories. Participation in community governance, such as working groups, technical committees or release management. Financial support for maintainers or sponsorship of shared infrastructure. Contributions to interoperability standards or profiles. Reduction of unnecessary downstream patches. Responsible management of forks, including an upstreaming plan. Community training and knowledge sharing. Succession planning and continuity of support. Translations, community support and other non-code contributions.

What not to use as a proxy. Raw commit counts, GitHub stars and contributor counts measure attention or volume, not competence, quality or sustainability. A supplier can have a high commit count while making review harder, or a low count while funding the maintainers who do the work. These numbers can be a starting point for a conversation, never a score.

Mechanisms for continuing evidence. Procurement can ask for evidence at award and then again during performance: an annual contribution report with links to reviewed artefacts, maintainer references, a public roadmap commitment, security-response evidence, funding transparency, and a named continuity plan. The contract can make part of the payment conditional on evidence that the upstream project was left healthier, not on the number of commits. These are OLN proposals; they need legal review and a way to avoid rewarding performative activity.

The commons question. A government that buys an implementation and never funds the upstream project is relying on someone else's maintenance. A government that funds maintainers, shared tests, documentation or standards work is investing in the digital commons. The first can be cheaper in year one and more expensive in year five; the second is harder to procure and easier to sustain. See govstack-total-cost-question.

## Claims

### GovStack's development cross-functional requirement for an OSI-approved open-source licence is RECOMMENDED, not REQUIRED.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's architecture principles say its specifications, guides and documentation are open under Apache 2.0.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPG Standard assesses the design of the core solution against nine indicators and does not evaluate local implementations.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPG maturity self-assessment covers seven product and community pillars and is completed by the product owner.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack says it is part of the Digital Public Goods Alliance Roadmap, which is an organizational link, not an equivalence of assessments.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The GovStack procurement pages read ask about licensing, roadmaps and capacity building but provide no method for verifying ongoing upstream contribution.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [3 Principles](<https://specs.govstack.global/architecture/3-principles>)
  - Says GovStack materials are open under Apache 2.0, recommends the Standard for Public Code, and says open source is not required for compliant software but highly recommended.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [6.1 Development](<https://specs.govstack.global/architecture/6-cross-functional-requirements/6.1-development>)
  - Requirement \#3 on an OSI-approved licence and requirement \#9 on the Standard for Public Code are both RECOMMENDED, EXTENSIBLE and AUDITABLE.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Digital Public Goods Standard](<https://www.digitalpublicgoods.net/standard>)
  - Lists the nine indicators, says the standard focuses on the core solution and not local implementations, and records CC BY-SA 4.0 as its licence.
  - Revision: Checked 2026-12-04
- [DPGA DPG Self-Assessment Tool](<https://maturity.digitalpublicgoods.net/>)
  - A product-owner self-assessment across seven pillars, nine indicators and a three-step wizard, with maturity bands and confidence levels.
  - Revision: Checked 2026-12-04
- [Frequently Asked Questions](<https://govstack.global/about/faq/>)
  - Says GovStack is part of the Digital Public Goods Alliance Roadmap and supports governments to deploy, maintain and evolve DPGs.
  - Revision: Checked 2026-12-04
- [GovSpecs 2.0 Strategy (2025-2027)](<https://govstack.global/news/govspecs-2-0-strategy-2025-2027-a-blueprint-for-future-ready-digital-public-services/>)
  - Says the strategy will increase compliant software in GovMarket, including open-source digital public goods.
  - Revision: Published 2025-08-19; checked 2026-12-04
- [3\. Evaluate Software and Service Providers](<https://specs.govstack.global/implementation-playbook/implementation/procure-and-launch-services/procure-software-and-services/3.-evaluate-software-and-service-providers>)
  - Criterion 6 asks for transparent development and clear licensing and update policies; criterion 8 asks for roadmaps, collaboration, training and capacity building.
  - Revision: Playbook 1.0.2; checked 2026-12-04

## Related records

- [gov-oss-licensing](<https://mgifford.github.io/oln/records/gov-oss-licensing/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [gov-oss-governance-funding](<https://mgifford.github.io/oln/records/gov-oss-governance-funding/>)
- [gov-oss-usability-sustainability-sovereignty](<https://mgifford.github.io/oln/records/gov-oss-usability-sustainability-sovereignty/>)
- [govstack-upstream-contribution-question](<https://mgifford.github.io/oln/records/govstack-upstream-contribution-question/>)
- [govstack-dpg-readiness-transfer-question](<https://mgifford.github.io/oln/records/govstack-dpg-readiness-transfer-question/>)
- [govstack-procurement](<https://mgifford.github.io/oln/records/govstack-procurement/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-total-cost-question](<https://mgifford.github.io/oln/records/govstack-total-cost-question/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)

## Next steps

Test the proposed evidence set on a sample of listed projects, using public artefacts only and no vendor names. Ask GovStack whether any procurement has required upstream contribution evidence during performance. Read the DPGA review policy for what a DPG review actually verifies. Cross-link the existing \`govstack-ai-skills\` assessment and the repository inventory, which record unlicensed GovStack repositories and the limits of activity data.

## Cite this record

Mike Gifford. "Conformance, licensing, DPG status and community health are four different tests." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-open-source-stewardship/

Stable identifier: `govstack-open-source-stewardship`
