# What evidence distinguishes an API-compatible adapter from a natively conforming implementation?

- Record: `govstack-adapter-conformance-question`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public sources, drafted the question record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-adapter-conformance-question/>

## Summary

GovStack allows an adapter to satisfy a specification contract when the underlying source cannot be changed, provided the adapter meets the cross-functional requirements, and calls the adapter a transitional measure. The pages read do not say whether a listing must disclose an adapter or how an assessor distinguishes adapter-mediated conformance from native conformance. This question asks what evidence would make the difference visible.

## Notes

What exists. The specification-use page describes the adapter path for software whose source cannot be modified because of vendor restrictions, contractual limitations or end-of-life status. The adapter translates URLs, payloads and data formats; the combination of original software and adapter is said to satisfy the contract; the adapter must comply with cross-functional requirements; and teams should plan for native compliance where feasible.

What is missing. A disclosure rule for listings and reports; a test that separates adapter behaviour from product behaviour; an assessment of the adapter's maintenance, performance and security burden; and a rule for what happens when the underlying product or the specification changes.

Why it matters. An adapter can make a legacy product appear conformant while leaving the government dependent on a thin translation layer that the supplier may not maintain. A procurement team needs to know whether it is buying native capability or a wrapper.

What evidence would answer it. A required disclosure field; an architecture review of the adapter; performance and failure-mode tests through the adapter; a maintenance plan for the adapter; and a published example where an adapter-based listing was distinguished from a native one.

## Sources and positions

- [5.5 Specification Use](<https://specs.govstack.global/architecture/5-specification-framework/5.5-specification-use>)
  - Describes the adapter path, the requirement that the adapter comply with cross-functional requirements, and the advice to treat it as transitional.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [5.3 Requirements Model](<https://specs.govstack.global/architecture/5-specification-framework/5.3-requirements-model>)
  - Defines the requirements an adapter and its host would be assessed against.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [How to Submit Software](<https://govstack.global/how-to-submit-software/>)
  - Describes the submission categories but does not mention adapter disclosure.
  - Revision: Checked 2026-12-04

## Related records

- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-interchangeability-question](<https://mgifford.github.io/oln/records/govstack-interchangeability-question/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-working-groups](<https://mgifford.github.io/oln/records/govstack-working-groups/>)
- [govstack-procurement](<https://mgifford.github.io/oln/records/govstack-procurement/>)

## Next steps

Ask GovStack whether any listing is adapter-based and whether the report discloses it. Draft a disclosure question for a procurement SRS. Test the adapter's failure behaviour when the underlying API changes.

## Cite this record

Mike Gifford. "What evidence distinguishes an API-compatible adapter from a natively conforming implementation." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-adapter-conformance-question/

Stable identifier: `govstack-adapter-conformance-question`
