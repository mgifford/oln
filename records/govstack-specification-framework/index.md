# The GovStack requirement model: identifiers, classifiers, versioning and what it borrows from other standards

- Record: `govstack-specification-framework`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited specification and standards pages, drafted the record and built the comparison; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 obligation/lifecycle clarification; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-specification-framework/>

## Summary

GovStack's 2.x requirement model gives each requirement a stable identifier, a level (REQUIRED or RECOMMENDED), an observability classifier (OBSERVABLE or AUDITABLE) and a mutability classifier (IMMUTABLE, EXTENSIBLE, REPLACEABLE or INAPPLICABLE), with defaults for each. Versioning applies to the specification as a whole, not to individual requirements. A draft proposal would guarantee that the set of REQUIRED obligations does not change within a major version, but that guarantee is not yet decided. The model borrows explicitly from FHIR profiling and XBRL extensions, and it differs from FHIR, openEHR, WCAG, ACT and OpenACR in what is versioned and what counts as evidence. DRAFT and DEPRECATED are lifecycle statuses, not additional obligation levels: they should be kept separate from REQUIRED and RECOMMENDED when reading a requirement or a conformance claim.

## Notes

Identifiers. A specification is named \`govstack-\[document-type\]-\[name\]\`, where the document type for a building block is \`bb\`, giving names such as \`govstack-bb-wallet\`. Requirement identifiers add the requirement type and number: \`govstack-bb-wallet-fr\#req-7\` for a functional requirement numbered 7, or \`govstack-bb-wallet-cfr\#req-2\` for a building-block cross-functional requirement. A versioned citation adds the specification version: \`govstack-bb-example-fr-2.3.0\#req-7\`. Numbers are never reused; a requirement that no longer applies is deprecated and keeps its number. The published documentation uses dash-separated identifiers, while the draft framework chapter uses a colon form such as \`govstack:spec:bb:example\#req-7\`. The two forms are not shown as equivalent on either page, which matters if a procurement document quotes a requirement identifier verbatim.

Classifiers. The published requirements model gives each requirement exactly one of four level keywords: REQUIRED, RECOMMENDED, DRAFT or DEPRECATED. It adds an observability classifier (OBSERVABLE or AUDITABLE) and a mutability classifier (IMMUTABLE, EXTENSIBLE, REPLACEABLE or INAPPLICABLE). A requirement with no classifier takes RECOMMENDED, AUDITABLE and REPLACEABLE by default. OBSERVABLE requirements should be automatically testable, manually testable with a reproducible procedure, or operationally observable; AUDITABLE requirements require inspection of documentation, source, configuration, access policy or an audit report, and should list the evidence artefacts the implementer must produce.

What the mutability classes mean. IMMUTABLE requirements are frozen: later versions may clarify wording but not intent, scope, inputs or outputs. EXTENSIBLE requirements may be tightened or elaborated by an extending specification without changing the base text, and the overlay must still pass the base behaviour. REPLACEABLE requirements may be met differently provided the external contract stays the same. INAPPLICABLE is used only in an extending specification to switch off an inherited extensible or replaceable requirement, with a recorded reason. A specification that extends another declares it in the header, for example \`govstack-bb-wallet-europe extends govstack-bb-wallet\`, and can list reclassifications such as RECOMMENDED to REQUIRED or REQUIRED to INAPPLICABLE.

Versioning. The specification is the unit of versioning. Semantic versioning has three parts: a major increment for a change that can break an existing integration, a minor increment for backward-compatible capability, and a patch for corrections that do not change behaviour. Requirements themselves are not individually versioned; changing one requires a new version of the specification. Older specifications used a YYQN scheme, and the 2.0 model says 25Q2 is expected to be the last YYQN version. A proposal in the framework repository would make the promise explicit: within a major version the set of REQUIRED obligations would not change, so a buyer could require conformance to a major version and know what is being asked. The proposal lists eight open questions, including whether relaxing a REQUIRED obligation should be a major change and whether requirements may be published as DRAFT inside a release.

Status versus level. The published docs fold obligation and lifecycle into one keyword list (REQUIRED, RECOMMENDED, DRAFT, DEPRECATED). The draft framework separates them: \`status\` is DRAFT, CANDIDATE, ACCEPTED, WITHDRAWN, PUBLISHED or DEPRECATED, and \`level\` is REQUIRED or RECOMMENDED. ARCH-ADR-5, marked proposed, argues that the single list cannot express a draft of a required rule, loses the obligation of a deprecated rule, and burns an identifier on every abandoned proposal. Until that decision is made, a reader should not assume the split is in force.

Testing and evidence. The specification template requires a testing section that maps every REQUIRED requirement to at least one verification item, and recommends coverage of RECOMMENDED requirements where possible. It asks for contract tests, negative tests, security checks, performance checks and observability checks, with fixtures, sample data and environment assumptions. A quality requirement recommends a working mock or example implementation so third parties can test clients without a full deployment. These are template expectations; the pages read do not show a public register of test results per requirement.

Comparison with other structured-requirement ecosystems. These frameworks address different problems and are not interchangeable.

\- HL7 FHIR profiles resources and implementation guides, uses canonical URLs to identify conformance artefacts, and is validated with tooling against a named FHIR release. GovStack requirement identifiers serve a similar citation purpose but are tied to a specification document and a requirement number, not to a resource profile.
\- openEHR separates a stable reference model from clinical archetypes and templates, so domain semantics live in models created by clinicians rather than in software. Its archetype technology is a formal specification (AM Release 2.3.0, status STABLE) and the archetype formalism is adopted by ISO 13606-2:2019. GovStack's extension model is closer to FHIR profiling than to openEHR's clinical modelling.
\- WCAG 2.2 states success criteria at levels A, AA and AAA, and conformance is assessed for pages, complete processes and sets of pages. It does not define API contracts or software requirements.
\- ACT defines a format for writing accessibility test rules, with applicability, expectations and a test procedure. It is a way to make a WCAG check reproducible, not a conformance standard on its own.
\- OpenACR is a machine-readable accessibility conformance report format built on VPAT, released as YAML with an editor and HTML output. It records a vendor's claims and supporting remarks; it does not define the requirements being claimed against.
\- WHO SMART Guidelines organise guidance into Digital Adaptation Kits (L2) and FHIR Implementation Guides (L3), so a recommendation can be traced from narrative guidance to computable content.

What the comparison shows. GovStack is unusual in attaching obligation, observability and mutability classifiers directly to numbered requirements, and in making the specification rather than the requirement the versioned object. FHIR and openEHR version conformance artefacts and clinical models; WCAG and ACT version criteria and test rules; OpenACR versions a report format. A government that wants traceability across these systems needs a mapping layer, not an assumption that one identifier scheme can stand in for another.

What machine-readable identifiers could enable, and what is missing. Stable identifiers could support procurement traceability, automated evaluation, reproducible evidence, version-aware assessment, regression testing and AI-assisted analysis. The pages read do not expose a single machine-readable registry of requirements with their classifiers and test mappings; requirements are published as documentation pages, with API definitions in repositories. That absence is a gap for automated traceability, not proof that no internal registry exists.

Obligation and lifecycle are different axes. REQUIRED and RECOMMENDED describe whether a requirement is obligatory. DRAFT and DEPRECATED describe the publication lifecycle: a DRAFT requirement has no failing test yet, and a DEPRECATED requirement is retired but keeps its number. A DRAFT is not a weak REQUIRED requirement, and a DEPRECATED requirement is not automatically satisfied. Published specification versions and the proposed GovSpecs 2.0 changes are also different objects; do not describe a proposal as a current rule.

## Claims

### GovStack requirement identifiers combine a document type, a specification name, a requirement type and a number, and a versioned citation adds the specification version.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### A GovStack requirement without an explicit classifier defaults to RECOMMENDED, AUDITABLE and REPLACEABLE.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack versions the whole specification with semantic versioning and does not version individual requirements.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's specification model says its extension approach somewhat mirrors HL7 FHIR profiling and XBRL extension taxonomies.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The specification template requires every REQUIRED requirement to map to at least one verification item.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The published requirements model uses dash-form identifiers such as govstack-bb-wallet-fr\#req-7, while the draft framework chapter uses a colon form such as govstack:spec:bb:example\#req-7.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The guarantee that the set of REQUIRED obligations stays fixed within a major version is a proposal with open questions, not a decided rule.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [5.2 Specification Model](<https://specs.govstack.global/architecture/5-specification-framework/5.2-specification-model>)
  - Defines the naming scheme, semantic versioning, extension headers and reclassification lists; says the extension approach somewhat mirrors HL7 FHIR profiling and XBRL extension taxonomies.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [5.3 Requirements Model](<https://specs.govstack.global/architecture/5-specification-framework/5.3-requirements-model>)
  - Defines unique requirement identifiers, key-functionality links, level classifiers (REQUIRED, RECOMMENDED, DRAFT, DEPRECATED), observability classifiers and mutability classifiers, with defaults.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [5.4 Specification Template](<https://specs.govstack.global/architecture/5-specification-framework/5.4-specification-template>)
  - Recommends the document structure and says the testing section must map every REQUIRED requirement to at least one verification item, with no dependence on a single vendor toolchain.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [5.5 Specification Use](<https://specs.govstack.global/architecture/5-specification-framework/5.5-specification-use>)
  - Describes use by governments, donors, suppliers and architects, including native compliance, updated software and adapters, and the 100% REQUIRED rule for GovMarket.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Specification Framework: Requirements](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/chapters/requirements.md>)
  - Draft chapter defining requirement lifecycle statuses, the colon-form requirement identifier, and the rule that numbers are never reused or renumbered.
  - Revision: development branch; checked 2026-12-04
- [Specification Framework: Versioning and Change Documentation](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/chapters/versioning_and_change_documentation.md>)
  - Proposal for semantic versioning of whole specifications, two-sided compatibility, classifier-to-release rules and changelog practice; lists eight open questions for the Architecture Working Group.
  - Revision: development branch; status proposal; checked 2026-12-04
- [ARCH-ADR-5: Separate a requirement's obligation level from its lifecycle status](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/ADR/ARCH-ADR-5.md>)
  - Proposed decision record arguing that level and status are independent dimensions and that the current single enumeration cannot record a draft of a required rule.
  - Revision: development branch; status proposed; checked 2026-12-04
- [HL7 FHIR R4: Profiling](<https://hl7.org/fhir/R4/profiling.html>)
  - Describes profiles, extensions and implementation guides as the mechanism for constraining FHIR resources and declaring conformance.
  - Revision: FHIR 4.0.1; checked 2026-12-04
- [openEHR Archetype Technology Overview](<https://specifications.openehr.org/releases/AM/latest/Overview.html>)
  - Describes the archetype formalism, identification, specialisation and templates; AM Release 2.3.0, status STABLE.
  - Revision: AM Release 2.3.0; checked 2026-12-04
- [Web Content Accessibility Guidelines (WCAG) 2.2](<https://www.w3.org/TR/WCAG22/>)
  - W3C Recommendation of 12 December 2024; success criteria at levels A, AA and AAA, with conformance defined for pages and processes.
  - Revision: W3C Recommendation 2024-12-12; checked 2026-12-04
- [Accessibility Conformance Testing (ACT) Overview](<https://www.w3.org/WAI/standards-guidelines/act/>)
  - Describes the ACT Rules Format, a W3C Recommendation that defines how to write test rules with applicability and expectations; the overview says ACT Rules Format 1.1 was published in February 2026.
  - Revision: Checked 2026-12-04
- [OpenACR](<https://raw.githubusercontent.com/GSA/openacr/main/README.md>)
  - A machine-readable accessibility conformance report format built on VPAT, written in YAML with an editor and HTML output, released under a public domain licence by default.
  - Revision: main branch; checked 2026-12-04
- [WHO SMART Guidelines](<https://smart.who.int/>)
  - Lists published SMART Guidelines with Digital Adaptation Kits (L2) and FHIR Implementation Guides (L3); last updated November 2025.
  - Revision: Page last updated 2025-11; checked 2026-12-04

## Related records

- [govstack-working-groups](<https://mgifford.github.io/oln/records/govstack-working-groups/>)
- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-procurement](<https://mgifford.github.io/oln/records/govstack-procurement/>)
- [govstack-requirements-traceability-question](<https://mgifford.github.io/oln/records/govstack-requirements-traceability-question/>)
- [govstack-adapter-conformance-question](<https://mgifford.github.io/oln/records/govstack-adapter-conformance-question/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [openehr-data-sovereignty-fit](<https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>)

## Next steps

Ask GovStack which identifier form is canonical and whether a resolver or registry exists. Test whether a published building-block specification actually maps every REQUIRED requirement to a test. Read the full versioning proposal and the outcome of ARCH-ADR-5 before relying on the major-version guarantee in a contract. Add typed relations from ADR 0020 to \`govstack-specification-governance\` and \`govstack-building-blocks\`; use proposed status for the substantive links.

## Cite this record

Mike Gifford. "The GovStack requirement model: identifiers, classifiers, versioning and what it borrows from other standards." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-specification-framework/

Stable identifier: `govstack-specification-framework`
