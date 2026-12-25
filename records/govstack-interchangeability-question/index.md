# How independently interchangeable are two implementations of the same GovStack building block?

- Record: `govstack-interchangeability-question`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public sources, drafted the question record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-interchangeability-question/>

## Summary

Two implementations of the same building block can expose the same API and still differ in data model, edge-case behaviour, performance and migration path. GovStack's API contracts and core-and-extension model define a common interface but not a substitution test. This question asks what evidence would show that one implementation can replace another without losing data or essential capabilities.

## Notes

What exists. Building blocks expose REST APIs, the specification template requires OpenAPI definitions, and ARCH-ADR-7 organises a specification into a core and claimed extensions. The specification-use page says an adapter can satisfy the contract and that native compliance is preferred.

What is missing. A substitution test that moves real data and service behaviour from one implementation to another; a data-portability format and migration procedure; a definition of essential capabilities that must survive; and a published example of a government switching implementations.

Why it matters. Modular procurement and reducing supplier dependency depend on substitutability. If switching costs are prohibitive, the API contract provides the appearance of competition without the reality.

What evidence would answer it. A published migration with data, downtime and cost; a portability specification; an independent test that runs the same scenario against two implementations and compares outcomes; and a contract clause that requires export in a documented format. The answer may be that interchangeability is partial and capability-specific.

## Sources and positions

- [5.5 Specification Use](<https://specs.govstack.global/architecture/5-specification-framework/5.5-specification-use>)
  - Says a building block specification is the contract and an adapter can satisfy it, while native compliance is preferred.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [5.2 Specification Model](<https://specs.govstack.global/architecture/5-specification-framework/5.2-specification-model>)
  - Describes extensions and reclassifications, which mean two implementations may conform to different modules.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [ARCH-ADR-7: Core and extensions](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/ADR/ARCH-ADR-7.md>)
  - Defines a core every conformant solution meets and extensions a solution may claim.
  - Revision: development branch; checked 2026-12-04
- [Building Blocks](<https://specs.govstack.global/technical-specifications/building-blocks>)
  - Says building blocks are independently deployable modules that expose REST APIs.
  - Revision: 26Q1.3; checked 2026-12-04

## Related records

- [govstack-dpi-architecture](<https://mgifford.github.io/oln/records/govstack-dpi-architecture/>)
- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-adapter-conformance-question](<https://mgifford.github.io/oln/records/govstack-adapter-conformance-question/>)
- [govstack-health-standards-division-question](<https://mgifford.github.io/oln/records/govstack-health-standards-division-question/>)
- [govstack-total-cost-question](<https://mgifford.github.io/oln/records/govstack-total-cost-question/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)

## Next steps

Ask for a published implementation switch. Define a minimal data-portability contract for one building block and test it against two implementations. Record what is lost when the adapter path is used.

## Cite this record

Mike Gifford. "How independently interchangeable are two implementations of the same GovStack building block." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-interchangeability-question/

Stable identifier: `govstack-interchangeability-question`
