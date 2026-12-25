# GovStack working groups, participation roles and decision rights

- Record: `govstack-working-groups`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public pages and repository files, drafted the record and distinguished settled from proposed rules; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Removed stale branch language during the 2026-12-08 A3 review; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-working-groups/>

## Summary

GovStack's working groups own the specifications, and the Technical Community page defines observer, contributor, working member and chair roles, with some groups inactive. The authority question is covered by govstack-specification-governance; this record adds the group structure, ARCH-ADR-5 and ARCH-ADR-7, the 1.0/2.0/2.1 history and the 2.2.0 gap.

## Notes

Scope. The upstream \`govstack-specification-governance\` record covers which surface is authoritative for a released specification, what has been released, identifiers and publication stages. This record is the working-group and decision-rights companion; it does not repeat that authority analysis.

Working groups. The Technical Community page lists the groups that own specifications: Architecture; Cross-Functional ID Infrastructure (Identity, Wallet, E-Signature, Consent); File Management; Implementation Playbook; Information Mediator and Workflow; Payments; Registries and Registration; and UX/UI. At the time of reading, Analytics, Implementation Playbook and UX/UI were marked inactive, while the others were active with stated meeting rhythms from weekly to monthly. The page defines four roles: Observer (no requirements, always open), Contributor (suggests edits and joins discussions after a form or onboarding call), Working Member (active in calls and votes on decisions, approved or nominated), and Facilitator or Chair (appointed by the community). It says meeting links are shared only with approved contributors and that working groups may open or close participation as deliverables change.

Where the normative text lives. The public documentation at specs.govstack.global is the reading surface. The \`GovStackWorkingGroup/specifications\` repository is a GitBook source repository with 314 files, most of them images, licensed Apache-2.0; its last push was 2026-10-19. The newer \`GovStackWorkingGroup/specification-framework\` repository was created 2026-09-08, defaults to the \`development\` branch, has six open issues, and GitHub detects no licence. Its \`metadata.yml\` declares version \`1.0-draft\`, marks it latest, and leaves the release date blank. Its README describes the repository as containing what a GovStack specification and requirement are and a model to build and use them.

What is settled and what is proposed. The requirements chapter is explicitly a draft: it says the requirement status model it describes is proposed in ARCH-ADR-5 and 'has not yet been decided by the Architecture Committee', and that its interaction classifier is new and undiscussed. ARCH-ADR-5, dated 2026-10-12, is marked \`proposed\`. ARCH-ADR-7, on organising a specification into a core and extensions, is marked \`closed\`; its decision outcome records a choice of core-plus-extension modules, amended by the Architecture Working Group on its call of 2026-11-25. ARCH-TDR-1, on declaring capabilities and linking functionalities to them, is marked \`proposed\`. So the repository contains a mix of settled decisions, proposals and drafts, and the public docs do not always say which is which.

Version history. The architecture version-history page lists 1.0.0 (previously 23Q4) on 2023-11-15, 2.0.0 on 2026-02-27 and 2.1.0 on 2026-03-13. The architecture page itself displays 2.2.0. The 2.2.0 release date and changes are not on the version-history page read; this is documentation lag, not evidence that 2.2.0 does not exist.

What the process looks like, from the documents. A requirement begins as a draft, becomes a candidate when authors submit it for review, is accepted by the working group and receives the next free number, and becomes published in a released specification. A published requirement is never withdrawn, only deprecated, and its number is never reused. Releases use semantic versioning on the whole specification, with a major release required for a breaking change and a migration note expected. A separate proposal would guarantee that the set of REQUIRED obligations does not change within a major version, and would require a change that breaks either implementers or dependents to trigger a major release. None of these rules is presented as final: the versioning chapter is a proposal with eight open questions for the Architecture Working Group.

What is not documented. The pages read do not state voting quorum, how a working-group decision is appealed, how a national profile or extension is recognised by GovStack, how a retired specification is archived, or how implementation evidence is weighed against a proposed change. They also do not show a public register of specification changes with the implementation evidence behind them. Those gaps matter for procurement: a buyer needs to know which document version is authoritative and what a change will mean for a contract.

OLN's assessment. Governance is unusually open in its artifacts: requirements, decision records, meeting rhythms and membership roles are public. It is less open in its decision rights: the framework that would make requirement status and versioning predictable is still a draft, and the group that owns the playbook is marked inactive while the playbook remains a primary procurement guide. The practical consequence is that a government should pin the specification version it relies on and ask GovStack to confirm the status of the framework rules, rather than treating the published docs as a settled standard.

## Claims

### GovStack publishes working-group membership roles (Observer, Contributor, Working Member, Facilitator or Chair) and marks some working groups inactive.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The specification-framework repository is at metadata version 1.0-draft with no release date, its requirements chapter is marked draft, and its status model is a proposed decision record.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### ARCH-ADR-7 records a decision to organise specifications into a core and extensions, amended by the Architecture Working Group on 2026-11-25.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The architecture page displays 2.2.0 while the architecture version-history page lists 2.1.0 as the latest entry.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The specifications repository is Apache-2.0; GitHub detects no licence in the specification-framework repository.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [GovStack Technical Community](<https://govstack.global/govstack-technical-community/>)
  - Lists the working groups, their status and meeting rhythm, the four participation roles, and the rules for joining; marks Analytics, Implementation Playbook and UX/UI as inactive.
  - Revision: Checked 2026-12-04
- [GovStack Specification Framework repository](<https://github.com/GovStackWorkingGroup/specification-framework>)
  - Repository for the specification and requirement model; default branch development, six open issues, no licence detected by GitHub, created 2026-09-08.
  - Revision: development branch; GitHub API metadata read 2026-12-04
- [Specification Framework metadata](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/metadata.yml>)
  - Declares name, abstract, repository, owner group and version 1.0-draft, marks that version latest, and leaves release\_date empty.
  - Revision: development branch; checked 2026-12-04
- [Specification Framework: Requirements chapter](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/chapters/requirements.md>)
  - Marked status draft; says the requirement status model is proposed in ARCH-ADR-5 and not yet decided by the Architecture Committee, and that the interaction classifier is undiscussed.
  - Revision: development branch; checked 2026-12-04
- [ARCH-ADR-5: Separate a requirement's obligation level from its lifecycle status](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/ADR/ARCH-ADR-5.md>)
  - Status proposed, dated 2026-10-12; argues that REQUIRED/RECOMMENDED and DRAFT/DEPRECATED mix two dimensions and should be separate fields.
  - Revision: development branch; checked 2026-12-04
- [ARCH-ADR-7: Organise a specification's functionalities into a core and extensions](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/ADR/ARCH-ADR-7.md>)
  - Status closed; decision outcome chooses core and extension modules and records amendments agreed by the Architecture Working Group on 2026-11-25.
  - Revision: development branch; checked 2026-12-04
- [Architecture: version history](<https://specs.govstack.global/architecture/1-version-history>)
  - Lists 1.0.0 (2023-11-15), 2.0.0 (2026-02-27) and 2.1.0 (2026-03-13) as the notable architecture versions.
  - Revision: Checked 2026-12-04
- [GovStack specifications repository](<https://github.com/GovStackWorkingGroup/specifications>)
  - Working repository for the specifications; Apache-2.0 licence, created 2022-03-09, last push 2026-10-19, mostly GitBook content and images.
  - Revision: main branch; GitHub API metadata read 2026-12-04

## Related records

- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [govstack-lifecycle](<https://mgifford.github.io/oln/records/govstack-lifecycle/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-standards-feedback-question](<https://mgifford.github.io/oln/records/govstack-standards-feedback-question/>)

## Next steps

Ask GovStack for the working-group charters, voting and quorum rules, the status of ARCH-ADR-5, and the 2.2.0 release note. Ask whether a national profile or extension has yet been recognised, and how implementation evidence is recorded against a specification change. Reconcile with the existing \`govstack-specification-governance\` record (GovSpecs 2.0 process, registry and authority) and keep only the working-group and decision-rights material that adds to it.

## Cite this record

Mike Gifford. "GovStack working groups, participation roles and decision rights." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-working-groups/

Stable identifier: `govstack-working-groups`
