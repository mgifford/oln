# Open Health Stack: FHIR building blocks under a foundation

- Record: `health-open-health-stack`
- Type: project
- Review: human-reviewed
- Verification: partially-verified
- Learning views: domain, research
- Captured: 2026-12-02
- Updated: 2026-12-07
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record and checked the linked pages, registry entry and licence files
- AI assistance: Claude Code (Claude): compared the draft with the foundation, projects and members pages and added sources, claims and notes from them; the model's developer, Anthropic, is listed on the site as a premier member or strategic partner; later added the community page and the GDHF AI Evals handout
- AI assistance: Claude Code (Claude): staged this update from the Linux Foundation release, Google's blog post and the home page, which the maintainer supplied; the model's developer, Anthropic, is named among the foundation's supporters
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-open-health-stack/>

## Summary

Open Health Stack is a Linux Foundation-hosted foundation for FHIR-native health software, organised in three pillars: FHIR Foundations (Kotlin libraries, client SDKs and back-end services), OHS Player (a reference runtime and starter apps) and AI Commons. Its FHIR libraries are Apache-2.0 where checked, but the Digital Public Goods registration describes the Google-owned suite rather than the current foundation, its review expired in January 2026, and projects built on the stack are not covered.

## Notes

Open Health Stack describes itself as an independent, community-owned home for open-source building blocks, hosted by the Linux Foundation, and says it is recruiting founding members ahead of an official launch at the World Health Assembly in 2027. Its three pillars are FHIR Foundations, OHS Player and AI Commons. Premier members and strategic partners named on the site include Google, Anthropic, Endless Health and the World Health Organization.

The foundation page says the current Open Health Stack has moved from a Google-led project to an umbrella project at the Linux Foundation, which is consistent with the registry entry below still naming Google as owner. Its summary of the charter lists four commitments (open-source code, safe AI adoption, capacity building, standards collaboration) and one boundary: the foundation will not publish standalone, deployable end-user solutions. The same site describes OHS Player as a reference runtime that orchestrates the building blocks into a deployable solution, so where a reference runtime ends and an end-user product begins is not defined on the pages read. Governance is in four parts: a Governing Board, a Technical Advisory Council, project steering committees with open working groups, and an External Advisory Council with no fee. Google has a named voting seat on the Board alongside up to eight Premier and Qualified Grantor seats, and WHO is a non-voting observer. Membership runs from a $100,000-a-year Premier tier, through a sliding-scale General tier, to no-cost Associate and Implementer tiers; the site says contributing code and joining working groups never require membership. The charter and participation agreement are referred to but not linked, so this is the foundation's own summary, not the governing text.

The FHIR Foundations pillar is the most concrete. It publishes Kotlin FHIR (the data model) and Kotlin FHIRPath (expression evaluation); the Kotlin Multiplatform FHIR SDK with engine, data capture, workflow and knowledge libraries; the Android FHIR SDK, which the documentation marks as in maintenance; and back-end services for access control and analytics (Info Gateway and FHIR Data Pipes). The core libraries support FHIR R4, R4B and R5 as separate artifacts, while the SDKs support R4.

Licences have to be checked component by component, and by reading the licence file rather than the repository badge. The kotlin-fhir and fhir-gateway repositories both contain an Apache-2.0 LICENSE file, but GitHub's API reports fhir-gateway as NOASSERTION while reporting kotlin-fhir as Apache-2.0. The licence file is the better evidence. The four OHS Player repositories were not checked for licences, and the projects page links no repository for AI Commons. Open-source dependencies do not establish that a complete system built on them is open source.

AI Commons is the least concrete pillar. The projects page lists a verifiable-AI partnership with WHO and evals work as active and Health MCPs as proposed, and links a charter section and community pages rather than code. The community page says working groups are forming under AI Commons. At the Global Digital Health Forum on 2 December 2026, the foundation and 'AI Commons for Global Health' handed out a draft from an AI Evals working group, a four-phase evals lifecycle (defining 'good', model selection, pre-deployment testing, post-deployment monitoring) offered for critique; it is a photographed handout, not a published document, and is described in gdhf-2026-exhibit-leads. Two other handouts there point at the foundation: OpenSRP describes itself as built on Open Health Stack, and WHO's SMART Guidelines brochure names Open Health Stack as a consumer of its machine-readable content and describes its agentic agent skills as aligned with the foundation's ecosystem. Palladium's brochure describes an eCHIS reference platform 'built on Google's Open Health Stack', so the older Google framing is still in circulation alongside the foundation's.

