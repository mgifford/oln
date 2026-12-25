# GovStack: open specifications for the building blocks of digital government

- Record: `govstack`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research, ai
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: Claude Code (Claude): read the public sources listed, ran the repository inventory and MCP probe, and drafted the record. It did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 licensing distinction; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack/>

## Summary

GovStack publishes open, vendor-neutral specifications for reusable components of digital government: fourteen building block specifications, plus architecture and cross-functional requirements. Software from any provider can be listed in its catalogue, which rests on the provider's own assessment against those specifications. This record maps GovStack's public surfaces on 4 December 2026, says which are authoritative, and separates what each advertises from what was tested: the published specifications, an llms.txt index, a GitBook MCP server, a testing service and its compliance data, a sandbox, agent skills and 81 public repositories. A 2026-12-08 scan of eight repositories carrying the GovSpecs 2.0 drafts found no licence file or licence text at their default-branch commits; reuse permission is unclear and must not be assumed. Its stated Apache-2.0 policy, the licences GitHub detects in individual repositories and the reuse permission for a particular artefact are three different questions. A missing GitHub licence detection is not proof that no licence exists, and a general policy does not by itself establish permission for every repository or draft.

## Notes

Why this record. The maintainer asked OLN to add GovStack knowledge by extending what OLN already has, not by building a parallel system. This record is the entry point. Five companion records hold the detail: the building block map (govstack-building-blocks), how GovStack decides what is authoritative (govstack-specification-governance), the MCP server test (govstack-mcp-server-test), the agent skills (govstack-ai-skills) and the links to health standards and software (govstack-health-relationships). All were drafted on 4 December 2026 from public sources. Personal data stayed out: GovStack's pages, version histories and registry name individual authors, working group leads and contributors, and those names are not copied here. Meeting links and calendars were not read.

Which surface is authoritative for what. The published specification pages are authoritative for the text of a released version. GovStack's GitHub repositories hold the files those pages are built from, plus drafts that are not yet published. Each specification's version-history page says what has been released. GovStack's own governance files (govstack-process and govstack-registry) say who decides, but both are drafts in transition, and the registry's record folders were empty. The catalogue and the testing service say what providers have claimed about their software; they are not certification. The governance record describes the gaps between these surfaces.

Advertised and tested. Tested on 4 December 2026: the website, the specification pages and their Markdown copies, llms.txt, the MCP server (listing only, plus read-only searches; see the experiment record), the testing service's compliance list, and anonymous clones of 17 repositories. Advertised but not tested: the ask endpoint described at the end of every Markdown page, the sandbox demonstrations, and the GitBook-hosted copies at govstack.gitbook.io, which the drafting environment could not reach. Found but not advertised: the compliance list at api.testing.govstack.global, whose report endpoint returned HTTP 500.

Detecting change before reading. Specification pages send weak ETags. llms.txt and the website send neither ETag nor Last-Modified, so the cheap test is a content hash. Repositories are covered by OLN's repo-inventory command, which records a fingerprint and the changes since the last listing, and the MCP server by mcp-probe. Four GovStack sources are added to OLN's tracked sources, so check-sources reports a change before anyone rereads them: the specifications repository, govstack-process, specification-framework and govstack-skills. Nothing is summarised again unless its fingerprint changes.

Licences. The published specifications repository and most building block repositories are Apache-2.0. The repositories for the GovSpecs 2.0 drafts, the registry, the process, the transition metadata and the agent skills had no licence GitHub could detect. OLN therefore cites those repositories and paraphrases them; it does not copy their text, tables or skills.

Editorial reading, not a source claim. GovStack is unusually ready for agents: an llms.txt index, Markdown for every page, a hosted MCP server, agent skills and an AI readiness guide. But these surfaces mix current, older and development versions without saying which is which, so an agent that reads them naively may cite a superseded or unreleased requirement. Anyone citing GovStack, OLN included, should cite the versioned page and record the version label, and should treat a requirement in a development space as a draft.

Licensing: policy, detection and permission. GovStack describes its specifications as open and Apache-2.0. GitHub detected Apache-2.0 in 51 of 81 organisation repositories, no licence in 24, and other licences in six. On 2026-12-08 OLN checked the eight repositories carrying the GovSpecs 2.0 drafts and governance at their default-branch commits (govstack-process b12ef0ec688a, specification-framework c125e243fbe3, transition-specs 4e34c78857d5, govstack-registry 82e665947d55, cfr-architecture aed3da486330, publications-compiler 590a0d9677e2, ra-trust-framework 9ed806a75188, govstack-skills b20e93416970). A recursive scan found no LICENSE, COPYING or NOTICE file and no licence text. That is a finding about those files, not a legal conclusion that no licence can exist elsewhere. A general Apache-2.0 statement does not automatically grant reuse permission for every repository, draft, diagram, dataset or third-party contribution. Check the licence of the specific artefact before reuse. Material whose permission remains unclear is recorded as unclear, not assumed open.

