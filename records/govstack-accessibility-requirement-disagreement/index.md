# Accessibility in GovStack: different WCAG versions, obligations and scopes across software requirements and document guidance

- Record: `govstack-accessibility-requirement-disagreement`
- Type: disagreement
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-11
- AI assistance: DeepSeek Harness (deepseek-flash): Read the 1.0.0 and 2.x requirements, the playbook guidance, the procurement criterion and the WCAG 2.2 status, and drafted the disagreement without reconciling it; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 accessibility-policy corrections; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-accessibility-requirement-disagreement/>

## Summary

GovStack's 2.x quality cross-functional requirement \#3 classifies WCAG 2.1 AA as RECOMMENDED for user-facing applications, so a software solution can be GovStack compliant without meeting it. The Implementation Playbook uses mandatory wording for WCAG 2.2 AA for government documents, and the procurement guidance asks buyers to check accessibility testing evidence. The 1.0.0 cross-cutting requirements contained no accessibility requirement. These statements use different objects, scopes, versions, obligations and evidence demands, so they are not necessarily a direct contradiction. Together they show that GovStack's published instruments do not establish one accessibility baseline across software, documents and implemented services. WCAG 2.2 builds on 2.1 and 2.0, with Success Criterion 4.1.1 Parsing removed; they are not competing standards. OLN recommends that GovStack make WCAG 2.2 AA mandatory for applicable web interfaces and content, with a defined conformance scope, versioned requirements, testable acceptance criteria and evidence. That is an OLN recommendation, not an existing GovStack requirement.

## Notes

Position A: accessibility is a RECOMMENDED software quality. Requirement \#3 in the 2.x quality cross-functional requirements is headed 'Applications meet the accessibility requirements of WCAG 2.1 at the AA level (RECOMMENDED IMMUTABLE OBSERVABLE)'. It says all user-facing applications conform to WCAG 2.1 AA, that this is a legal baseline in many jurisdictions and a core condition for inclusive government services, and that compliance can be verified through automated scanning combined with structured manual testing. Because the level is RECOMMENDED, a solution that fails it can still be GovStack compliant and can still be listed on GovMarket; its RECOMMENDED coverage is simply lower.

Position B: accessibility is mandatory for government documents. The playbook's inclusion guidance says digital documents must fulfil WCAG 2.2 AA requirements, use clear language and support screen readers with full keyboard navigation. It cites the European Accessibility Act, the Web Accessibility Directive and EN 301 549, and describes accessibility as something to anchor in vision, principles and governance. The procurement evaluation page asks buyers to verify accessibility through testing results and WCAG compliance, and lists accessibility under a provider quality criterion. GovStack's principles include 'Design for everyone' and say services should be inclusive, legible and readable.

Position C: the historical baseline. The 1.0.0 cross-cutting requirements contained no accessibility requirement. A search of that page for WCAG or accessibility found nothing. The 2.x quality requirements added the RECOMMENDED requirement. The direction of travel is from absent to recommended, not from required to optional, but the current software obligation is still optional.

The five dimensions to keep separate. (1) WCAG version: 2.1 AA in the software requirement, 2.2 AA in the playbook. WCAG 2.2 builds on 2.1 and 2.0; it is not a rival standard. Success Criterion 4.1.1 Parsing was removed in 2.2 and is obsolete for HTML and XML content under the earlier versions. (2) Scope: user-facing applications in the requirement; government documents in the playbook; implemented public services in the procurement guidance. (3) Obligation: RECOMMENDED in the requirement; mandatory wording in the playbook. (4) Evidence: automated scanning plus manual testing in the requirement; testing results and WCAG compliance in procurement; the playbook does not prescribe a test method. (5) Object evaluated: a software product, a document, or a service delivered to users.

Why this is not a simple contradiction. The statements can be compatible if they apply to different objects. The software requirement does not govern every government document, and the document guidance does not set the software conformance threshold. The apparent conflict is therefore partly a scope difference. But the published instruments still do not give a buyer one baseline: the same service can include software that is only RECOMMENDED to meet WCAG 2.1 AA, documents that must meet WCAG 2.2 AA, and procurement checks that do not define a conformance scope. That inconsistency is the finding, not the mere difference in wording.

