# Eight objects of evaluation: an independent OLN framework proposal for DPI decisions

- Record: `govstack-evaluation-framework`
- Type: practice
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited standards and frameworks, drafted the eight-dimension synthesis and the minimum gates; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 reclassification of the eight-object framework as an independent OLN proposal; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-evaluation-framework/>

## Summary

GovStack's public evaluations concentrate on one object, the software implementation, while governments also need to judge institutions, integrated systems, software communities, suppliers, service quality, production operations and environmental footprint. This record sets out eight evaluation dimensions, the object each one assesses, the standards and tools that exist, the evidence each needs and the limits of that evidence. It is an OLN synthesis, not a GovStack framework, and it deliberately refuses a single composite score. Each dimension separates evidence of compliance, evidence of failure, evidence that is inconclusive or insufficient, and matters that have not been assessed. Community-health indicators are relevant to project sustainability but do not substitute for the other dimensions. The framework is an evolving OLN proposal that needs testing and external feedback; it is not an established standard or a validated assessment instrument.

## Notes

Why separate objects. Each dimension has a different object, a different evidence base, a different assessor and a different failure mode. A software product can pass a conformance test and still fail in production, a capable supplier can maintain a weak product, a healthy community can sit behind an institution that cannot procure, and an accessible interface can sit on a service nobody can complete. Combining these into one score hides which one failed.

How to read a dimension. For each of the eight objects, record four different states: evidence of compliance, evidence of failure, evidence that is insufficient or inconclusive, and matters that have not been assessed. Do not convert an absence of evidence into a failure or a pass. Do not merge the dimensions into a single composite score. The objects are institutional readiness, technical conformance, interoperability, project sustainability, supplier capability, service quality, operational resilience and environmental sustainability. Cross-cutting questions about data sovereignty, data ownership and portability, security and privacy, supplier exit, long-term maintenance, accessibility and public accountability belong inside the relevant dimensions rather than in a ninth score.

This is an OLN synthesis. It is not an official GovStack evaluation framework, and it has not been validated against a real assessment. It is offered as a structure for a procurement team, an auditor or a researcher to use and criticise.

Dimension 1: institutional readiness. Object: the government institution. Central question: can it responsibly procure, govern and operate the infrastructure? Existing references include UNDP's Digital Maturity Assessment, the World Bank's GovTech Maturity Index, OECD's Digital Government Index, the EU's IMAPS, and GovStack's own learning and enablement offerings. Evidence includes a named accountable owner, a mandate, a budget line, an architecture review record, procurement capability and a maintenance plan. Methods include document review, structured interviews and a self-assessment validated by someone independent. Limits: country-level indices are not project-specific; self-assessments are subject to optimism; capability is not the same as an outcome.

Dimension 2: technical conformance. Object: the software implementation. Central question: does it satisfy a specified version of the technical requirements? Existing references include the GovStack cross-functional and building-block requirements, OpenAPI definitions and validators, the GovStack compliance categories and test harness, and the specification template's requirement-to-test mapping. Evidence includes requirement-level results, the specification and software versions, the test report, deployment documentation and a fit-gap analysis. Methods include automated tests, documented manual procedures, audit artefacts and, where possible, independent re-testing. Limits: the claim is scoped to a version and a configuration; an adapter may mediate the contract; a self-assessment is not an independent test; a lab environment is not production.

Dimension 3: interoperability. Object: the integrated system of two or more independently developed components. Central question: can the components work together? Existing references include the European Interoperability Framework layers, GovStack's interoperability model, OpenHIE, FHIR and IHE profiles, and the DPI-H draft's architecture-conformance question. Evidence includes scenario definitions, exchange logs, integration test results, error and retry behaviour, data mapping and a named owner for each interface. Methods include end-to-end scenario tests, negative tests, production monitoring and periodic re-testing after a component changes. Limits: a successful lab test does not establish production behaviour; data quality and volume can change the result; a partial scenario can pass while an important path is untested.

Dimension 4: project sustainability. Object: the underlying software community. Central question: can the project remain viable over time? Existing references include the DPG Standard, the DPG maturity self-assessment pillars and the Standard for Public Code. Evidence includes governance documents, release history, security advisories, maintainer and funding arrangements, succession planning and reviewed contributions. Methods include document review, maintainer interviews and qualitative review of contribution artefacts. Limits: no metric predicts the future; activity measures are proxies; the assessor usually has less information than the maintainer.

