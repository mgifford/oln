# Measuring maturity: the DPG Standard, the DPG maturity self-assessment, and an enterprise data governance blueprint

- Record: `dpg-maturity-assessment`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-03
- Updated: 2026-12-05
- AI assistance: Claude Code (Claude): read the DPG Standard page, the two DPGAlliance repositories, the 2025 ecosystem report and the Databricks post, and drafted this record; the maintainer supplied the links; did not verify or approve it
- AI assistance: Claude Code (Claude): read the self-assessment site's landing page at the maintainer's request once it could be reached and drafted this update; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/dpg-maturity-assessment/>

## Summary

The Digital Public Goods Standard decides whether a product is recognised as a digital public good. In 2025 the Digital Public Goods Alliance (DPGA), with UNICEF, FAO, Digital Square at PATH and GitHub, launched a maturity self-assessment to sit alongside it. The self-assessment site, read on 5 December 2026, names seven pillars and nine indicators; its questions sit behind a login, so this record also uses the published code and indicator repositories and the DPGA's 2025 ecosystem report. A Databricks blog post on data governance architecture is kept beside them as a contrast: it measures the maturity of an organisation's data governance, not of a software product. None of the sources read names accessibility as an indicator.

## Notes

Recorded on 3 December 2026 from links the maintainer supplied.

What the sources say. The DPG Standard is a threshold: a product meets its nine indicators or it is not recognised as a digital public good. It 'exclusively focuses on the design of the core solution'. The DPGA's 2025 report presents the maturity self-assessment as the next step, because 'being listed in the DPG Registry is only the first step towards building confidence in an open-source solution'. The tool lets product owners evaluate their 'sustainability and technical resilience'. FAO, UNICEF and PATH each report a hand in the indicators. PATH also reports aligning them with its Climate and Health Maturity Model and UNICEF's DJENGA model. The published code shows how at least part of the assessment works: it scans GitHub repositories, stores metrics snapshots and asks a language model to summarise them.

What the self-assessment site says. Its landing page, read on 5 December 2026, calls it the 'Universal Software Maturity Self-Assessment Tool'. It asks questions 'across 9 indicators mapped to 7 key pillars in a guided 3-step wizard': Governance, Security & Privacy, Open Standards, Product Roadmap, Source Code, Total Cost and Composability. Results are shown as 'a radar visualization showing maturity bands and confidence levels across all pillars'. 'DPG product owners must login to the assessment tool via their DPG nomination portal to submit their assessments.' The indicators, questions and scoring sit behind that login and were not read, and the page does not say whether results are published. The pillars are not the Standard's nine indicators: Product Roadmap, Total Cost and Composability, for instance, are not among them.

Editorial reading, not a source claim. These sources measure two different things, and they should not be merged. The DPG Standard and the maturity self-assessment assess a software product. The Databricks post assesses an organisation's own governance of its data: who owns it, who looks after it and how policy is enforced. A ministry adopting a mature digital public good still needs the second kind of maturity to govern the data the product holds.

Editorial reading, not a source claim. None of the sources read names accessibility. The Standard's nine indicators include privacy, standards and protection from harm, but not whether disabled people can use the product. The maturity passages in the 2025 report speak of sustainability and technical resilience, and the self-assessment's seven pillars, as its landing page names them, do not include accessibility either. PATH's model includes equity, which may or may not cover disability; its indicators were not read. A product could therefore be recognised as a digital public good, and score as mature, while being unusable with a screen reader or a keyboard. The report itself is a 78-page PDF that its metadata reports as untagged, so its headings and reading order are not exposed to assistive technology.

Editorial reading, not a source claim. 'Sustainability' carries two meanings here. In the DPGA's report it means a product's ability to last: funding, maintenance, community. The self-assessment's Total Cost pillar uses it in the same sense: 'cost transparency and sustainability for long-term viability'. Only PATH's model, as reported, measures environmental impact, through 'low-carbon contributions' and 'climate-resilient systems'. Neither the Standard nor the readable maturity sources ask about the energy a product uses or the hardware it requires.

Editorial reading, not a source claim. The published scanner reads only GitHub, and GitHub co-leads the work. The Standard has an indicator for platform independence. If the hosted assessment depends on the same scanner, a project kept on GitLab, Codeberg or a government's own forge would get less from it today; the README says other hosts are logged for prioritisation. The summaries come from a commercial model through an API key. Both are readings of the code. The hosted site's landing page, read later, does not say whether it uses the scanner or a language model.

Editorial reading, not a source claim. The scripts documentation describes an experimental collector that geocodes contributors' public profile locations. It is marked experimental, and nothing read says the hosted tool uses it. It is still a fair question for a tool built around a standard that has privacy indicators.