OLN recommendation, clearly labelled. GovStack should establish WCAG 2.2 AA as a mandatory requirement for applicable web interfaces and content, with a defined conformance scope, versioned requirements, testable acceptance criteria and appropriate evidence. Content-authoring building blocks and platforms that produce digital content should apply ATAG 2.0 principles. Environmental sustainability should draw on the W3C Web Sustainability Guidelines. Level AAA criteria should be pursued where practical, but not claimed wholesale. This is an OLN recommendation for GovStack to consider; it is not a GovStack requirement and has not been accepted by GovStack.

What this record does not establish. It does not establish that GovStack has completed an internal migration, that any particular product fails accessibility, that WCAG 2.2 is legally required in every jurisdiction, or that a document-level requirement automatically applies to software. It does not provide legal advice. No building-block specification was searched for a stricter accessibility requirement.

## Claims

### The 1.0.0 GovStack cross-cutting requirements contain no WCAG or accessibility requirement.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Requirement \#3 in the 2.x quality cross-functional requirements classifies WCAG 2.1 AA as RECOMMENDED for user-facing applications.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The Implementation Playbook's accessibility guidance says government documents must fulfil WCAG 2.2 AA requirements.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The procurement evaluation guidance asks buyers to verify accessibility testing results and WCAG compliance.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The software requirement cites WCAG 2.1 AA while the playbook cites WCAG 2.2 AA; WCAG 2.2 builds on 2.1 and 2.0, with 4.1.1 Parsing removed.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The software requirement, the document guidance and the procurement guidance address different objects, scopes, obligations and evidence.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's published instruments do not establish one accessibility baseline across software, documents and implemented public services.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Architecture 1.0.0: Cross-Cutting Requirements](<https://specs.govstack.global/architecture/1.0.0/architecture-and-nonfunctional-requirements/5-cross-cutting-requirements>)
  - The 1.0.0 cross-cutting requirements contain no WCAG or accessibility requirement.
  - Revision: 1.0.0; checked 2026-12-04
- [6.4 Quality](<https://specs.govstack.global/architecture/6-cross-functional-requirements/6.4-quality>)
  - Requirement \#3 sets WCAG 2.1 AA as RECOMMENDED, IMMUTABLE and OBSERVABLE; a compliant solution need not meet it.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Ensuring Inclusion and Accessibility When Designing E-Government Services](<https://specs.govstack.global/implementation-playbook/implementation/design-service/ensuring-inclusion-and-accessibility-when-designing-e-government-services>)
  - Says government documents must fulfil WCAG 2.2 AA, and cites the European Accessibility Act, the Web Accessibility Directive and EN 301 549.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [3\. Evaluate Software and Service Providers](<https://specs.govstack.global/implementation-playbook/implementation/procure-and-launch-services/procure-software-and-services/3.-evaluate-software-and-service-providers>)
  - Asks buyers to verify accessibility testing results and WCAG compliance, and lists accessibility under a provider quality criterion.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [Web Content Accessibility Guidelines (WCAG) 2.2](<https://www.w3.org/TR/WCAG22/>)
  - W3C Recommendation of 12 December 2024, a later version than the WCAG 2.1 that the requirement pins.
  - Revision: W3C Recommendation 2024-12-12; checked 2026-12-04
- [GovStack Principles](<https://govstack.global/about/govstack-principles>)
  - Includes 'Design for everyone', saying services should be inclusive, legible and readable and must not discriminate.
  - Revision: Checked 2026-12-04

## Related records

- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [govstack-evaluation-framework](<https://mgifford.github.io/oln/records/govstack-evaluation-framework/>)
- [govstack-accessibility-sustainability-question](<https://mgifford.github.io/oln/records/govstack-accessibility-sustainability-question/>)
- [wai-users](<https://mgifford.github.io/oln/records/wai-users/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)
- [procurement-open-practice](<https://mgifford.github.io/oln/records/procurement-open-practice/>)

## Next steps

Ask GovStack whether requirement \#3 will become REQUIRED and whether it will move to WCAG 2.2. Search the building-block specifications for stricter accessibility requirements. Map the WCAG 2.1 and 2.2 success criteria to identify what the version gap omits. Record the national statutory baseline separately. Publish the WCAG 2.2 AA recommendation and the ATAG/WSG suggestions as an OLN proposal for GovStack, not as a GovStack commitment.

## Cite this record

Mike Gifford. "Accessibility in GovStack: different WCAG versions, obligations and scopes across software requirements and document guidance." Mike Gifford \| Open Learning Network, 2026-12-11. https://mgifford.github.io/oln/records/govstack-accessibility-requirement-disagreement/

Stable identifier: `govstack-accessibility-requirement-disagreement`