The Digital Public Goods Alliance entry describes a suite owned by Google Health, with source hosted in the google organisation and no mention of the foundation or of OHS Player and AI Commons. Application 12111, DPG ID GID0090320, status DPG, was reviewed on 28 January 2025 with an expiry of 28 January 2026, and a refresher application was created on 29 November 2025. Its review having expired is a reason to re-check the entry rather than assume current registration. The entry also names deployments and partners: it says the Summit Institute for Development is working with Indonesia's Digital Transformation Office on FHIR-based solutions, and lists mPower in Bangladesh as a technical partner adopting OHS components. That connects two of the GDHF poster leads to this stack at component level, not to the posters' service claims.

The members page separates members from supporting organisations, which it says are not official Foundation members. Two GDHF 2026 poster organisations are on that supporters list: Jacaranda Health and SUMMIT Institute for Development. mPower, named in the registry entry as a technical partner, is not on the members page. A supporter listing is not evidence that a poster project uses OHS components.

The Global Digital Health Forum 2026 lead for this foundation is recorded, unverified, in gdhf-2026-poster-leads.

The announcements of 9 July 2026. The Linux Foundation announced its intent to launch the foundation, and a Google blog post the same day, by Fred Hersch and Shravya Shetty, says Google is transferring the Open Health Stack code and assets to it, with a $3 million Google.org grant. Both describe the same three pillars. The Linux Foundation calls AI Commons 'co-developed with the World Health Organization (WHO)'. More than 20 organisations expressed initial support, including Anthropic, CHAI, Endless Health, Microsoft, OpenMRS, PATH, The Agency Fund and WHO, with advisory support from the World Bank Group and UNICEF. Support is not membership: the members page separates the two. Both announcements describe a way for small firms and start-ups to take part in governance without fees, which the Linux Foundation calls the Implementer Program. Neither names a licence, links a charter or gives a launch date. The home page, read again on 3 December 2026, still points to an official launch at WHA 2027 and now marks all three pillars active.

The foundation's AI Commons pillar and the AI Commons for Global Health, launched the same day by CHAI, The Agency Fund and Endless Network, share a name and partners but are described separately. In the Linux Foundation release, CHAI says the foundation is 'directly in line with the AI Commons for Global Health initiative that CHAI is helping to steward'. A later AI Commons workshop deck says its evals working group is hosted in the foundation (see gdhf-2026-ai-commons-day-two). WHO's quote in the release cites SMART Guidelines and the WHO-ITU reference architecture for digital public infrastructure (see who-dpi-h-reference-architecture).

Editorial reading, not a source claim. UNICEF's quote in the release calls Open Health Stack 'a Digital Public Good', while the registry entry above describes the Google-owned suite and its review expired in January 2026. Whether the transferred project will be registered under the foundation is worth asking. The announcements speak of health equity, and UNICEF of systems that are 'more accessible' in the sense of reach. Neither mentions disability, WCAG or the accessibility of apps built on the stack, nor the energy cost of the AI pillar.

## Claims

### Open Health Stack is a Linux Foundation-hosted foundation with three pillars: FHIR Foundations, OHS Player and AI Commons.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://ohs.foundation/>): The foundation's site describes a Linux Foundation-hosted foundation with three pillars: FHIR Foundations, OHS Player and AI Commons.
  - Limitation: The project's own site; governance documents and membership terms were not read.

### The FHIR Foundations pillar publishes Kotlin FHIR libraries, Kotlin Multiplatform client SDKs, a maintenance-mode Android SDK, and back-end access-control and analytics services.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://docs.ohs.foundation/fhir-foundations/>): The pillar page lists Kotlin FHIR and Kotlin FHIRPath, the KMP and Android FHIR SDKs, Info Gateway and FHIR Data Pipes, and states R4, R4B and R5 support in the core libraries.
  - Limitation: Documentation describes intended support; it does not show that a deployment uses it.

### The Android FHIR SDK is in maintenance mode, and the Kotlin Multiplatform FHIR SDK is the documented successor for new projects.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://docs.ohs.foundation/fhir-foundations/>): The Android FHIR SDK is marked as in maintenance, with the Kotlin Multiplatform FHIR SDK named as the active successor for new projects.
  - Limitation: A documentation status, not a support commitment or release date.

