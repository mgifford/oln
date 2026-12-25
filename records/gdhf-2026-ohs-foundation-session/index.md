# GDHF 2026: 'Introducing the Open Health Stack Software Foundation: Shaping the Future of Standards-Based Global Digital Health Innovation Together'

- Record: `gdhf-2026-ohs-foundation-session`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: Claude Code (Claude): read the slides from the maintainer's photographs and the forum's agenda entry and drafted the record; the drafting model is made by Anthropic, a named backer of the foundation; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/gdhf-2026-ohs-foundation-session/>

## Summary

A sponsored breakout on 4 December 2026 introducing the Open Health Stack Software Foundation, announced by the Linux Foundation in July 2026 with Google, Anthropic, Endless Health and WHO (as observer). The slides set out three Apache 2.0 pillars: Kotlin Multiplatform FHIR libraries, the OHS Player reference stack, and AI Commons, whose gHBench benchmark is led by PATH, MLCommons and CHAI. They also showed membership tiers from $100k a year to no cost, and a road to official launch at the World Health Assembly in May 2027. None of the slides mentioned accessibility.

## Notes

Recorded on 4 December 2026 from the maintainer's photographs of 22 slides shown in session s220, a sponsored breakout from 8:30 in World Ballroom A. Slide text read from photographs is a draft and should be checked against the published deck if one appears. The photographs show identifiable people and are not attached.

Who presented. The agenda lists the panel as Rubayat Khan (Endless Health), Garrett Mehl (WHO), Adele Waugaman (Gates Foundation), Steven Wanyee (IntelliSOFT) and Fred Hersch (Google), with Smisha Agarwal (Johns Hopkins) facilitating. Jing Tang, Matt Berg, Roy Munge and Fikri Milano also presented. The slides name Fred Hersch for the introduction and the pillar leads: Fikri Milano and Jing Tang (FHIR Foundations), Matt Berg and Roy Munge (OHS Player), and Amarynth Sichel and Shubs Upadhyay (AI Commons and the AI Eval Working Group). The panel slide listed five people, without Steven Wanyee.

From Google's project to a foundation. A launch slide dated 9 July 2026 quoted the Linux Foundation's announcement of its intent to launch the Open Health Stack Software Foundation. It named Google, Anthropic, Endless Health and WHO (as observer), with advisory support from the World Bank Group and UNICEF, more than 20 organisations, and a $3M Google.org grant. Under 'why the Linux Foundation' it listed: vendor neutral, 'no single company owns the roadmap'; proven governance with an open charter; and technical community first. A context slide framed the shift as moving from vertical custom solutions to reusable building blocks, from dependence on external vendors to local developer ownership, and from bespoke integrations to FHIR. It claimed 20+ technical partners, deployments in four geographies covering 60M+ lives, and 300+ people at the first Open Digital Health Summit in Nairobi. It quoted Steven Wanyee: IntelliSOFT has reduced direct development costs and time to shipping 'by up to 50%' using Open Health Stack.

What it builds. Three pillars, 'open by default under Apache 2.0': FHIR for health data, and MCP and Skills for AI. FHIR Foundations: Kotlin Multiplatform FHIR libraries and SDKs, an Info Gateway, and FHIR Data Pipes for SQL-on-FHIR analytics. OHS Player: a config-driven reference stack, 'not a turnkey product'. A declarative FHIR implementation guide generates the client interface for Android, iOS, desktop and web. It comes with a web admin portal, a gateway with Keycloak sign-in and organisation-scoped access checks, and an unforked FHIR R4 store (HAPI FHIR or Medplum). FHIR Data Pipes feed PostgreSQL and Apache Superset, and the whole stack is packaged with Docker Compose. AI Commons: model-agnostic evaluations and guardrails, the gHBench shared evaluation infrastructure, and open MCP and agent tooling. Cross-cutting work is OHS Labs (experiments, including 'the FHIR tax is shrinking' with AI coding agents) and capacity building through workshops, bootcamps, code-labs, playbooks and certifications. The charter boundary: the foundation sustains Apache 2.0 building blocks, and the ecosystem builds end-user apps.

Why Kotlin Multiplatform. One tested codebase for FHIR models, FHIRPath, SQLite and sync across Android, iOS, desktop and web. As coding agents build fast, one core prevents drift between platforms. It compiles to native libraries for the JVM, Swift and Wasm/JS without tying teams to a user interface. The slide said Flutter excels as a user interface framework, but Kotlin fits the mandate to ship reusable libraries. A building-blocks slide said components can be adopted alongside an existing FHIR server and OpenHIE stack, including demos connecting OHS to DHIS2 through OpenFn.

Deployments named: KuApps in Indonesia, Data.Fi in sub-Saharan Africa, and NPHISS in Kenya, whose screen showed notifiable diseases, mass immunization and case management. Other partners named: Ona, Living Goods, ICRC, Medtronic Labs, UoW DIGI, Kushi Baby and IPRD.

