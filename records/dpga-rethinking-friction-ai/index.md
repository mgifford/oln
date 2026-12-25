# Rethinking Friction in the Age of AI

- Record: `dpga-rethinking-friction-ai`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-10
- Updated: 2026-12-12
- AI assistance: Claude Code (Claude): read the blog post and the DPG Defence Playbook at the maintainer's request and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/dpga-rethinking-friction-ai/>

## Summary

A December 2026 Digital Public Goods Alliance blog post by Lea Gimpel arguing that the open movement's goal of removing friction now lets well-resourced AI developers extract open data and content without reciprocity, while maintainers pay the infrastructure costs. Drawing on Elinor Ostrom's work on common-pool resources, it argues that the infrastructure, maintainer time and funding behind a digital commons are finite and need deliberate, positive friction. It quotes the DPG Standard's allowance for non-discriminatory logins, registrations, API keys and throttling, and points to licence experiments such as the Nwulite Obodo Open Data Licence and copyleft data-to-model licences. A companion DPG Defence Playbook (July 2026, CC BY 4.0) sorts more than 20 defensive mechanisms into six layers and rates each against the Open Definition and the DPG Standard.

## Notes

The argument. The post separates two kinds of friction. Friction as transaction cost was what open licences set out to remove, and the 2005 Open Definition optimised for unconstrained downstream sharing. The author calls the resulting tension the paradox of open: unrestricted access both democratises a resource and lets the best-resourced actors harvest it. The post says more than 25 DPG product owners have reported or shown a worrying rise in unsustainable bot traffic, naming Open Food Facts, StoryWeaver, Govdirectory, The Turing Way, AGROVOC, Wikirate and OpenStreetMap, and describes Wikipedia's falling human page views and rising bot traffic, which it says outnumbers human page views in smaller language editions such as Welsh and Kiswahili. Friction as protection is the Ostrom reading: a commons survives through clear boundaries, monitoring and graduated sanctions, and the code may be non-rivalrous but hosting, maintainer time, security patching and funding are not.

What it proposes. In the short term, lightweight, non-discriminatory access management, which the DPG Standard's open-licence criterion already permits. Beyond that, positive friction that creates a pause for negotiation and reciprocity: copyleft data-to-model licences such as the Contextual Copyleft AI License from Yale's Digital Ethics Centre; the Nwulite Obodo Open Data Licence (NOODL), developed in consultation with African communities, which sets tiered terms by geography and asks commercial users in high-income countries to negotiate benefit sharing; Creative Commons' CC Signals work; and proposals by the Open Knowledge Foundation and the Wikimedia Foundation to treat open knowledge as critical digital infrastructure with public funding. It treats technical defences such as rate limits, firewalls and CAPTCHAs as a reactive cat-and-mouse game that also imposes costs on human users and limits access for researchers and archivists.

The playbook. The DPG Defence Playbook groups mechanisms into six layers: macro environment, legal and economic gates, public governance, network and infrastructure, application security and client verification, and data integrity. It rates each as acceptable, a grey area, or failing the Open Definition and the DPG Standard, noting that some failing mechanisms are acceptable when an open route is kept in parallel, as with Wikimedia Enterprise's paid API alongside free access. Its conclusion is that compliance falls as mechanisms move from governance down to infrastructure and data, and that the mechanisms that invite reciprocity are all in the top three layers. NOODL is rated as failing the current Open Definition; CAPTCHAs, Cloudflare Turnstile and proof-of-work challenges are grey areas; data poisoning and canary data fail.

Reading notes. Both documents are the DPGA Secretariat's own position and both say generative AI assisted with language and structure. The bot-traffic evidence is reported, not published as data. The post names NOODL's co-creator as Dr Melissa Omina and the playbook as Dr Melissa Omino; the reader should check the spelling against NOODL itself. This node's reading, not the DPGA's, is that client verification is also an accessibility question: neither document discusses how CAPTCHAs and browser challenges affect disabled people or assistive technology. It is also directly relevant to this node's own practice, since many sources for its records are now behind the same bot challenges the post describes, which is one reason records here note when a source could not be read.

## Claims

### The DPG Standard's open-licence criterion, as quoted by the DPGA, allows logins, registrations, API keys and API throttling to prevent abuse, provided they do not discriminate against any user, group, geographical location or field of endeavour.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPG Defence Playbook finds that compliance with the Open Definition and the DPG Standard declines as defensive mechanisms move from macro governance to infrastructure, client verification and data alteration, and that mechanisms inviting reciprocity appear only in its top three layers.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Rethinking Friction in the Age of AI](<https://www.digitalpublicgoods.net/blog/rethinking-friction-in-the-age-of-ai>)
  - Lea Gimpel, Director of Policy and AI Lead, DPGA Secretariat, published 1 December 2026. An advocacy post from the organisation that maintains the DPG Standard: openness without friction now favours AI extraction; positive friction, licence innovation and ecosystem-level governance are needed; the DPGA will strengthen how it evaluates open data licensing. The post discloses that generative AI assisted with language refinement and structural feedback and that the author and editorial team reviewed all claims.
  - Revision: Published 2026-12-01; checked 2026-12-10
- [The DPG Defence Playbook: Navigating the Paradox of Open to Mitigate AI Exploitation](<https://content.digitalpublicgoods.net/The_DPG_Defence_Playbook_90d076d138.pdf>)
  - Lea Gimpel and Bolaji Ayodeji, DPGA Secretariat, version 1.0, July 2026, 14 pages, CC BY 4.0. A six-layer 'defence and reciprocity pyramid' of legal, regulatory, governance and technical mechanisms, each rated acceptable, grey area or failing against the Open Definition and the DPG Standard. It says it is not complete and invites corrections. The PDF is not tagged, so its tables are not exposed to assistive technology.
  - Revision: Version 1.0, PDF created 2026-07-10; checked 2026-12-10

## Related records

- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)
- [dpg-maturity-assessment](<https://mgifford.github.io/oln/records/dpg-maturity-assessment/>)
- [dual-licensing](<https://mgifford.github.io/oln/records/dual-licensing/>)
- [gov-oss-licensing](<https://mgifford.github.io/oln/records/gov-oss-licensing/>)
- [terminology-content-licensing](<https://mgifford.github.io/oln/records/terminology-content-licensing/>)

## Next steps

Read NOODL and the current DPG Standard text, and check how this node's own link checker and machine endpoints sit against the playbook's layers. Look for evidence on the accessibility of browser challenges and CAPTCHAs to pair with this record.

## Cite this record

Mike Gifford. "Rethinking Friction in the Age of AI." Mike Gifford \| Open Learning Network, 2026-12-12. https://mgifford.github.io/oln/records/dpga-rethinking-friction-ai/

Stable identifier: `dpga-rethinking-friction-ai`