## Claims

### GovStack's current release lists fourteen building block specifications (Cloud Infrastructure, Consent, Digital Registries, e-Marketplace, e-Signature, GIS, Identity, Information Mediator, Messaging, Payments, Registration, Scheduler, Wallet and Workflow) and an overarching Architecture and Cross-Functional Requirements specification.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack uses 'building block' both for a specification and for software that meets it: its published overview calls building blocks software modules, while its own agent skills teach the difference between specifications and software.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Software enters GovStack's catalogue through the provider's own assessment against a building block specification.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 4 December 2026 the GovStackWorkingGroup organisation had 81 public repositories: 4 archived and 1 fork. GitHub detected Apache-2.0 for 51, no licence for 24, and AGPL-3.0 (2), MIT (2), GPL-3.0 (1) and MPL-2.0 (1) for the rest. 21 had been pushed to in the previous 180 days.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### A 2026-12-08 scan of eight repositories carrying the GovSpecs 2.0 drafts and governance found no LICENSE, COPYING or NOTICE file and no licence text at the recorded default-branch commits: govstack-process, specification-framework, transition-specs, govstack-registry, cfr-architecture, publications-compiler, ra-trust-framework and govstack-skills.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The published specifications offer people and agents an llms.txt index, a Markdown copy of every page and a hosted MCP server. Every Markdown page ends with platform-generated 'Agent Instructions' telling an agent to send questions to an ask endpoint on the same page.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's stated Apache-2.0 policy, GitHub-detected repository licences and reuse permission for a particular artefact are different; a missing GitHub detection is not proof that no licence exists.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [GovStack](<https://govstack.global/>)
  - The initiative's website. It describes GovStack as 'an open technical blueprint for a sovereign digital state', links country adoption stories (Jordan, Mauritania, Ireland, Ukraine, Indonesia among them), the AI readiness guide and routes for governments and for software and service providers. WordPress HTML; the footer reads 'All rights reserved'. No ETag or Last-Modified header, so detecting change needs a content hash.
  - Revision: Read 2026-12-04
