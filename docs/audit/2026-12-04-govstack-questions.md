# Questions for GovStack: draft issue text

Date: 2026-12-04. Status: **drafts, not filed.** These are items 3 to 8 of
`docs/audit/2026-12-04-govstack-backlog.md`, written as issues for the maintainer to file through
GovStack's own channels. Each one rests on an observation recorded in a pending OLN record; the
record is named so the observation can be checked before filing.

Before filing:

- **Check each observation is still true.** GovStack's repositories changed during the week these
  were drafted. Open the linked page or file first.
- **File them yourself.** Never call the MCP server's `sendFeedback` tool to send any of this.
- **Keep names out.** These drafts name no working-group members. Keep it that way, and add no
  contact details beyond your own GitHub account.
- **Choose a disclosure.** Each draft ends with an optional line saying an AI assistant helped
  draft it. Keep it, change it or remove it.

Disclosure for this file: Claude Code, an Anthropic product, drafted these from OLN's records.
Anthropic makes MCP clients, which is relevant to question 7.

"Where to file" names repositories listed in `reports/repositories/govstack.json` (2026-12-04).
Whether each one accepts issues was not checked.

## 1. What do the compliance list's status codes mean, and is the list meant to be public?

Where to file: `GovStackWorkingGroup/testing-webapp`, the test platform's front end.
OLN record: `govstack-building-blocks`, also `govstack`.

**Title:** Meaning of status codes in the compliance list, and whether the list is a public interface

> The test platform's report table is backed by a JSON list at
> https://api.testing.govstack.global/compliance/list. It needs no sign-in, but I found it in the
> application's code rather than in documentation. On 4 December 2026 it had 54 entries for 32
> products. Each entry gives a status code. The response does not say what the codes mean. It also
> gives levels for deployment, requirement specification and API compliance, with -1 where a level
> was not assessed. Every entry reported deployment level 1; 29 reported a requirement
> specification level and 2 an API level. Two entries, "Test Entry" and "Test Software", look like
> placeholders. The report endpoint returned HTTP 500 the same day.
>
> 1. What does each status code mean?
> 2. Is this list intended as a public, citable interface? If so, could it be documented and the
>    placeholder entries removed? If not, where should people cite self-assessment results from?
>
> I keep a public knowledge node that maps GovStack building blocks to the software assessed
> against them. I want to describe these results as what they are (self-assessments) and not
> overstate them.
>
> _Drafted with help from an AI assistant; I checked the observations._

## 2. Which version of each building block is the latest, when the sources disagree?

Where to file: `GovStackWorkingGroup/specifications`, or `transition-specs`, which holds the
metadata. OLN record: `govstack-building-blocks`.

**Title:** Version labels differ between transition metadata and version-history pages

> For each building block I compared two sources: the `metadata.yml` files in
> https://github.com/GovStackWorkingGroup/transition-specs (the only machine-readable version list
> I found, marked for internal use) and each specification's published version-history page. On 4
> December 2026 they agreed for six building blocks and differed for eight:
>
> | Building block | Transition metadata | Version-history page |
> |---|---|---|
> | Digital Registries | 23Q4, November 2023 | calls 23Q4 version 2.0, and lists 3.0.0-alpha (June 2026) |
> | e-Marketplace | 23Q4, November 2023 | lists only 0.1 |
> | GIS | 23Q4, June 2024 | lists 0.1 to 0.4 |
> | Information Mediator | 1.1.0, February 2026 | lists 1.1.1 as the latest |
> | Messaging | 23Q4.1, March 2024 | lists 0.9 and 1.0 |
> | Registration | 23Q4, October 2024 | lists 0.7 to 1.0 |
> | Scheduler | 23Q4, November 2023 | lists 0.9 to 1.1 |
> | Workflow | 23Q4, November 2023 | lists 0.9.2 to 1.0 |
>
> For example: https://specs.govstack.global/registries/1-version-history
>
> 1. Are 23Q4 and 2.0 the same Digital Registries release?
> 2. For each of the eight, which version should a reader or a procurement document cite as the
>    latest, and by which label?
>
> _Drafted with help from an AI assistant; I checked the observations._

## 3. Licences for six repositories

Where to file: one issue in `GovStackWorkingGroup/govstack-process`, listing all six, or one in
each repository. OLN records: `govstack`, `govstack-specification-governance`, `govstack-ai-skills`.

