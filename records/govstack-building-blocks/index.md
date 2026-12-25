# GovStack building blocks: specifications, versions and self-assessed software (December 2026)

- Record: `govstack-building-blocks`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: Claude Code (Claude): parsed the metadata, version histories and compliance list, compared them, and drafted the record and its relations. It did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 test-entry clarification; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-building-blocks/>

## Summary

A map of GovStack's fourteen building block specifications on 4 December 2026: each one's upstream identifier, owning working group, current version and repository, and the software providers have self-assessed against it. Specifications and software are kept apart, and a product listed against a specification was assessed by its own provider, which is not certification. Most assessments are against 2023 versions. The current version of a specification is not always clear: for seven building blocks GovStack's own metadata and its published version-history pages label the latest version differently. The underlying compliance list also contains two apparent test entries, "Test Entry" and "Test Software"; this map does not treat them as software products, so the number of groups in the raw list is not the number of named products.

## Notes

How to read this map. A building block specification is a document; software is a product that may meet it. This record keeps them apart. The specification side comes from GovStack's transition metadata, which gives identifiers, owners and versions, and from the published version-history pages, which say what has been released. The software side comes from the testing service's compliance list, where providers assess their own products. A relation below, such as 'DHIS2 v41 tested against Digital Registries 23Q4', records that a self-assessment exists. It does not say the software complies.

The fourteen building block specifications, as GovStack's transition metadata records them, with what each published version-history page says: Cloud Infrastructure (govstack:spec:bb:cloud-infrastructure; Cloud Infrastructure working group; 1.0.1, February 2026; version-history page: the same; repository bb-cloud-infrastructure-hosting); Consent (govstack:spec:bb:consent; Cross-Functional Identity working group; 1.3, December 2025; version-history page: the same; repository bb-consent); Digital Registries (govstack:spec:bb:registries; Digital Registries and Registration working group; 23Q4, November 2023; version-history page: calls 23Q4 version 2.0 and also lists 3.0.0-alpha from June 2026; repository bb-digital-registries); e-Marketplace (govstack:spec:bb:emarketplace; eMarketplace working group; 23Q4, November 2023; version-history page: lists only 0.1; repository bb-emarketplace); e-Signature (govstack:spec:bb:esignature; Cross-Functional Identity working group; 1.1, December 2025; version-history page: the same; repository bb-esignature); GIS (govstack:spec:bb:gis; GIS working group; 23Q4, June 2024; version-history page: lists 0.1 to 0.4; repository bb-gis); Identity (govstack:spec:bb:identity; Cross-Functional Identity working group; 2.0, December 2025; version-history page: the same; repository bb-identity); Information Mediator (govstack:spec:bb:information-mediator; Information Mediator working group; 1.1.0, February 2026; version-history page: lists 1.1.1 as the latest; repository bb-information-mediator); Messaging (govstack:spec:bb:messaging; Messaging working group; 23Q4.1, March 2024; version-history page: lists 0.9 and 1.0; repository bb-messaging); Payments (govstack:spec:bb:payments; Payments working group; 3.0, December 2025; version-history page: the same; repository bb-payments); Registration (govstack:spec:bb:registration; Digital Registries and Registration working group; 23Q4, October 2024; version-history page: lists 0.7 to 1.0; repository bb-registration); Scheduler (govstack:spec:bb:scheduler; Scheduler working group; 23Q4, November 2023; version-history page: lists 0.9 to 1.1; repository bb-scheduler); Wallet (govstack:spec:bb:wallet; Cross-Functional Identity working group; 1.2.0, May 2026; version-history page: the same; repository bb-wallet); Workflow (govstack:spec:bb:workflow; Workflow working group; 23Q4, November 2023; version-history page: lists 0.9.2 to 1.0; repository bb-workflow).

Other specifications. The current release also has Architecture and Cross-Functional Requirements (version history 1.0.0, previously 23Q4, then 2.0.0 and 2.1.0), and the 26Q1 release notes name CFR Architecture as a new release. Security Requirements and the AI Readiness Guide are each at 1.0.0 RC. Repositories such as bb-adapter, bb-analytics and bb-file-management hold building blocks that are not in a release; recent activity in them says nothing about their maturity.

Self-assessed software. The compliance list had 54 entries for 32 products on 4 December 2026. Levels are reported separately for deployment, requirement specification and API compliance; every entry reported deployment level 1, 29 reported a requirement specification level, and 2 reported an API level. Several specifications have newer versions than the one assessed, so an entry may describe an older version of both the software and the specification. The list included two placeholder entries, 'Test Entry' and 'Test Software', which suggests it is not curated for publication.

Editorial reading, not a source claim. 'Current version' is not one fact here. The metadata and the version-history pages use different labels for the same release (23Q4 against 2.0, for example) and sometimes disagree. OLN should record both the label and the versioned address when it cites a specification. OLN should also ask GovStack for a published, machine-readable version manifest, which Open Care Commons has also found missing.

