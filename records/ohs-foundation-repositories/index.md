# Open Health Stack Software Foundation: repositories, interfaces and how to follow them

- Record: `ohs-foundation-repositories`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: Claude Code (Claude): listed and read the repositories, feeds and endpoints and drafted the record; the drafting model is made by Anthropic, a named backer of the foundation whose models the cited experiment measures; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/ohs-foundation-repositories/>

## Summary

A map of the Open Health Stack Software Foundation's 27 public GitHub repositories on 4 December 2026, by pillar, with maturity, latest releases and recent activity. It covers the interfaces offered: libraries on Maven Central, standard FHIR HTTP services, and agent skills, with MCP so far only planned. It lists the public channels for following the foundation (blog feed, events endpoint, release tags, the members data file) and notes accessibility practice in the code: axe tests in the web portal and accessibility gates in the docs, while the Player leaves rendering, and so most accessibility decisions, to each app.

## Notes

Why this record. The maintainer expects the Open Health Stack Software Foundation to become the dominant open-source approach to digital health, given the size of the organisations behind it, and to move quickly. This record collects where its work is published, what interfaces it offers, and how to follow it. It complements health-open-health-stack, which covers the foundation's governance, and gdhf-2026-ohs-foundation-session, which covers the GDHF 2026 session.

FHIR Foundations. kotlin-fhir is the FHIR R4, R4B and R5 data model, tagged v1.0.0 on 7 November 2026 and published on Maven Central under dev.ohs.fhir as fhir-model. kotlin-fhirpath is the FHIRPath engine, at v1.0.0-beta06. The Kotlin Multiplatform SDK is four alpha libraries: kotlin-fhir-engine (on-device storage, search and sync), kotlin-fhir-data-capture (Questionnaire forms), kotlin-fhir-workflow (PlanDefinition $apply) and kotlin-fhir-knowledge (FHIR package install). The engine and data capture were both at v2.0.0-alpha05 on 29 October 2026. The back-end services fhir-gateway (an access-control proxy in front of any FHIR store) and fhir-data-pipes (SQL-on-FHIR analytics) are rated stable, although their last tags are 0.5.0 from November 2025 and October 2024. android-fhir, the older native Android SDK, is in maintenance: its last tag was sdc-1.3.1 in November 2025 and its default branch had no commits in the 90 days before this check.

OHS Player. ohs-player is the entry point; player-reference is the multiplatform client app (v0.1.0-alpha04, October 2026); ohs-player-reference-web-portal, -backend and -infrastructure are the web portal, custom back-end endpoints and Docker Compose packaging; player-client renders screens from configuration (v1.0.0-alpha03); player-reference-ig is the FHIR implementation guide that configures them; and player-reference-examples holds variants wired to HAPI FHIR and Medplum. smart-trust-demo-impl runs WHO's SMART Trust demonstrator across two fictional countries, one of them on the OHS gateway and Player app (see who-smart-guidelines).

AI Commons and OHS Labs. ohs-labs holds the experiments and the Labs micro-site; labs-ohs-agent is the agentic coding experiment; fhir-pipes-rs is a Rust and DuckDB exploration of SQL-on-FHIR pipelines with a DHIS2 import, unsupported for now. The Labs README also lists an experiment on reading FHIR records with a small language model on a phone (Gemma 4 E2B). No gHBench or AI Evals Working Group repository is public yet.

Interfaces: APIs. Most of the stack is libraries rather than services, so the main programmatic surface is the Maven Central artifacts, with separate R4, R4B and R5 builds. The HTTP interfaces are standard FHIR ones: fhir-gateway sits in front of a FHIR server's REST API, and kotlin-fhirpath-server evaluates FHIRPath over HTTP using the FHIRPath Lab engine API. fhir-data-pipes and fhir-pipes-rs produce SQL-on-FHIR views and Parquet files that other tools query.

Interfaces: MCP and agent skills. No OHS MCP server is published. Labs describes a pre-alpha OHS Agent Kit with planned MCP tools, naming WSO2's fhir-mcp-server and an ohs-build-mcp, and proposes MCP for the database layer of a plain-language warehouse query tool. The Agent Kit repository did not answer an anonymous request, so it is private or not yet created. What exists today is agent skills: SKILL.md files for fhir-model, fhir-engine and fhir-data-capture, at version 2.5, written for Claude Code, Antigravity and Gemini CLI. The skills README says their API claims are checked against the library source.