Editorial reading, not a source claim. The Databricks model places ownership of data with 'senior business representatives' inside the organisation. Indigenous data governance, recorded separately (see health-indigenous-data-governance), places authority over data about a people with that Nation or community, wherever the data is held. An enterprise maturity score would not register that difference.

## Claims

### The DPG Standard recognises a digital public good against nine indicators, covering SDG relevance, licensing, ownership, platform independence, documentation, data extraction, privacy and law, standards, and harm, and is licensed CC BY-SA 4.0.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.digitalpublicgoods.net/standard>): The standard page lists the nine indicators, names the DPGA Secretariat as maintainer and states the CC BY-SA 4.0 licence.
  - Limitation: The page shows no version or date, so the revision in force on a given day cannot be cited from it. Read through the fetch tool; direct requests got a security checkpoint.

### In 2025 the DPGA, with UNICEF, FAO, Digital Square at PATH and GitHub, launched a DPG maturity self-assessment intended to complement compliance with the DPG Standard.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.digitalpublicgoods.net/2025-DPG-Ecosystem-Report>): The report's page 20 says the tool was launched in 2025 with these partners, for use 'in addition to basic standard compliance'.
  - Limitation: The DPGA reporting on its own work. It does not name the tool's pillars or indicators.
- Supports — [primary-documentation](<https://github.com/DPGAlliance/CoP-Maturity-Indicators>): The README names the same lead organisations and the goal of a shared maturity assessment framework.
  - Limitation: The README describes plans and structure; the indicators were not read.

### The DPGA's self-assessment site presents a Universal Software Maturity Self-Assessment Tool with nine indicators mapped to seven pillars (governance, security and privacy, open standards, product roadmap, source code, total cost and composability), shows results as a radar chart of maturity bands and confidence levels, and has DPG product owners submit through their DPG nomination portal.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The maturity tool's published code scans only GitHub repositories and uses a language model through an OpenAI API key to write summaries.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://github.com/DPGAlliance/maturity-tool>): The README says only GitHub is scan-supported, that the self-assessment website calls the maturity API, and that summaries need an OpenAI API key.
  - Limitation: This is the published code, read on its main branch. Whether the hosted self-assessment works the same way was not checked, because the site could not be read.

### PATH's Climate and Health Maturity Model evaluates digital tools across six areas, including equity, climate-resilient systems and low-carbon contributions.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.digitalpublicgoods.net/2025-DPG-Ecosystem-Report>): PATH's entry on page 56 names the six core areas and the alignment with the DJENGA model and the DPGA Standard.
  - Limitation: PATH reporting on its own work in the DPGA report. The MMCH itself was not read.

### Databricks' data governance blueprint describes organisational maturity progressing from ad hoc to defined, managed and optimized governance, run by a council, data owners and stewards.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.databricks.com/blog/data-governance-architecture>): The post sets out the council, owner and steward roles and the maturity progression.
  - Limitation: Vendor content credited to staff, with no named author and no cited evidence for its outcome claims.

## Sources and positions

- [Digital Public Goods Standard](<https://www.digitalpublicgoods.net/standard>)
  - The DPGA's standard for recognising a digital public good. It sets nine indicators: relevance to the Sustainable Development Goals, open licensing, clear ownership, platform independence, documentation, a mechanism for extracting data, adherence to privacy and applicable laws, adherence to standards and best practices, and a ninth indicator in three parts (data privacy and security, inappropriate and illegal content, and protection from harassment). The page says the standard is 'maintained by the DPGA Secretariat with contributions from a global community', that it 'exclusively focuses on the design of the core solution', and that it is 'licensed under CC-BY-SA 4.0'. As read on 3 December 2026, it did not mention accessibility, WCAG, disability, energy or environmental impact.
  - Revision: read 2026-12-03; the page shows no version or date
- [DPG maturity self-assessment (DPGA)](<https://maturity.digitalpublicgoods.net/>)
  - The DPGA's maturity self-assessment site, as supplied by the maintainer. On 2026-12-03 direct requests got a Vercel security checkpoint; on 2026-12-05 the landing page was read. It names the 'Universal Software Maturity Self-Assessment Tool': nine indicators mapped to seven pillars in a three-step wizard, results as a radar chart of maturity bands and confidence levels, and submission by DPG product owners after logging in through the DPG nomination portal. The questions behind the login were not read.
  - Revision: landing page read 2026-12-05; blocked on 2026-12-03
- [CoP-Maturity-Indicators (README)](<https://github.com/DPGAlliance/CoP-Maturity-Indicators>)
  - The community of practice repository for 'developing maturity indicators and assessment frameworks for DPGs'. It says the work is 'collaboratively led by UNICEF, Digital Square at PATH, FAO, GitHub, and the Digital Public Goods Alliance (DPGA)', advised by Fabro Steibel (ITS Rio), Saurav Bhattarai (GIZ), Sabbir Mahbub (A2i), Pamod Amarakoon (DHIS2) and Pete Herlihy (AWS). Its goals are to define core maturity indicators, develop 'a mutual maturity assessment framework' and promote collaboration. It plans universal and sector-specific indicators and is licensed CC0 1.0. The indicator files themselves were not read.
  - Revision: main branch README, read 2026-12-03
- [maturity-tool (README and docs)](<https://github.com/DPGAlliance/maturity-tool>)
  - The code behind the maturity scans. The README says the repository is 'open for reference only' and not accepting pull requests. It is a Postgres, API and Streamlit stack that caches GitHub data, writes metrics snapshots for each repository, and generates summaries with a language model through an OpenAI API key, using versioned prompts. It says 'The self-assessment website backend should call the maturity API' and 'Today only GitHub is scan-supported'. Its scripts documentation lists an experimental collector for repository practices (a security policy, governance, a code of conduct, containerisation) and an experimental collector that reads contributors' GitHub profiles and can optionally geocode the locations given in them into country and city data. The README names no licence, and no LICENSE, LICENSE.md, LICENSE.txt, LICENCE or COPYING file was found at the root by direct request.
  - Revision: main branch README and docs/index.md, docs/scripts.md, docs/summaries.md, read 2026-12-03
- [2025 State of the Digital Public Goods Ecosystem (PDF)](<https://www.digitalpublicgoods.net/2025-DPG-Ecosystem-Report>)
  - The DPGA Secretariat's annual report, licensed CC BY 4.0. On page 20 it says that in 2025, 'In close collaboration with UNICEF, FAO, Digital Square at PATH, and GitHub, a new DPG Maturity self-assessment tool was launched'. It 'gives product owners a tool to use in addition to basic standard compliance to evaluate their solutions’ sustainability and technical resilience'. A dataset of DPG metrics was started as a complement. On page 36 FAO reports work on 'Universal Software Maturity Indicators'. On page 56 PATH reports its Climate and Health Maturity Model (MMCH), which 'evaluates tools across six core areas—global utility, community support, software maturity, equity, climate-resilient systems, and low-carbon contributions', with indicators aligned across the MMCH, UNICEF's DJENGA model and the DPGA Standard. The PDF's metadata reports it as untagged.
  - Revision: PDF of 78 pages, created February 2026, read 2026-12-03
- [Data Governance Architecture: A Complete Blueprint for Modern Organizations](<https://www.databricks.com/blog/data-governance-architecture>)
  - A Databricks blog post credited to 'Databricks Staff'. It describes data governance as four pillars, 'people, policies, processes, and technology', run by a governance council, data owners and data stewards. It points to DAMA-DMBOK, TOGAF and the Zachman Framework, and to federated governance through domain data owners, data mesh and data fabric. Its maturity model runs 'from ad hoc practices to defined, managed, and optimized governance programs', and it says 'Most organizations begin at a reactive stage'. Suggested measures include 'the percentage of data assets with documented owners'. It names GDPR and HIPAA as regulatory context. It is vendor content: its claims of measurable improvement cite no study, and its further reading points to Databricks products.
  - Revision: published 2026-06-02, modified 2026-11-17 (page metadata), read 2026-12-03

## Related records

- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)
- [gov-oss-governance-funding](<https://mgifford.github.io/oln/records/gov-oss-governance-funding/>)
- [gov-oss-usability-sustainability-sovereignty](<https://mgifford.github.io/oln/records/gov-oss-usability-sustainability-sovereignty/>)
- [gdhf-2026-open-source-status](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [health-indigenous-data-governance](<https://mgifford.github.io/oln/records/health-indigenous-data-governance/>)

## Next steps

Ask the DPGA, or a product owner with a login, for the nine maturity indicators, the questions and the scoring behind the self-assessment, and whether results are published. Read the indicator files in the CoP-Maturity-Indicators repository. Ask the DPGA whether accessibility (WCAG 2.2, EN 301 549) has been considered as a maturity indicator or a Standard indicator, and whether scans of GitLab, Codeberg or self-hosted forges are planned. Ask whether the hosted tool uses the published GitHub scanner, language-model summaries or the contributor location collector. Read PATH's Climate and Health Maturity Model for how it measures low-carbon contributions. Check whether the maturity-tool repository has a licence. Look separately at the DPGA's OSS Government Maturity Self-Assessment (oss-assessment.digitalpublicgoods.net) and the FOSDEM 2026 session on Universal Software Maturity Indicators, which were found in searches but not read; the self-assessment's own heading uses the same name.

## Cite this record

Mike Gifford. "Measuring maturity: the DPG Standard, the DPG maturity self-assessment, and an enterprise data governance blueprint." Mike Gifford \| Open Learning Network, 2026-12-05. https://mgifford.github.io/oln/records/dpg-maturity-assessment/

Stable identifier: `dpg-maturity-assessment`
