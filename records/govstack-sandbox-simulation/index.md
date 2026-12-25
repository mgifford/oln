# GovStack's sandbox and simulation: demonstration environments, not conformance evidence

- Record: `govstack-sandbox-simulation`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the simulation description, fetched the application shells and the specification testing requirements, and drafted the record; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 evidence-limit clarification; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-sandbox-simulation/>

## Summary

GovStack's use-case simulation is an interactive prototype built around a fictional government and an unconditional social cash transfer scenario; the page says the building blocks it shows are exemplary and contain no logic. The sandbox and simulation sites are client-side applications, and their content could not be read or verified from static pages. GovStack's specification template separately recommends a mock or example implementation so third parties can test clients, and requires a testing section that maps every REQUIRED requirement to a verification item, but the public pages read do not publish reproducible scenarios, fixtures or test results. The inability to retrieve a reproducible scenario is not evidence that no scenario exists; it is a limit on what this record can establish.

## Notes

What the simulation page says. The use-case simulation is described as a holistic learning experience about the GovStack approach and its building blocks through an exemplary use case. It offers interactive elements and feedback for each step and can be shared with colleagues to support decision-making. The page says the building blocks shown are only exemplary and contain no logic, and that detailed building-block information is available through the Digital Impact Exchange inside the simulation. The example is an unconditional social cash transfer based on a real use case but with a fictional government, and the page walks through steps beginning with eligibility.

What the sandbox and simulation sites are. Both are single-page applications. The sandbox returns an HTML shell titled 'GovStack Sandbox' with a script bundle and no static content. The simulation returns a shell titled 'Govstack Simulation - USCT' with a script bundle and no static content. This record therefore makes no claim about their internal behaviour, the scenarios they contain or whether the simulation logic matches any specification. The pages were reachable on 2026-12-04, but a static fetch cannot exercise them.

What the specification expects. The template's testing section asks for a conformance definition, a mapping from every REQUIRED requirement to at least one verification item, and coverage of RECOMMENDED requirements where possible. It asks for contract tests, negative tests, security checks, performance checks and observability checks, with fixtures, sample data and environment assumptions, and warns against non-deterministic tests and dependence on a single vendor toolchain. A quality requirement, marked RECOMMENDED, asks for a working mock or example implementation that demonstrates API endpoints with realistic payloads so evaluators can test client code without a full deployment.

Simulation is not conformance. A simulation can help a government understand how building blocks might interact, align stakeholders on a service journey, or prototype a user experience. It does not establish that independently developed components interoperate, that a software product satisfies a specification, or that a production deployment will behave the same way. Those are different objects of evaluation, as set out in govstack-evaluation-framework.

What reproducible demonstration would need. A demonstration that could serve as evidence would need a named scenario and version, seeded or synthetic data with a stated provenance, the specification version and building-block versions exercised, the expected outputs or pass conditions, the environment and configuration, the logs or traces produced, and a way to re-run the same steps. The pages read do not publish this package. That is a gap in public evidence, not proof that no internal test environment exists.

OLN's reading. The simulation is best treated as a learning and communication tool. The sandbox is best treated as a place to explore, not a place to certify. A government that wants evidence of interoperability should ask for a versioned test scenario, the environment, the results and the logs, and should repeat the test in its own environment before relying on it in a contract.

## Claims

### GovStack's simulation uses an unconditional social cash transfer scenario based on a real use case but set in a fictional government.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The simulation page says the building blocks it shows are exemplary and contain no logic.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The sandbox and simulation sites served client-side application shells with no static page content when read on 2026-12-04.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack recommends, but does not require, a mock or example implementation for third-party compliance testing.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The specification template requires every REQUIRED requirement to map to at least one verification item.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Experience a Use Case Simulation](<https://govstack.global/our-offerings/govspecs/simulation/>)
  - Describes the simulation as a learning experience with interactive steps, an unconditional social cash transfer scenario and a fictional government, and says the building blocks shown are exemplary and contain no logic.
  - Revision: Checked 2026-12-04
- [GovStack Sandbox](<https://sandbox.govstack.global/>)
  - A client-side application shell with the title GovStack Sandbox and no static page content.
  - Revision: Checked 2026-12-04
- [Govstack Simulation - USCT](<https://simulation.govstack.global/>)
  - A client-side application shell with the title Govstack Simulation - USCT and no static page content.
  - Revision: Checked 2026-12-04
- [5.4 Specification Template: Testing](<https://specs.govstack.global/architecture/5-specification-framework/5.4-specification-template>)
  - Requires a conformance definition, a mapping from every REQUIRED requirement to at least one verification item, and deterministic tests with fixtures and environment assumptions.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [6.4 Quality](<https://specs.govstack.global/architecture/6-cross-functional-requirements/6.4-quality>)
  - Includes a RECOMMENDED requirement for a compliance-test mock or example implementation that demonstrates API endpoints with realistic payloads.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Our Offerings](<https://govstack.global/offerings/>)
  - Lists the Demonstration Environment with a Sandbox and a Use Case Simulation under GovTest.
  - Revision: Checked 2026-12-04

## Related records

- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-evaluation-framework](<https://mgifford.github.io/oln/records/govstack-evaluation-framework/>)
- [govstack-shared-testing-infrastructure-question](<https://mgifford.github.io/oln/records/govstack-shared-testing-infrastructure-question/>)
- [govstack-interchangeability-question](<https://mgifford.github.io/oln/records/govstack-interchangeability-question/>)
- [govstack-compliance-evidence-question](<https://mgifford.github.io/oln/records/govstack-compliance-evidence-question/>)

## Next steps

Run the simulation and sandbox, record the version and date, and ask GovStack for the scenario source, fixtures and expected outputs. Compare the simulation's building-block interactions with the published API contracts.

## Cite this record

Mike Gifford. "GovStack's sandbox and simulation: demonstration environments, not conformance evidence." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-sandbox-simulation/

Stable identifier: `govstack-sandbox-simulation`