The agent experiment, and the '~$0.50' on the GDHF slide. Agents built the same antenatal care app four ways: from an empty project, with a FHIR server, with the OHS libraries, and with the libraries plus skills. Each condition ran on four Claude and two Gemini models, mostly twice. With skills, five models built apps scoring 10 of 10, at about 50 cents more on average than custom apps, which scored 4 of 10. Claude Haiku 5.5 never built a working offline app. The 10 checks test function and offline sync.

How to keep up. The public channels are: the GitHub organisation (repository list, release tags, and topics by pillar); Maven Central metadata for dev.ohs.fhir; the blog feed at ohs.foundation/feed.xml; the community events endpoint; docs.ohs.foundation, including its versions page; the Labs micro-site, where an experiment's stage changes in a pull request; and technical-docs, intended for RFCs. The foundation also runs a newsletter, a Discord server and a LinkedIn page; they are not linked here. On 4 December 2026 the events endpoint listed recurring working-group calls for OHS Player sprint planning, back-end components, Kotlin Multiplatform and Android developers, and a CQL and workflow evaluator, plus a December community call. Members and supporters are kept in data/members.yaml in the website repository. Entries marked pending appear in the repository before the live site shows them, so a watcher should treat them as unannounced and not publish them.

Activity on 4 December 2026, from the default branches over the previous 90 days. fhir-pipes-rs had 532 commits and smart-trust-demo-impl 328 (since 13 November). The website had 39, the core Kotlin libraries 25 to 27 each, and the docs 16. ohs-player had none since May 2026, and technical-docs none since May 2026. Repositories with recent commits had between one and seven distinct commit email addresses in that window. Commit counts measure activity, not quality or adoption.

Licences. The foundation says components are Apache 2.0 unless a repository says otherwise. GitHub's licence detection reports Apache 2.0 for 24 of the 27 repositories. Of the other three, player-reference-ig has no licence file and the licence line in its configuration is commented out. fhir-gateway and the website are labelled NOASSERTION, but their licence files are Apache 2.0. Read the licence file, not the badge.

Accessibility in the code. The documentation site's validator enforces alternative text and heading order. In the web portal, 15 test files use automated axe checks, with the colour-contrast rule turned off in the tests read. player-client has no accessibility-specific code, which fits its design: it leaves drawing to renderers each app writes. The reference app sets content descriptions on some icons and marks others as decorative. None of the agent experiment's 10 checks tests accessibility, so '10 of 10' means working and synced, not usable with a screen reader.

Editorial reading, not a source claim. The work moves fastest in the alpha and Labs repositories, and that is where design choices are being fixed. The RFC repository is empty apart from one proposal, so decisions are made in pull requests and calls. Following the foundation therefore means following GitHub and the calls, not only the blog, which had two posts in five months.

Editorial reading, not a source claim. This qualifies the reading in gdhf-2026-ohs-foundation-session. Accessibility is not decided by one generator. player-client turns configuration into data for each screen, and the screens are drawn by renderers that each app writes. The reference app's renderers are what most adopters will copy, so that is where accessibility work would spread furthest. The portal's axe tests and the docs gates show some accessibility practice already. The experiment's scoring sets what 'working' means for AI-built health apps. Adding a check such as 'a screen reader user can register a visit' would put accessibility into that definition.

Editorial reading, not a source claim. MCP and skills will matter for how agents build on this stack. The experiment's result rests on skills, not MCP, and MCP is still a plan. If this node is to be useful to agents building on OHS, linking to these skills, and in time the Agent Kit, is more direct than describing the libraries.

Disclosure. Anthropic, which makes the model that drafted this record, is a named backer of the foundation, and the agent experiment measures Anthropic's models alongside Google's. This record reports the experiment's results without ranking the models.

## Claims