## Claims

### GovStack's transition metadata gives each building block specification a URN (for example govstack:spec:bb:identity), an owning working group (for example govstack:wg:cfid) and a list of versions with the latest marked.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### For seven building blocks (Digital Registries, e-Marketplace, GIS, Messaging, Registration, Scheduler and Workflow) GovStack's transition metadata gives the latest version as a 2023 or 2024 quarterly label, while the published version-history pages list numbered versions. For Information Mediator the metadata's latest is 1.1.0 and the version-history page's is 1.1.1.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 4 December 2026 the testing service listed 54 self-assessments of 32 products. Among them: DHIS2 v41 against Digital Registries 23Q4 (requirement specification level 2), openIMIS v2410 against Digital Registries 23Q4 (level 1, API level 1), OpenFn v2 against Workflow 23Q4 (level 1), OpenCRVS against Registration 23Q4 (level 1), OpenSPP against Digital Registries and GIS 23Q4 (level 2), MOSIP 1.2.0.1 against Identity 23Q4.1 (level 1), X-Road 7.7.0 against Information Mediator 1.1 (level 2) and RapidPro 8.0.1 against Messaging 23Q4.1 (level 2).

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### 46 of the 54 self-assessments were against the 23Q4 or 23Q4.1 version of a specification. Two API compliance results were reported, both for openIMIS. Two entries were named 'Test Entry' and 'Test Software'.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [transition-specs](<https://github.com/GovStackWorkingGroup/transition-specs>)
  - A temporary repository, 'meant for internal use', that holds a metadata.yml for each building block: name, URN, owning working group, repository and the list of versions with the latest marked. No licence file. The only machine-readable version list found.
  - Revision: Commit 4e34c78 (2026-10-06)
- [Building Blocks](<https://specs.govstack.global/overview/development/technical-specifications/building-blocks>)
  - The fourteen building blocks in the current release.
  - Revision: Read 2026-12-04
- [Identity: 1 Version History](<https://specs.govstack.global/identity/1-version-history>)
  - Versions 1.0.1 (February 2024), 1.1.0 or 23Q4 (October 2024), 1.1.1 or 23Q4.1 (November 2024) and 2.0 (December 2025). Each building block has a page like this; all fourteen were read the same day.
  - Revision: Read 2026-12-04
- [Information Mediator: 1 Version History](<https://specs.govstack.global/information-mediator/1-version-history>)
  - Lists 1.0.0 RC1, 1.0.0 (previously 23Q4), 1.1.0 and 1.1.1.
  - Revision: Read 2026-12-04
- [Digital Registries: 1 Version History](<https://specs.govstack.global/registries/1-version-history>)
  - Lists 1.0 (May 2023), 2.0 (previously 23Q4, November 2023) and 3.0.0-alpha (June 2026).
  - Revision: Read 2026-12-04
- [GovStack testing: compliance list (JSON)](<https://api.testing.govstack.global/compliance/list>)
  - Each entry gives the software and version, the building block and version it was assessed against, a status code, the submission date, and levels for deployment, requirement specification and API compliance, with -1 where a level was not assessed.
  - Revision: 54 entries, read 2026-12-04
- [GovStack testing: Software Requirements Compliance](<https://testing.govstack.global/en/requirements>)
  - Describes the assessments as self-assessments by software providers.
  - Revision: Read 2026-12-04
- [GovStackWorkingGroup on GitHub](<https://github.com/GovStackWorkingGroup>)
  - Repositories for candidate building blocks not yet in a release, such as bb-adapter, bb-analytics, bb-file-management and bb-cms, sit beside the published ones. Their status is not stated in the listing.
  - Revision: 81 public repositories, listed 2026-12-04

## Related records

- [govstack](<https://mgifford.github.io/oln/records/govstack/>)
- [govstack-specification-governance](<https://mgifford.github.io/oln/records/govstack-specification-governance/>)
- [govstack-health-relationships](<https://mgifford.github.io/oln/records/govstack-health-relationships/>)
- [openimis](<https://mgifford.github.io/oln/records/openimis/>)

## Next steps

Ask GovStack what the compliance list's status codes mean, and whether 23Q4 and 2.0 are the same Digital Registries release. Check the version-history pages again once the transition metadata moves to the specification repositories. Add relations for MOSIP, OpenCRVS, OpenSPP, X-Road and RapidPro once their own addresses have been verified from the drafting environment. Consider a staged update to the approved openIMIS record adding its self-assessment.

## Cite this record

Mike Gifford. "GovStack building blocks: specifications, versions and self-assessed software (December 2026)." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-building-blocks/

Stable identifier: `govstack-building-blocks`