AI Commons. The slide said AI Commons for Global Health is co-convened by CHAI, The Agency Fund, Endless Network and OHS-SF, in partnership with WHO. It has four working groups: Data, AI Eval, CDSS Architecture and Procurement. gHBench is described as an independent benchmark led by PATH, MLCommons and CHAI with OHS-SF and WHO, grounded in 800+ community health worker transcripts, with a prototype evaluation pipeline due in Q1 2027. The AI Eval Working Group meets fortnightly; its phase 1 began on 26 October 2026, with a white paper in January 2027. The four-phase AI lifecycle slide (defining good, model selection, application development and staging, monitoring) matches the day-two AI Commons session (gdhf-2026-ai-commons-day-two).

Governance and membership. A board capped at 16 seats, with grants counted on par with Premier membership, and WHO as observer. An External Advisory Council for multilaterals, international NGOs, standards bodies and ministries of health. Maintainer-led code with project technical steering committees and open working groups. Tiers: Premier at $100k a year (or a three-year or $300k+ grant) to shape the charter, budget and strategic direction with founding-member status. General at $5k to $60k a year, by headcount, with an NGO rate. Associate at no cost for ministries, NGOs and academics, with two board-invited seats. Implementer at no cost for pre-revenue organisations with fewer than 10 people, with a shared board observer seat. The 'founding window' invites organisations to join before the World Health Assembly in May 2027 to shape the charter and 2027 budget. The 2027 plans are community calls and meet-ups, a founding member cohort, and regional workshops, code-labs, health AI playbooks and certifications through the Linux Foundation, leading to an official launch at WHA 2027.

Editorial reading, not a source claim. The building blocks are open; the governance is weighted by money. Code is Apache 2.0 and free to build on. But a $100k Premier membership, or a grant of comparable size, buys a say in the charter, budget and strategy, and the founding window closes before most ministries could budget for it. Ministries, NGOs and academics can join at no cost but get two board seats by invitation, not election. 'No single company owns the roadmap' is a claim to test once the charter is published: Google gave the $3M grant, holds a named board seat (see health-open-health-stack), and presented the session.

Editorial reading, not a source claim. OHS Player's declarative interface is where accessibility will be won or lost at scale. If one FHIR implementation guide generates the screens for every deployment, accessibility built into the generator reaches every app, and so does every barrier. None of the 22 slides mentions accessibility, disability, screen readers or WCAG. The code, read on 4 December 2026 and described in ohs-foundation-repositories, makes this more specific. player-client turns configuration into the data for each screen, but the drawing is done by renderers that each app writes. The reference app's renderers are what adopters will copy, so the most useful single question is whether those renderers are tested with TalkBack and VoiceOver.

Editorial reading, not a source claim. This session shows the bridge in health-standards-map in practice. A person-level FHIR stack (client app, gateway, FHIR store) feeds Data Pipes, a SQL warehouse and population dashboards, and connects to DHIS2 through OpenFn. Kenya's NPHISS app starts from programmes: notifiable diseases, mass immunization and case management.

The '~$0.50' figure on the Labs slide comes from the OHS agent experiment: with the OHS libraries and agent skills, AI coding agents built a fully working antenatal care app for about 50 cents more on average than a custom app that scored 4 of 10 (see ohs-foundation-repositories).

Disclosure. Anthropic, which makes the model that drafted this record, is named on the launch slide and in the session description as a backer of the foundation. The editorial readings above were drafted with that in mind and should be reviewed by the maintainer.

## Claims

### The session's panel was Rubayat Khan, Garrett Mehl, Adele Waugaman, Steven Wanyee and Fred Hersch, facilitated by Smisha Agarwal.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The forum describes the July 2026 intention-to-launch announcement as backed by Google, WHO, Anthropic and Endless Health, with over 20 partners.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The foundation says it maintains shared open-source building blocks, while developers and implementers build end-user applications.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Global Digital Health Forum 2026: agenda data](<https://www.gdhf.digital/js/agenda-2026.js>)
  - Session s220, 4 December 2026, 8:30 to 9:30, a sponsored, hybrid-livestreamed breakout. The description names Google, WHO, Anthropic and Endless Health as backers of the July 2026 announcement, HL7 FHIR, MCP and Skills as its standards, the boundary between building blocks and end-user apps, zero-fee Associate tiers and LMIC implementer pathways, and the panel.
  - Revision: Checked 2026-12-04

## Related records

- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [open-health-models](<https://mgifford.github.io/oln/records/open-health-models/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [gdhf-2026-open-models-panel](<https://mgifford.github.io/oln/records/gdhf-2026-open-models-panel/>)
- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [ohs-foundation-repositories](<https://mgifford.github.io/oln/records/ohs-foundation-repositories/>)

## Next steps

Find the published deck and check the slide text against it. Read the charter when it is published, especially board composition and how grants count as membership. Ask whether OHS Player's generated interface is tested with screen readers and against WCAG, and whether accessibility can be a requirement in the implementation guides that drive it. Read the gHBench and AI Eval Working Group materials when published, and ask whether open models such as those in open-health-models will be evaluated. Verify the deployment and cost figures with KuApps, Data.Fi, NPHISS and IntelliSOFT.

## Cite this record

Mike Gifford. "GDHF 2026: 'Introducing the Open Health Stack Software Foundation: Shaping the Future of Standards-Based Global Digital Health Innovation Together'." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/gdhf-2026-ohs-foundation-session/

Stable identifier: `gdhf-2026-ohs-foundation-session`