### On 4 December 2026 the ohs-foundation GitHub organisation had 27 public repositories.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The foundation rates kotlin-fhir (1.0.0), fhir-gateway and fhir-data-pipes stable, kotlin-fhirpath beta, the Kotlin Multiplatform SDK libraries alpha, android-fhir in maintenance, and OHS Player an alpha release.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OHS Labs describes FHIR MCP tools as planned for a pre-alpha OHS Agent Kit, and MCP for a database layer as a proposal.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### In the OHS agent experiment, five of six models built an app scoring 10 of 10 when given the OHS libraries and agent skills, for about 50 cents more on average than a custom app scoring 4 of 10.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The agent experiment's 10 checks cover listing patients, past visits, the visit form, saving, persistence, valid FHIR, offline saving, automatic upload, offline start and upload after the app is closed.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The foundation publishes a blog RSS feed and a JSON list of upcoming community events.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### kotlin-fhirpath-server evaluates FHIRPath over HTTP for R4, R4B and R5, implementing the FHIRPath Lab Server Engine API.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The OHS Player reference web portal's component tests include automated axe accessibility checks.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The OHS documentation validator requires alternative text for images and checks heading order.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OHS Player Client leaves rendering to Compose renderers written by each app.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Open Health Stack Software Foundation on GitHub](<https://github.com/ohs-foundation>)
  - The organisation's public repositories. On 4 December 2026 GitHub's search API listed 27. Seventeen carry GitHub topics, but the pillar topics (ohs-fhir-foundations, kmp-fhir-sdk, ohs-player) are missing from some repositories, including player-client and kotlin-fhir-knowledge, so a topic filter is not a complete list. Tags and commit activity were read from the repositories' git history.
  - Revision: Checked 2026-12-04
