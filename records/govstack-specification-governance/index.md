# How GovStack decides what is authoritative: publication tracks, the registry and the move to GovSpecs 2.0

- Record: `govstack-specification-governance`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: Claude Code (Claude): read the repositories and pages listed, compared them, and drafted the record. It did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-specification-governance/>

## Summary

GovStack is moving its specifications to a new model, GovSpecs 2.0, under a 2025-2027 strategy. The rules for that move are drafts: a process with five publication stages from proposal to obsolete, a registry of identifiers and decisions, a specification framework with three decision records, and a temporary repository of per-specification metadata. On 4 December 2026 the registry's decision folders were empty, the draft process and framework were not yet at the published addresses their metadata gives, and GovStack's own files disagreed on the registry's name, the process repository's name and a decision's status. This record sets out which source is authoritative for what while that is settled.

## Notes

Why this matters to OLN. OLN cites GovStack and must not overstate what is current or decided. In a transition, several GovStack files describe the same thing differently. This record says which to trust for what, as of 4 December 2026. Each source keeps its own position above.

What is authoritative for what. For the text of a released specification: the versioned page on specs.govstack.global. For what has been released: each specification's version-history page, until the registry records releases. For identifiers (URNs and working group ids): the transition metadata, marked temporary, and the registry's working group and team files. For how publications move between stages: the draft process, a draft. For the rules on writing requirements under GovSpecs 2.0: the draft framework and its decision records, of which one is closed and two are proposed. For anything an agent skill says about these: the source file it points to, since the skills lag the sources.

The publication stages. A new publication starts as a proposal and needs the Technical Committee's decision. A major version skips the proposal and goes straight to draft. Drafts carry a -draft suffix, release candidates an -rc suffix and a review, and a release has no suffix and is marked latest; the Editorial Committee publishes it and merges its record. Obsoleting a publication is a Technical Committee decision with its own record. Nothing in the registry yet records any of these steps.

What changes under the new model. The proposed decisions separate a requirement's obligation level (required or recommended) from its lifecycle status (draft, candidate, accepted, withdrawn, published, deprecated). They split a specification into a core and extensions, so software can claim the core plus named extensions. And they declare capabilities and link functionalities to them. For anyone mapping software to specifications, the core-and-extension split matters most: a claim of conformance would name the extensions it covers.

Editorial reading, not a source claim. GovStack is building the right machinery for authority: identifiers, recorded decisions, stages and a registry that never edits a merged record. That is close to how OLN itself works. Until the machinery is in use, a careful reader has to triangulate between version-history pages, temporary metadata and drafts. OLN should not resolve those differences on GovStack's behalf; it should report them and ask.

## Claims

### GovStack's draft process defines five stages for a publication: proposal (an issue, decided by the Technical Committee), draft (a -draft version), release candidate (an -rc version, reviewed), released (no suffix, marked latest, published by the Editorial Committee) and obsolete (an obsoletion record decided by the Technical Committee).

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 4 December 2026 GovStack's registry listed working groups and teams, but its folders for proposal, release and obsoletion decisions held only placeholders.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's own files disagreed on 4 December 2026: the draft process calls the registry govstack-records while the repository is govstack-registry; the registry points to a meta-specification that could not be found; and the agent skills describe ARCH-ADR-7 as proposed while the decision record says it is closed.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The draft process (1.1-draft) and specification framework (1.0-draft) were marked latest in their metadata, but the published addresses their metadata gives returned 404 on 4 December 2026.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [GovSpecs 2.0 Strategy (2025-2027): A Blueprint for Future-Ready Digital Public Services](<https://govstack.global/news/govspecs-2-0-strategy-2025-2027-a-blueprint-for-future-ready-digital-public-services/>)
  - Announces GovSpecs 2.0 as a refined framework of building block specifications, with aims including more specifications, service design guides, implementation guides for regulatory contexts such as eIDAS, more compliant software in GovMarket including open-source digital public goods, and AI-readiness features from 2026. Links a strategy PDF that was not read.
  - Revision: Read 2026-12-04
- [govstack-process](<https://github.com/GovStackWorkingGroup/govstack-process>)
  - The draft GovStack Process: publications, publication tracks, records, namespaces, working groups and the technical community. Owned by the Technical Committee. Its metadata gives version 1.1-draft but a URL suffix of /process/1.0-draft, and neither address resolved on the published site. No licence file.
  - Revision: Commit b12ef0e (2026-11-18); metadata version 1.1-draft
- [specification-framework](<https://github.com/GovStackWorkingGroup/specification-framework>)
  - The draft framework for writing specifications and requirements, with three decision records: ARCH-ADR-5 (separate a requirement's obligation level from its lifecycle status; proposed, 12 October 2026), ARCH-ADR-7 (organise functionalities into a core and extensions; closed, 22 November 2026) and ARCH-TDR-1 (declare capabilities and link functionalities to them; proposed, 22 November 2026). Its published address did not resolve. No licence file.
  - Revision: Commit 216ec56 (2026-12-02); metadata version 1.0-draft
- [govstack-registry](<https://github.com/GovStackWorkingGroup/govstack-registry>)
  - Records the identifiers GovStack has issued and the decisions taken about its publications: 13 working groups, 3 teams, a persons file, and folders for proposals, releases and obsoletions. Every record folder held only a placeholder. Its README points to the rules in a 'meta-specification' repository and address; the address returned 404 and no repository of that name was in the organisation. No licence file.
  - Revision: Commit 82e6659 (2026-10-06)
- [transition-specs](<https://github.com/GovStackWorkingGroup/transition-specs>)
  - A temporary repository, 'meant for internal use', holding metadata.yml for each building block during the move to the new format. No licence file.
  - Revision: Commit 4e34c78 (2026-10-06)
- [cfr-architecture](<https://github.com/GovStackWorkingGroup/cfr-architecture>)
  - The Cross-Functional Requirements and architecture, split out of the older architecture specification; the 26Q1 release notes name CFR Architecture as a new release. No licence file.
  - Revision: Commit aed3da4 (2026-06-09)
- [govstack-specification-site](<https://github.com/GovStackWorkingGroup/govstack-specification-site>)
  - A new renderer for the specifications, Apache-2.0, alongside the GitBook site that publishes them today.
  - Revision: Commit 433ede1 (2026-11-30)
- [26Q1 release notes](<https://specs.govstack.global/overview/development/release-notes/23q4>)
  - Announces the 2025Q4-2026Q1 publication cycle, with CFR Architecture as a new release. The page's address still ends in 23q4.
  - Revision: Read 2026-12-04

## Related records

- [govstack](<https://mgifford.github.io/oln/records/govstack/>)
- [govstack-building-blocks](<https://mgifford.github.io/oln/records/govstack-building-blocks/>)
- [govstack-ai-skills](<https://mgifford.github.io/oln/records/govstack-ai-skills/>)

## Next steps

Ask GovStack whether 'closed' on ARCH-ADR-7 means accepted, where the meta-specification lives, and when the registry will start recording releases. Read the GovSpecs 2.0 strategy PDF. Recheck the draft addresses after the next release. Track govstack-process and specification-framework with check-sources so a change is noticed without rereading.

## Cite this record

Mike Gifford. "How GovStack decides what is authoritative: publication tracks, the registry and the move to GovSpecs 2.0." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-specification-governance/

Stable identifier: `govstack-specification-governance`
