# GovStack's modular DPI architecture: building blocks, interoperability layers and the limits of its scope

- Record: `govstack-dpi-architecture`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited architecture, building-block, principle and DPI pages, drafted the record and the horizontal-versus-clinical distinction; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Removed stale branch language during the 2026-12-08 A3 review; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-dpi-architecture/>

## Summary

GovStack defines building blocks as independently deployable software modules that expose REST APIs and can be composed into government services. Its architecture document sets out nine principles, an interoperability model with governance and legal as cross-cutting layers plus organisational, semantic, technical and infrastructure layers, and cross-functional requirements that every building block inherits. GovStack says it is not an interoperability framework, that open source is recommended rather than required, and that it does not supply physical connectivity, an inter-institutional payment platform or private-sector integration governance.

## Notes

Building blocks. The building-blocks page says building blocks are composable, interoperable software modules that can be deployed and combined in a standardised way, each working independently but doing more when combined. They are standards-based, preferably open source, designed for scale, and each exposes services as REST APIs consumed by other building blocks or applications. The list in the 26Q1.3 documentation includes Cloud Infrastructure, Consent, Digital Registries, E-Marketplace, E-Signature, Geographic Information System, Identity, Information Mediator, Messaging, Payments, Registration, Scheduler, Wallet and Workflow, alongside overarching architecture and cross-functional requirements.

Nine principles. Section 3 of the architecture sets out openness and neutrality; modular and flexible architecture; interoperability; sustainability and robustness; security and privacy; data ownership and portability; user-centred design; observability and maintainability; and policy as code. Several are directly relevant to procurement. Openness says specifications and published materials are open and that standards should focus on interfaces, not implementations. Sustainability and robustness says client-facing functionality should operate in low-resource environments with occasional power, low bandwidth and unreliable connectivity, and that technical debt should be actively managed. Data ownership and portability says data should be portable and reusable, avoiding silos. User-centred design names usability, accessibility and inclusiveness.

Open source is recommended, not required. The openness principle says GovStack specifications, guides and documentation are intended to be open source under Apache 2.0, and that software development is recommended to follow the Standard for Public Code. It then says open source is not required for GovStack-compliant software, but is highly recommended to avoid vendor lock-in. This is the clearest statement in the sources that conformance and licensing are separate tests.

Interoperability, and what GovStack is not. The interoperability chapter says GovStack and its specifications are not an interoperability framework, but complement one, notably in the non-governance and non-legal blocks. It recommends that governments implement the GovStack architecture specification as part of their own interoperability framework. The chapter's framing is that an interoperability framework has governance and legal as cross-cutting layers, and organisational, semantic, technical and infrastructure layers beneath them. It also gives the familiar scaling argument: fifty systems without common standards face up to 1,225 unique integration paths, while the same systems with a shared framework face fifty connections to common rules.

DPI: two definitions and a bounded scope. The playbook's DPI chapter distinguishes a narrow definition, built around digital identity, digital payment infrastructure and data exchange, from the wider G20 definition of shared digital systems that should be secure, interoperable and buildable on open standards to provide equitable access to public or private services at societal scale. GovStack's specifications describe DPI implementations that are owned or strictly regulated by the public sector and used by the public sector or shared with the private sector; they do not define components used exclusively by the private sector.

The limits are stated plainly. GovStack does not offer digital payment infrastructure in the narrow DPI sense: its Payments building block is a gateway between government services and existing banking or payment systems, not an inter-institutional payment platform. It does not address physical connectivity, mobile networks or hardware provisioning. It does not provide policy or governance for integrating private-sector actors, although its architecture anticipates technical interoperability with them. These limits are important when a government is deciding which part of a national DPI programme GovStack can actually specify.