### The Digital Public Goods Alliance lists Open Health Stack (application 12111, DPG ID GID0090320), reviewed on 28 January 2025 with an expiry of 28 January 2026 and a refresher created on 29 November 2025.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://app.digitalpublicgoods.net/a/12111>): The DPGA record for Open Health Stack gives application 12111, DPG ID GID0090320, status DPG, a review on 28 January 2025, an expiry of 28 January 2026 and a refresher application created on 29 November 2025.
  - Limitation: The entry describes the pre-foundation suite and names Google Health as owner; registration status and expiry should be re-checked each time they are cited.

### The kotlin-fhir and fhir-gateway repositories both carry an Apache-2.0 LICENSE file, although GitHub metadata reports fhir-gateway as NOASSERTION.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://raw.githubusercontent.com/ohs-foundation/fhir-gateway/main/LICENSE>): The fhir-gateway LICENSE file is Apache-2.0 even though GitHub reports the repository as NOASSERTION, so the licence file is better evidence than the repository badge.
  - Limitation: Only two repositories were read; OHS Player and AI Commons licences were not checked, and no legal reading was made.

### The foundation describes itself as a former Google-led project now under the Linux Foundation, with a Governing Board on which Google holds a named voting seat and WHO is a non-voting observer.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://ohs.foundation/foundation>): The foundation page states the move from a Google-led project, lists Governing Board seats including one for Google, and names WHO as a non-voting observer.
  - Limitation: The foundation's own summary; the charter and participation agreement it refers to were not found linked or read.

### AI Commons links no code repository; its Health MCPs initiative is marked proposed.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://ohs.foundation/projects>): The AI Commons section lists a WHO partnership, evals and benchmarks, and Health MCPs marked proposed, with links to the charter and community pages but no repository.
  - Limitation: A status label on a project page; it may change as the pillar develops, and the GitHub organisation was not searched for unlisted AI repositories.

### Jacaranda Health and SUMMIT Institute for Development are listed as supporting organisations, which the foundation says are not official members.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://ohs.foundation/members>): The supporting organisations section, described as not official Foundation members, includes Jacaranda Health and SUMMIT Institute for Development.
  - Limitation: Organisation names are logo alternative text; a listing says nothing about which components, if any, a supporter uses.

## Sources and positions

