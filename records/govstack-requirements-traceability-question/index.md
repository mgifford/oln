# Can a procurement requirement be traced to a versioned GovStack requirement identifier, and back?

- Record: `govstack-requirements-traceability-question`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public sources, drafted the question record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-requirements-traceability-question/>

## Summary

GovStack publishes stable requirement identifiers and versions specifications as whole documents, so a procurement requirement could in principle cite a versioned identifier. The pages read do not show a machine-readable requirement registry, an identifier resolver, or a published Software Requirements Specification that preserves the identifiers end to end. This question asks what would be needed to trace a contract clause to a requirement and back.

## Notes

What exists. A specification is named and versioned, and a requirement has an identifier such as \`govstack-bb-wallet-fr\#req-7\`; a versioned citation adds the specification version. The 2.x requirements model says a requirement number is never reused and a deprecated requirement keeps its number. The specification-use page says a Software Requirements Specification can be adapted from GovSpecs and used as a procurement annex.

What is missing. No public registry was found that lists requirements with their classifiers, versions and test mappings in a machine-readable form. The published docs use dash-form identifiers; the draft framework uses a colon form. No published SRS was found that shows how a national requirement was mapped to a GovStack requirement and preserved through evaluation and acceptance.

Why it matters. Traceability is what lets a government check a bidder response against a requirement, decide whether a change order affects conformance, audit a past award, and know whether a new specification version changes an obligation. Without it, a contract clause and a specification requirement can drift apart.

What evidence would answer it. A published SRS with identifiers and versions; a resolver or registry; a documented mapping from national requirements to GovStack requirements; a change-control example showing a specification update flowing into a contract; and an audit example that traced an acceptance decision back to a numbered requirement. The answer may be that this is technically possible but not yet practised.

## Sources and positions

- [Specification Model](<https://specs.govstack.global/architecture/5-specification-framework/5.2-specification-model>)
  - Gives the naming schema for specifications, versions and requirement identifiers, with examples.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Requirements Model](<https://specs.govstack.global/architecture/5-specification-framework/5.3-requirements-model>)
  - Defines unique requirement identifiers and says numbers are never reused.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Specification Framework: Requirements](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/chapters/requirements.md>)
  - Uses the colon-form identifier and says a requirement number is permanent and never renumbered.
  - Revision: development branch; checked 2026-12-04
- [1\. Adapt GovSpecs to Local Needs](<https://specs.govstack.global/implementation-playbook/implementation/procure-and-launch-services/procure-software-and-services/1.-adapt-govspecs-to-local-needs>)
  - Says the adapted requirements become a Software Requirements Specification used as a procurement annex.
  - Revision: Playbook 1.0.2; checked 2026-12-04

## Related records

- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [govstack-procurement](<https://mgifford.github.io/oln/records/govstack-procurement/>)
- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-working-groups](<https://mgifford.github.io/oln/records/govstack-working-groups/>)
- [procurement-ditap](<https://mgifford.github.io/oln/records/procurement-ditap/>)

## Next steps

Look for a published SRS or tender using GovStack requirements. Ask GovStack whether a requirement registry or resolver exists, and which identifier form is canonical. Test a trace from one national requirement to a numbered GovStack requirement and back.

## Cite this record

Mike Gifford. "Can a procurement requirement be traced to a versioned GovStack requirement identifier, and back." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-requirements-traceability-question/

Stable identifier: `govstack-requirements-traceability-question`