Horizontal capabilities and sector-specific ones. From the building-block list and the DPI chapter, the horizontal capabilities GovStack addresses include identity, consent, registries, messaging, payments, workflow, information mediation, digital signatures and wallet. Healthcare-specific capabilities are not in the building-block list: clinical information models, terminology binding, longitudinal health records, clinical decision support, health-specific data exchange profiles and clinical governance belong to health standards and health architectures. GovStack's horizontal blocks can be part of a health system's foundation, but they do not substitute for the clinical layer. This distinction is developed in govstack-health-infrastructure.

OLN's reading. GovStack's architecture is best understood as a set of interface and quality contracts for reusable government capabilities, plus a method for adapting them. It is not a complete national architecture, not an interoperability framework, and not a statement that open source is mandatory. The most procurement-relevant parts are the cross-functional requirements, the modularity and portability principles, and the explicit statement of what GovStack does not cover.

## Claims

### GovStack building blocks are independently deployable modules that expose services as REST APIs and can be composed.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The architecture sets out nine principles, including openness, modularity, interoperability, data ownership and portability, and observability.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack says its specifications are not an interoperability framework but complement one, notably outside the governance and legal layers.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack says open source is not required for compliant software but is highly recommended to avoid vendor lock-in.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's DPI guidance excludes physical connectivity, an inter-institutional payment platform and private-sector integration governance from its scope.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Building Blocks](<https://specs.govstack.global/technical-specifications/building-blocks>)
  - Defines building blocks as composable software modules that expose REST APIs and lists the blocks in the 26Q1.3 release, from Cloud Infrastructure to Workflow.
  - Revision: 26Q1.3; checked 2026-12-04
- [GovStack Architecture 2.2.0](<https://specs.govstack.global/architecture>)
  - Sets out the five areas of the architecture, the nine principles and the claim that compliance is mandatory for GovStack projects and GovMarket solutions.
  - Revision: 2.2.0; checked 2026-12-04
- [3 Principles](<https://specs.govstack.global/architecture/3-principles>)
  - States the nine principles, including that open source is recommended but not required, that standards should focus on interfaces, and that client-facing services should work in low-resource environments.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [4 Interoperability Architecture](<https://specs.govstack.global/architecture/4-interoperability-architecture>)
  - Says GovStack and its specifications are not an interoperability framework but complement one in the non-governance and non-legal blocks, and describes governance, legal, organisational, semantic, technical and infrastructure layers.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Build a Digital Public Infrastructure (DPI)](<https://specs.govstack.global/implementation-playbook/strategy-and-management/build-a-digital-public-infrastructure-dpi>)
  - Gives narrow and wide DPI definitions, says GovStack describes DPI owned or regulated by the public sector or shared with the private sector, and lists what GovStack does not offer: payment infrastructure, physical infrastructure and private-sector integration governance.
  - Revision: Playbook 1.0.2; checked 2026-12-04
- [GovStack Principles](<https://govstack.global/about/govstack-principles>)
  - Lists the initiative's principles, including design with the user, use open standards and open source, reuse and improve, design for everyone, and build for sustainability.
  - Revision: Checked 2026-12-04

## Related records

- [govstack-lifecycle](<https://mgifford.github.io/oln/records/govstack-lifecycle/>)
- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [govstack-procurement](<https://mgifford.github.io/oln/records/govstack-procurement/>)
- [govstack-health-infrastructure](<https://mgifford.github.io/oln/records/govstack-health-infrastructure/>)
- [govstack-health-standards-division-question](<https://mgifford.github.io/oln/records/govstack-health-standards-division-question/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)

## Next steps

Read the Identity, Consent, Information Mediator and Payments building-block specifications to test whether the horizontal-capability list holds in detail. Ask GovStack how a national interoperability framework is expected to adopt the architecture, and find a published example. Relate this record to the upstream \`govstack-building-blocks\` map with a \`complements\` relation, and use the 81-repository inventory in \`reports/repositories/govstack.json\` when checking licences and maintenance.

## Cite this record

Mike Gifford. "GovStack's modular DPI architecture: building blocks, interoperability layers and the limits of its scope." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-dpi-architecture/

Stable identifier: `govstack-dpi-architecture`