Dimension 5: supplier capability. Object: the commercial or nonprofit provider. Central question: can the supplier deliver, maintain and contribute responsibly? Existing references include the eight GovStack procurement criteria, the service-company experience ladder, procurement law and reference checks. Evidence includes past performance, references, financial statements, staff and continuity plans, security response and contribution artefacts. Methods include structured evaluation, reference checks and evidence review. Limits: past performance is not a guarantee; references are selected by the supplier; the GovStack ladder measures familiarity and time, not quality.

Dimension 6: service quality. Object: the implemented public service. Central question: does it meet the needs of the people who use it? Existing references include WCAG 2.2, ATAG for authoring tools, ARRM for roles and responsibilities, ACT for reproducible test rules, and service-design and usability methods. Evidence includes manual and assistive-technology test results, evaluation involving disabled people, task-completion rates, complaints and performance data. Methods include usability testing, participant testing, analytics, mystery shopping and longitudinal research. Limits: samples and contexts differ; automated checks cover only part of accessibility; a compliant page is not a completed service journey.

Dimension 7: operational resilience. Object: the production environment. Central question: can it remain secure, reliable, maintainable and recoverable? Existing references include GovStack's deployment and security cross-functional requirements, including backup and restore, transport security, secret management, logging and a software bill of materials. Evidence includes restore tests, incident logs, penetration-test results, patch times, uptime and capacity data. Methods include audits, disaster-recovery drills, monitoring and tabletop exercises. Limits: an audit is a point-in-time view; responsibility may be split between government and supplier; a clean audit does not prove a service will recover.

Dimension 8: environmental sustainability. Object: the infrastructure and operations that provide the service. Central question: what resources are required, and with what environmental cost? Existing references are thin: the W3C Web Sustainability Guidelines are a Group Note Draft dated 16 October 2026, and GovStack's procurement guidance asks for environmental policies or certifications without a technical requirement or measurement method. Evidence could include hosting energy data, page weight, device longevity, travel and e-waste. Methods include measurement, supplier reporting and audit. Limits: the field is immature, boundaries are contested, and a policy or certificate is not a measurement.

Mandatory and desirable evidence. This is an OLN proposal. A minimum gate for each dimension would be: a named owner and a budget for institutional readiness; a versioned requirement-level result for technical conformance; a defined end-to-end scenario and its result for interoperability; a governance and funding statement for project sustainability; a verified reference and a continuity plan for supplier capability; manual and assistive-technology evidence for service quality; a restore test and an incident process for operational resilience; and a measured resource baseline for environmental sustainability. Everything beyond the gate is desirable. The gate is not a pass mark; it is the minimum needed to make a judgement.

Three evidence states. Use 'evidenced pass', 'evidenced fail' and 'not assessed, with the reason'. Absence of evidence is not evidence of failure. A missing result may mean the dimension was out of scope, the evidence was not requested, the assessor lacked access, or the test was not run. A procurement team should record which.

No single score. Do not average the eight dimensions. A weighted score can let a strong technical result conceal a failed accessibility test or an unsustainable supplier. Report each dimension separately, with its evidence and its limitations, and let the decision-maker see the trade-offs. If a summary is required, use a profile of pass, fail and not assessed, not a number.

Who assesses. Technical conformance may be assessed by a test lab or the buyer's technical team; interoperability by an integration team; institutional readiness by an independent reviewer; service quality by users and accessibility specialists; operational resilience by security and operations staff; environmental sustainability by a measurement specialist; project sustainability and supplier capability by procurement with community references. The assessor's independence should be recorded.

What this framework does not do. It does not tell a government how to weight the dimensions, what threshold to set, or which dimension matters most in a given context. It does not replace legal, financial or clinical judgement. It does not make GovStack or any other framework authoritative. It is a map of the questions, not an answer.

## Claims