**Title:** Add licences to govstack-process, specification-framework, govstack-registry,
transition-specs, cfr-architecture and govstack-skills

> `specifications` and `testing-webapp` carry Apache-2.0. On 4 December 2026, GitHub detected no
> licence for these six public repositories:
>
> - https://github.com/GovStackWorkingGroup/govstack-process
> - https://github.com/GovStackWorkingGroup/specification-framework
> - https://github.com/GovStackWorkingGroup/govstack-registry
> - https://github.com/GovStackWorkingGroup/transition-specs
> - https://github.com/GovStackWorkingGroup/cfr-architecture
> - https://github.com/GovStackWorkingGroup/govstack-skills
>
> Without a licence, others can read these but cannot safely reuse or quote them. This matters
> most for the framework and process documents that define how specifications are written, and
> for the agent skills. Could each get a licence, presumably the one `specifications` uses?
>
> _Drafted with help from an AI assistant; I checked the observations._

## 4. Does "closed" on ARCH-ADR-7 mean accepted, and where is the meta-specification?

Where to file: `GovStackWorkingGroup/specification-framework`.
OLN records: `govstack-specification-governance`, `govstack-working-groups`.

**Title:** Status of ARCH-ADR-7, and the location of the meta-specification

> ARCH-ADR-7, at
> https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/ADR/ARCH-ADR-7.md,
> is marked `closed`. Its decision outcome chooses core and extension modules and records
> amendments agreed by the Architecture Working Group on 2026-11-25. ARCH-ADR-5 and ARCH-TDR-1 are
> marked `proposed`.
>
> 1. Does `closed` mean the decision is accepted and in force?
> 2. The README of https://github.com/GovStackWorkingGroup/govstack-registry points to the rules
>    in a "meta-specification" repository. Where is it?
> 3. The registry's folders for proposals, releases and obsoletions held only placeholders on 4
>    December 2026. When will releases start to be recorded there?
>
> _Drafted with help from an AI assistant; I checked the observations._

## 5. Should the MCP server offer a write tool to agents, and can it filter by version?

Where to file: GovStack's documentation maintainers. The server is GitBook's hosted one at
https://specs.govstack.global/~gitbook/mcp, so the tool set may be GitBook's choice, not
GovStack's. `govstack-specification-site` holds a shared renderer for the specifications.
OLN record: `govstack-mcp-server-test`.

**Title:** The documentation MCP server's sendFeedback tool, and version-aware search

> I listed what https://specs.govstack.global/~gitbook/mcp offers on 4 December 2026, without
> calling any tool that writes. It offers four tools (`searchDocumentation`, `getPage`,
> `askQuestion` and `sendFeedback`) and no resources or prompts. Search, page reading and
> question answering worked without authentication.
>
> 1. `sendFeedback` writes to GovStack, is not marked read-only, and its description invites an
>    agent to report problems on its own initiative, including unverified reports from a user. Is
>    it meant to be offered to agents? If so, could it be annotated as a write tool, so that
>    clients ask a person first?
> 2. There is no way to choose a specification version. Results can come from an older release
>    or a development space. Could a version filter or a version-aware resource be added?
>
> _Drafted with help from an AI assistant (made by Anthropic, which also makes MCP clients); I
> checked the observations._

## 6. Will GovStack publish a machine-readable version manifest?

Where to file: `GovStackWorkingGroup/govstack-registry`, or `transition-specs`.
OLN records: `govstack-building-blocks`, `govstack-health-relationships`.

**Title:** A published, machine-readable version manifest for specifications

> Tools that cite or check against GovStack specifications need to know which versions exist and
> which is current. Today the only machine-readable list I found is `transition-specs`, which is
> marked for internal use, has no licence, and disagrees with the version-history pages for eight
> building blocks (see the version question filed separately).
>
> Open Care Commons, an independent discussion draft I maintain, found no release tags and no
> version manifest in the specifications repository, so it records version and maturity as
> unknown for each building block:
> https://github.com/mgifford/occ/blob/main/docs/upstream/govstack-provenance.md
>
> Would GovStack publish a licensed manifest, for example one file listing each building block's
> URN, released versions, the latest version and its versioned address? The registry looks like
> the natural home.
>
> _Drafted with help from an AI assistant; I checked the observations._