- [GovStack Specifications](<https://specs.govstack.global/>)
  - The published specifications, hosted on GitBook: the authoritative text of each released version. Every page is also served as Markdown by appending .md. Current, versioned and development copies of each specification sit side by side under one host. No sign-in. HTML pages carry weak ETags and 'must-revalidate' caching. The site states no content licence that was found; its source repository is Apache-2.0.
  - Revision: Read 2026-12-04
- [GovStack Specification llms.txt](<https://specs.govstack.global/llms.txt>)
  - An index of Markdown links for every published space and version, including older ones (overview 1.0, 1.0.1 and 25q3) and development spaces, with a pointer to the MCP server. The release-notes entry labelled 26Q1 links to a path named 23q4. Served without ETag or Last-Modified.
  - Revision: 1,947 lines, read 2026-12-04
- [GovStack Specification Docs MCP Server](<https://specs.govstack.global/~gitbook/mcp>)
  - GitBook's hosted MCP server for the specifications, advertised in llms.txt and on every Markdown page. Tested separately: four tools, no resources or prompts, no authentication, and one tool that writes feedback upstream. See govstack-mcp-server-test.
  - Revision: Server version 0.29.0, probed 2026-12-04
- [Building Blocks](<https://specs.govstack.global/overview/development/technical-specifications/building-blocks>)
  - Lists the specifications in the current release: Architecture and Cross-Functional Requirements, and fourteen building blocks. Describes building blocks as 'software modules that can be deployed and combined in a standardized manner', each exposing REST APIs.
  - Revision: Read 2026-12-04
- [AI Readiness Guide](<https://specs.govstack.global/ai-readiness/ai-readiness-guide>)
  - Guidance for preparing government platforms for agent-based services: principles, determinism and trust, policy as code, and an implementation guide. It says it is designed to evolve and is open for feedback.
  - Revision: Version 1.0.0 RC on its version-history page; read 2026-12-04
- [GovStack software catalogue](<https://govstack.global/software/>)
  - Lists software with compliance levels 1 and 2, measured across deployment, API standards and requirement specifications, and says organisations 'can self-assess and submit their software for inclusion in the GovStack catalog'.
  - Revision: Read 2026-12-04
- [GovStack testing: Software Requirements Compliance](<https://testing.govstack.global/en/requirements>)
  - A form that 'allows software providers to self-assess their products against the functional requirements' of the building blocks, with a table of reports. The page renders its table with JavaScript.
  - Revision: Read 2026-12-04
- [GovStack testing: compliance list (JSON)](<https://api.testing.govstack.global/compliance/list>)
  - The JSON behind the testing service's report table, found in the application's code rather than in documentation. It needs no sign-in. The status codes it returns are not explained in the response. A report endpoint at the same host returned HTTP 500. Treated as an observed interface, not an advertised one.
  - Revision: 32 products and 54 entries, read 2026-12-04
- [GovStack Sandbox](<https://sandbox.govstack.global/>)
  - Interactive demonstrations of government services built from building blocks. The landing page renders its content with JavaScript and had no readable text without it; the demonstrations were not explored.
  - Revision: Read 2026-12-04
- [Technical Community](<https://govstack.global/govstack-technical-community/>)
  - The working groups and how to join them, with levels of participation from following to voting. It says some meeting details are hidden to protect privacy and are shared only with approved contributors. Working group leads are listed by name; this record names none.
  - Revision: Read 2026-12-04
- [GovStackWorkingGroup on GitHub](<https://github.com/GovStackWorkingGroup>)
  - Where specifications, drafts, sandbox code, testing tools and governance files are kept. The listing is committed in OLN as reports/repositories/govstack.json, with licence, activity band and changes since the previous listing.
  - Revision: 81 public repositories, listed 2026-12-04
- [specifications](<https://github.com/GovStackWorkingGroup/specifications>)
  - The GitBook source for the published specifications. Apache-2.0. It has no tags and no version manifest.
  - Revision: Commit ab9414e (2026-10-19)
- [govstack-skills](<https://github.com/GovStackWorkingGroup/govstack-skills>)
  - Agent skills for working on GovStack specifications, packaged as a Claude Code plugin. No licence file. Assessed in govstack-ai-skills; cited, not copied.
  - Revision: Commit b20e934 (2026-10-28)
- [govstack-process (no licence file found)](<https://github.com/GovStackWorkingGroup/govstack-process>)
  - Default-branch commit b12ef0ec688a: recursive scan found no LICENSE, COPYING or NOTICE file and no licence text. Reuse permission is unclear.
  - Revision: b12ef0ec688a; scanned 2026-12-08
- [specification-framework (no licence file found)](<https://github.com/GovStackWorkingGroup/specification-framework>)
  - Default-branch commit c125e243fbe3: recursive scan found no LICENSE, COPYING or NOTICE file and no licence text. Reuse permission is unclear.
  - Revision: c125e243fbe3; scanned 2026-12-08
- [transition-specs (no licence file found)](<https://github.com/GovStackWorkingGroup/transition-specs>)
  - Default-branch commit 4e34c78857d5: recursive scan found no LICENSE, COPYING or NOTICE file and no licence text. Reuse permission is unclear.
  - Revision: 4e34c78857d5; scanned 2026-12-08
- [govstack-registry (no licence file found)](<https://github.com/GovStackWorkingGroup/govstack-registry>)
  - Default-branch commit 82e665947d55: recursive scan found no LICENSE, COPYING or NOTICE file and no licence text. Reuse permission is unclear.
  - Revision: 82e665947d55; scanned 2026-12-08
- [cfr-architecture (no licence file found)](<https://github.com/GovStackWorkingGroup/cfr-architecture>)
  - Default-branch commit aed3da486330: recursive scan found no LICENSE, COPYING or NOTICE file and no licence text. Reuse permission is unclear.
  - Revision: aed3da486330; scanned 2026-12-08
- [publications-compiler (no licence file found)](<https://github.com/GovStackWorkingGroup/publications-compiler>)
  - Default-branch commit 590a0d9677e2: recursive scan found no LICENSE, COPYING or NOTICE file and no licence text. Reuse permission is unclear.
  - Revision: 590a0d9677e2; scanned 2026-12-08
- [ra-trust-framework (no licence file found)](<https://github.com/GovStackWorkingGroup/ra-trust-framework>)
  - Default-branch commit 9ed806a75188: recursive scan found no LICENSE, COPYING or NOTICE file and no licence text. Reuse permission is unclear.
  - Revision: 9ed806a75188; scanned 2026-12-08

## Related records

- [govstack-building-blocks](<https://mgifford.github.io/oln/records/govstack-building-blocks/>)
- [govstack-specification-governance](<https://mgifford.github.io/oln/records/govstack-specification-governance/>)
- [govstack-mcp-server-test](<https://mgifford.github.io/oln/records/govstack-mcp-server-test/>)
- [govstack-ai-skills](<https://mgifford.github.io/oln/records/govstack-ai-skills/>)
- [govstack-health-relationships](<https://mgifford.github.io/oln/records/govstack-health-relationships/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)

## Next steps

Ask GovStack whether the compliance list is meant to be a public interface and what its status codes mean. Ask about licences for the GovSpecs 2.0 repositories. Read the GovSpecs 2.0 strategy PDF. Try the sandbox with JavaScript and record what works without it. Rerun repo-inventory and mcp-probe monthly, or when check-sources reports a change, and update these records only through staged updates once approved.

## Cite this record

Mike Gifford. "GovStack: open specifications for the building blocks of digital government." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack/

Stable identifier: `govstack`