- [Open Health Stack Software Foundation: organisation README](<https://github.com/ohs-foundation/.github/blob/main/profile/README.md>)
  - The foundation's own map of its repositories by pillar, with a maturity rating for each FHIR Foundations library, the community channels, and a statement that components are Apache 2.0 unless a repository says otherwise.
  - Revision: Commit 78932e740082 (2026-11-29); checked 2026-12-04
- [OHS Labs](<https://github.com/ohs-foundation/ohs-labs>)
  - The Labs repository and micro-site: experiments move through four stages (proposal, percolating, published, graduated). It describes a pre-alpha OHS Agent Kit with planned FHIR MCP tools, and lists MCP for a database layer as a proposal.
  - Revision: Commit 8a6c11d0e389 (2026-12-02); checked 2026-12-04
- [OHS Agent Experiment (labs-ohs-agent)](<https://github.com/ohs-foundation/labs-ohs-agent>)
  - An experiment measuring what it costs AI coding agents to build an offline antenatal care FHIR app under four conditions, on Claude and Gemini models, with open Agent Skills for three OHS libraries. Reports its own results; runs, transcripts and prompts are published.
  - Revision: Commit d2ab332110e3; checked 2026-12-04
- [OHS Agent Experiment: app scores](<https://github.com/ohs-foundation/labs-ohs-agent/blob/main/results/app-scores.md>)
  - The 10 checks each app is scored on, from listing patients to uploading a visit saved offline after the app is closed.
  - Revision: Checked 2026-12-04
- [Open Health Stack Software Foundation: website source](<https://github.com/ohs-foundation/ohs-sf-website>)
  - Source of ohs.foundation, built with Hugo. Members and supporters, pillars and pinned events are YAML data files; a Netlify function serves upcoming community events as JSON from a public calendar; the home page outputs an RSS feed of the blog. Licence file is Apache 2.0, although GitHub reports NOASSERTION.
  - Revision: Commit 833808d06f7a (2026-12-03); checked 2026-12-04
- [Open Health Stack Software Foundation: blog feed](<https://ohs.foundation/feed.xml>)
  - RSS feed of the foundation's blog. On 4 December 2026 it held two posts: the launch announcement (9 July 2026) and 'The “FHIR Tax” Is Shrinking' (5 November 2026).
  - Revision: Checked 2026-12-04
- [Open Health Stack Software Foundation: community events (JSON)](<https://ohs.foundation/.netlify/functions/community-events>)
  - The endpoint the Community page reads. It returns upcoming calls with title, category, time and whether they recur. The response also carries meeting links and dial-in details, which this record does not copy.
  - Revision: Generated 2026-12-04T02:38Z; checked 2026-12-04
- [OHS Technical Specifications & Proposals](<https://github.com/ohs-foundation/technical-docs>)
  - Intended home of community RFCs and design principles. The README describes proposals and active RFC folders and a template; the repository held one proposal file and no RFC folders when checked.
  - Revision: Commit 807d422ee72c (2026-05-13); checked 2026-12-04
- [kotlin-fhirpath-server](<https://github.com/ohs-foundation/kotlin-fhirpath-server>)
  - A Ktor server that evaluates FHIRPath expressions for R4, R4B and R5 over HTTP, implementing the FHIRPath Lab Server Engine API.
  - Revision: Commit 39a109f18b54; checked 2026-12-04
- [OHS Player reference web portal](<https://github.com/ohs-foundation/ohs-player-reference-web-portal>)
  - The React web portal for managing facilities, teams and workforce hierarchies. Its component tests include automated axe checks, with the colour-contrast rule turned off in those tests; continuous integration runs lint, type checks, tests and build.
  - Revision: Commit 49e7ba959fe8 (2026-10-21); checked 2026-12-04
- [OHS Player Client](<https://github.com/ohs-foundation/player-client>)
  - A Kotlin Multiplatform library that projects FHIR resources into typed view state with SQL-on-FHIR ViewDefinitions and renders it through Compose Multiplatform renderers resolved from a registry; the README says renderers are ordinary composables each app writes.
  - Revision: Commit 551e423d0df0 (2026-09-22); checked 2026-12-04
- [OHS Player reference client app (player-reference)](<https://github.com/ohs-foundation/player-reference>)
  - The multiplatform frontline client built with the OHS components, and the source of the reference renderers.
  - Revision: Commit 9427419cfc88 (2026-11-04); checked 2026-12-04
- [OHS Player reference implementation guide](<https://github.com/ohs-foundation/player-reference-ig>)
  - The FHIR implementation guide for declarative Player screens and workflows. No LICENSE file; the licence line in its sushi-config.yaml is commented out.
  - Revision: Commit 7ae0001bb6a2 (2026-06-09); checked 2026-12-04
- [OHS Docs](<https://github.com/ohs-foundation/ohs-docs>)
  - Source of docs.ohs.foundation, built with Docusaurus. Its validator, run on every pull request, requires alternative text on images and checks that headings do not skip levels, and its authoring guide warns against wide tables that create scroll regions keyboard users cannot reach.
  - Revision: Commit bf878a697db6 (2026-11-27); checked 2026-12-04
- [Maven Central: dev.ohs.fhir](<https://repo1.maven.org/maven2/dev/ohs/fhir/>)
  - The published libraries. Maven Central's metadata gave fhir-model 1.0.0 (updated 10 November 2026), fhir-engine 2.0.0-alpha05 (29 October 2026) and fhir-workflow 2.0.0-alpha01 (21 September 2026), plus per-version FHIR model and FHIRPath artifacts for R4, R4B and R5.
  - Revision: Checked 2026-12-04
- [smart-trust-demo-impl](<https://github.com/ohs-foundation/smart-trust-demo-impl>)
  - WHO's SMART Trust Demonstrator implementation guide made executable across two fictional countries, one on Medplum and one on HAPI behind the OHS gateway with the Player app. All data is fictional.
  - Revision: Commit fd4a4bb0ee86; checked 2026-12-04
- [fhir-pipes-rs](<https://github.com/ohs-foundation/fhir-pipes-rs>)
  - An OHS Labs experiment: a single Rust binary for SQL-on-FHIR Parquet warehouses and DHIS2 imports. Labs says it is not currently supported and points to fhir-data-pipes for supported deployments.
  - Revision: Commit f2e8dc421832; checked 2026-12-04

## Related records

- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [gdhf-2026-ohs-foundation-session](<https://mgifford.github.io/oln/records/gdhf-2026-ohs-foundation-session/>)
- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [open-health-models](<https://mgifford.github.io/oln/records/open-health-models/>)
- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)

## Next steps

Re-check the repository list, release tags, blog feed and events monthly, and record changes through staged updates. Watch for OHS Agent Kit, an OHS MCP server, and gHBench or AI Evals Working Group repositories becoming public. Ask the foundation to add a licence to player-reference-ig, to add an accessibility check to the agent experiment, and whether the reference renderers have been tested with TalkBack and VoiceOver. Read the 'FHIR Tax' blog post and the technical-docs proposal. Test the reference web portal with a screen reader and a keyboard, and check its colour contrast in a browser.

## Cite this record

Mike Gifford. "Open Health Stack Software Foundation: repositories, interfaces and how to follow them." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/ohs-foundation-repositories/

Stable identifier: `ohs-foundation-repositories`