- [https://ohs.foundation/](<https://ohs.foundation/>)
  - The foundation describes itself as independent and hosted by the Linux Foundation, names its three pillars and members, and says it is recruiting founding members ahead of a launch at WHA 2027. On 3 December 2026 all three pillars were marked 'Active', grounded in HL7 FHIR, MCP and Skills.
  - Revision: Checked 2026-12-03
- [Open Health Stack Software Foundation: about the foundation](<https://ohs.foundation/foundation>)
  - Says Open Health Stack moved from a Google-led project to a Linux Foundation umbrella project, summarises four charter commitments and a boundary against publishing complete end-user products, and sets out a four-part governance structure in which Google holds a named voting Board seat and WHO is a non-voting observer.
  - Revision: Checked 2026-12-02
- [Open Health Stack Software Foundation: projects](<https://ohs.foundation/projects>)
  - Lists the repositories and status for each pillar: six FHIR Foundations components (one in maintenance), four OHS Player repositories marked active, and AI Commons initiatives with no linked repository, of which Health MCPs is marked proposed.
  - Revision: Checked 2026-12-02
- [Open Health Stack Software Foundation: members and supporters](<https://ohs.foundation/members>)
  - Lists premier members and strategic partners, general and associate members, supporting organisations described as not official members, World Bank advisory support, membership tiers and fees, and a founding window ahead of a launch at the World Health Assembly in May 2027.
  - Revision: Checked 2026-12-02
- [Open Health Stack Software Foundation: community](<https://ohs.foundation/community>)
  - Community calls, Discord, and working groups described as forming under the AI Commons pillar, with registration of interest.
  - Revision: Checked 2026-12-02
- [https://docs.ohs.foundation/fhir-foundations/](<https://docs.ohs.foundation/fhir-foundations/>)
  - The FHIR Foundations page, updated 27 November 2026, lists the core libraries, client SDKs and back-end services, marks the Android FHIR SDK as in maintenance, and states the supported FHIR versions.
  - Revision: Updated 2026-11-27; checked 2026-12-02
- [https://app.digitalpublicgoods.net/a/12111](<https://app.digitalpublicgoods.net/a/12111>)
  - DPGA application 12111 for Open Health Stack: DPG status, application and review dates, expiry, licence, owner, repositories, deployments and named partners.
  - Revision: Checked 2026-12-02
- [https://github.com/ohs-foundation/kotlin-fhir](<https://github.com/ohs-foundation/kotlin-fhir>)
  - Repository for the Kotlin FHIR data model; GitHub reports Apache-2.0.
  - Revision: Checked 2026-12-02
- [https://raw.githubusercontent.com/ohs-foundation/fhir-gateway/main/LICENSE](<https://raw.githubusercontent.com/ohs-foundation/fhir-gateway/main/LICENSE>)
  - The Apache-2.0 licence file in the FHIR gateway repository. GitHub's repository metadata reports no recognised licence for this repository.
  - Revision: Checked 2026-12-02
- [Linux Foundation Announces Intent to Launch Open Health Stack Software Foundation to Advance Open Source Digital Health Innovation](<https://www.linuxfoundation.org/press/linux-foundation-announces-intent-to-launch-open-health-stack-software-foundation-to-advance-open-source-digital-health-innovation>)
  - The Linux Foundation's announcement, on 9 July 2026, of its intent to launch the foundation as 'a vendor-neutral, community-led home' for open source tools used to build AI-enabled digital health solutions. Google will contribute the Open Health Stack project, 'including all code and assets', and Google.org a $3 million grant. The three pillars are core HL7 FHIR foundations, the OHS Player reference toolkit and AI Commons, 'co-developed with the World Health Organization (WHO)'. More than 20 organisations expressed initial support, among them Anthropic, CHAI, Endless Health, Microsoft, OpenMRS, PATH, The Agency Fund and WHO, with advisory support from the World Bank Group and UNICEF. An Implementer Program lets small businesses, local firms and pre-revenue start-ups join governance 'without financial barriers'. No licence, charter text or launch date is given.
  - Revision: published 2026-07-09; read 2026-12-03
- [Building the future of global health, together (Google blog)](<https://blog.google/innovation-and-ai/technology/health/open-health-stack-software-foundation/>)
  - Google's post of 9 July 2026, by Fred Hersch (Google Health) and Shravya Shetty (Google Research). Google Research launched Open Health Stack with WHO in 2023 and is transferring its code and assets to the Linux Foundation, with a $3 million Google.org grant. It names WHO, Anthropic, Microsoft, Endless Health, PATH and regional health networks in Asia and Africa as supporters, and partners such as Argusoft, Ona, IntelliSOFT, IPRD Solutions, Khushi Baby and Living Goods as having deployed OHS-powered solutions in Sub-Saharan Africa, South Asia and Southeast Asia. The page also carries summaries it labels as generated by Google AI.
  - Revision: published 2026-07-09; read 2026-12-03

## Related records

- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [gdhf-2026-poster-leads](<https://mgifford.github.io/oln/records/gdhf-2026-poster-leads/>)
- [health-community-health-fhir-bangladesh](<https://mgifford.github.io/oln/records/health-community-health-fhir-bangladesh/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-digital-ehrs](<https://mgifford.github.io/oln/records/health-digital-ehrs/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [gov-oss-licensing](<https://mgifford.github.io/oln/records/gov-oss-licensing/>)
- [gdhf-2026-open-source-status](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>)
- [health-prompts-ulizallama](<https://mgifford.github.io/oln/records/health-prompts-ulizallama/>)
- [gdhf-2026-exhibit-leads](<https://mgifford.github.io/oln/records/gdhf-2026-exhibit-leads/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)
- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [gdhf-2026-ohs-foundation-session](<https://mgifford.github.io/oln/records/gdhf-2026-ohs-foundation-session/>)
- [ohs-foundation-repositories](<https://mgifford.github.io/oln/records/ohs-foundation-repositories/>)

## Next steps

Find and read the charter and participation agreement, which the site refers to but does not link; check licences for the four OHS Player repositories; look for AI Commons code, eval datasets or a published version of the AI Evals working group's lifecycle; confirm whether the DPGA refresher was reviewed; and re-check the registry entry and the member and supporter lists with a date each time they are cited; ask whether the Digital Public Goods registration will move to the foundation now that Google has transferred the code; and look for the Implementer Program's terms.

## Cite this record

Mike Gifford. "Open Health Stack: FHIR building blocks under a foundation." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/health-open-health-stack/

Stable identifier: `health-open-health-stack`
