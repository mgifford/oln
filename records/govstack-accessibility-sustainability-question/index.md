# How can accessibility and environmental sustainability become meaningful infrastructure requirements?

- Record: `govstack-accessibility-sustainability-question`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public sources, drafted the question record; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Aligned the question with the maintainer's 2026-12-08 accessibility policy; did not answer or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-accessibility-sustainability-question/>

## Summary

GovStack classifies WCAG 2.1 AA as RECOMMENDED in its quality requirements, while its playbook uses mandatory wording for WCAG 2.2 AA for government documents and its procurement guidance asks for accessibility evidence. Environmental sustainability appears in procurement criteria but not in the cross-functional requirements. OLN's position is that WCAG 2.2 AA should be the baseline for applicable web interfaces and content, with applicable AAA criteria pursued where practical, ATAG principles for authoring systems and the W3C Web Sustainability Guidelines for environmental work. This question asks what would make accessibility and environmental sustainability meaningful, testable infrastructure requirements rather than optional qualities.

## Notes

Accessibility. The quality cross-functional requirement \#3 is RECOMMENDED, IMMUTABLE and OBSERVABLE, and pins WCAG 2.1 AA. The playbook's inclusion page uses mandatory wording for WCAG 2.2 AA for documents and cites the European Accessibility Act, the Web Accessibility Directive and EN 301 549. The procurement evaluation criterion asks for accessibility testing results and WCAG compliance. The 1.0.0 cross-cutting requirements had no accessibility requirement at all. WCAG 2.2 builds on 2.1 and 2.0; it is not a competing standard. Success Criterion 4.1.1 Parsing was removed in 2.2 and is obsolete for HTML and XML under earlier versions. Accessibility is broader than WCAG: it includes usability, inclusive design, personalisation and research with disabled people. Authoring interfaces and content-generating platforms should apply ATAG 2.0 principles.

Environmental sustainability. The procurement criterion asks for environmental policies or certifications, but no cross-functional requirement sets an energy, carbon, page-weight or device-longevity obligation. The W3C Web Sustainability Guidelines are a Group Note Draft, not a Recommendation. They can inform a requirement, but they do not yet supply a single conformance model.

What would make them meaningful. A mandatory baseline with a named version; a definition of the assessed object (page, service journey, software product, hosting); a test method that combines automated, manual, assistive-technology and participant evidence for accessibility, and measured resource data for environment; a disclosure format; a procurement clause; and a maintenance obligation across releases. For accessibility, the baseline should be WCAG 2.2 AA with a defined conformance scope, versioned requirements, testable acceptance criteria and evidence; Level AAA criteria should be pursued where practical but not claimed wholesale.

What evidence would answer it. A specification change that makes the requirement mandatory, with a test mapping; a published assessment that found a real failure and a remedy; and a procurement example where the requirement changed the award. An answer may be that accessibility and environmental sustainability should both be mandatory for public services, but the environmental measurement method is not yet mature enough to support a single conformance claim.

## Sources and positions

- [6.4 Quality](<https://specs.govstack.global/architecture/6-cross-functional-requirements/6.4-quality>)
  - Classifies WCAG 2.1 AA as RECOMMENDED, IMMUTABLE and OBSERVABLE and contains no environmental requirement.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Ensuring Inclusion and Accessibility When Designing E-Government Services](<https://specs.govstack.global/implementation-playbook/implementation/design-service/ensuring-inclusion-and-accessibility-when-designing-e-government-services>)
  - Says government documents must meet WCAG 2.2 AA and cites the European Accessibility Act, the Web Accessibility Directive and EN 301 549.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [3\. Evaluate Software and Service Providers](<https://specs.govstack.global/implementation-playbook/implementation/procure-and-launch-services/procure-software-and-services/3.-evaluate-software-and-service-providers>)
  - Asks for accessibility testing results and environmental policies or certifications as provider criteria.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [WCAG 2.2](<https://www.w3.org/TR/WCAG22/>)
  - W3C Recommendation of 12 December 2024, the current version and a later version than the one GovStack requires.
  - Revision: W3C Recommendation 2024-12-12; checked 2026-12-04
- [Web Sustainability Guidelines](<https://www.w3.org/TR/web-sustainability-guidelines/>)
  - W3C Group Note Draft dated 16 October 2026, guidance rather than a conformance standard.
  - Revision: Group Note Draft 2026-10-16; checked 2026-12-04
- [Accessibility Roles and Responsibilities Mapping](<https://www.w3.org/WAI/planning/arrm/>)
  - A WAI draft mapping accessibility responsibilities to roles, useful for assigning ownership.
  - Revision: Draft; checked 2026-12-04
- [Authoring Tool Accessibility Guidelines (ATAG) Overview](<https://www.w3.org/WAI/standards-guidelines/atag/>)
  - ATAG 2.0 applies accessibility principles to authoring tools and content-generating systems, not only to the content they produce.
  - Revision: Checked 2026-12-08

## Related records

- [govstack-accessibility-requirement-disagreement](<https://mgifford.github.io/oln/records/govstack-accessibility-requirement-disagreement/>)
- [govstack-evaluation-framework](<https://mgifford.github.io/oln/records/govstack-evaluation-framework/>)
- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [wsg](<https://mgifford.github.io/oln/records/wsg/>)
- [wai-users](<https://mgifford.github.io/oln/records/wai-users/>)
- [guidepup](<https://mgifford.github.io/oln/records/guidepup/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)

## Next steps

Ask GovStack whether the WCAG requirement will move to WCAG 2.2 or become REQUIRED, and whether it will define a conformance scope. Test an accessibility evidence package that combines automated, manual and assistive-technology results. Define a minimal environmental baseline before proposing a requirement. Propose ATAG 2.0 for content-authoring building blocks and the Web Sustainability Guidelines as a starting reference, clearly as OLN recommendations.

## Cite this record

Mike Gifford. "How can accessibility and environmental sustainability become meaningful infrastructure requirements." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-accessibility-sustainability-question/

Stable identifier: `govstack-accessibility-sustainability-question`