### GovStack's published compliance categories assess a software implementation against a building-block specification, not an institution, a supplier or a service outcome.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPG Standard assesses the design of a core solution and does not evaluate local implementations.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPI-H draft separates conformance of systems, conformance of an architecture and achievement of health goals.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### WCAG 2.2 conformance is defined for web pages, complete processes and sets of pages, not for an organisation or a service's outcomes.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The W3C Web Sustainability Guidelines were a Group Note Draft dated 16 October 2026 when read.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### W3C's Accessibility Roles and Responsibilities Mapping resource was marked as a draft when read.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [5.5 Specification Use](<https://specs.govstack.global/architecture/5-specification-framework/5.5-specification-use>)
  - Describes what a GovStack specification claims for governments, donors, suppliers and architects, and the 100% REQUIRED rule for GovMarket.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [How is Compliance Measured?](<https://govstack.global/software/how-is-compliance-measured/>)
  - Defines the deployment, requirement and API compliance categories, which assess software rather than institutions or suppliers.
  - Revision: Checked 2026-12-04
- [Reference Architecture for Digital Public Infrastructure for Health (Draft V1.0)](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>)
  - Separates conformance of systems, conformance of the architecture and achievement of health goals, and proposes minimum conformance requirements and a test bed.
  - Revision: Draft V1.0; checked 2026-12-04
- [Digital Public Goods Standard](<https://www.digitalpublicgoods.net/standard>)
  - Assesses the design of a core solution against nine indicators and does not evaluate local implementations.
  - Revision: Checked 2026-12-04
- [DPGA DPG Self-Assessment Tool](<https://maturity.digitalpublicgoods.net/>)
  - A product-owner self-assessment across seven product and community pillars, with maturity bands and confidence levels.
  - Revision: Checked 2026-12-04
- [Web Content Accessibility Guidelines (WCAG) 2.2](<https://www.w3.org/TR/WCAG22/>)
  - W3C Recommendation of 12 December 2024; success criteria at levels A, AA and AAA, with conformance assessed for pages and processes.
  - Revision: W3C Recommendation 2024-12-12; checked 2026-12-04
- [Authoring Tool Accessibility Guidelines (ATAG) Overview](<https://www.w3.org/WAI/standards-guidelines/atag/>)
  - ATAG is a W3C Recommendation for authoring tools, covering both the accessibility of the tool's interface and the accessibility of content it produces.
  - Revision: Checked 2026-12-04
- [Accessibility Roles and Responsibilities Mapping (ARRM)](<https://www.w3.org/WAI/planning/arrm/>)
  - A WAI resource marked as a draft that maps accessibility responsibilities to roles across a project.
  - Revision: Draft; checked 2026-12-04
- [Accessibility Conformance Testing (ACT) Overview](<https://www.w3.org/WAI/standards-guidelines/act/>)
  - Describes the ACT Rules Format, a W3C Recommendation for writing reproducible accessibility test rules; the overview says version 1.1 was published in February 2026.
  - Revision: Checked 2026-12-04
- [Web Sustainability Guidelines (WSG)](<https://www.w3.org/TR/web-sustainability-guidelines/>)
  - W3C Group Note Draft dated 16 October 2026, offering guidance on environmental sustainability of web products and services.
  - Revision: Group Note Draft 2026-10-16; checked 2026-12-04

## Related records

- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-institutional-readiness](<https://mgifford.github.io/oln/records/govstack-institutional-readiness/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-open-source-stewardship](<https://mgifford.github.io/oln/records/govstack-open-source-stewardship/>)
- [govstack-health-infrastructure](<https://mgifford.github.io/oln/records/govstack-health-infrastructure/>)
- [govstack-accessibility-sustainability-question](<https://mgifford.github.io/oln/records/govstack-accessibility-sustainability-question/>)
- [gov-oss-evaluation-questions](<https://mgifford.github.io/oln/records/gov-oss-evaluation-questions/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)
- [open-scans](<https://mgifford.github.io/oln/records/open-scans/>)
- [vital-core](<https://mgifford.github.io/oln/records/vital-core/>)
- [oln-automated-checks-experiment](<https://mgifford.github.io/oln/records/oln-automated-checks-experiment/>)
- [wai-users](<https://mgifford.github.io/oln/records/wai-users/>)
- [wsg](<https://mgifford.github.io/oln/records/wsg/>)

## Next steps

Test the eight dimensions on one real procurement or implementation, recording for each dimension the evidence found, the evidence missing and the assessor. Ask an accessibility specialist and a procurement officer to critique the minimum gates. Publish it as an evolving proposal, invite external feedback, and do not call it a validated instrument until that test is done.

## Cite this record

Mike Gifford. "Eight objects of evaluation: an independent OLN framework proposal for DPI decisions." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/govstack-evaluation-framework/

Stable identifier: `govstack-evaluation-framework`
