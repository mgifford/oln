# How can implementation evidence feed back into GovStack specifications, and what happens to conformance when upstream changes?

- Record: `govstack-standards-feedback-question`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public sources, drafted the question record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-standards-feedback-question/>

## Summary

GovStack has public feedback channels: working groups, GitHub repositories, decision records and a playbook issue backlog. It also versions specifications and, in a draft proposal, would deprecate requirements before retiring them. What is not documented is how operational evidence from a government deployment is collected, weighed and turned into a specification change, or what happens to a conformance claim when upstream software or a specification changes.

## Notes

The channels. Working groups own specifications and meet on a published rhythm. Repositories accept issues and pull requests. The framework repository has decision records. The playbook version history points to an issue backlog. The specification-use page and the versioning proposal describe deprecation and migration notes.

What is missing. A documented route from an implementation finding to a proposed change; a public record of which findings were accepted, rejected or deferred and why; a rule for how a government reports a problem; and a rule for what happens to a conformance listing when the software, a dependency or the specification changes. The versioning proposal is explicit that a new major version of the cross-functional requirements does not break a building block until the building block adopts it, but it does not say how a listed product is re-assessed.

Why it matters. Continuous learning requires that operational evidence changes the standard, not only the deployment. If the feedback loop is informal, the same problems recur across countries and the specification drifts from practice.

What evidence would answer it. A published change with the implementation evidence that caused it; a documented intake route for government findings; a re-assessment rule for listings; and a public register of deferred findings. Until then, the loop is a set of channels, not a demonstrated mechanism.

## Sources and positions

- [GovStack Technical Community](<https://govstack.global/govstack-technical-community/>)
  - Lists the working groups, their status and the participation roles.
  - Revision: Checked 2026-12-04
- [Specification Framework: Versioning and Change Documentation](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/chapters/versioning_and_change_documentation.md>)
  - Proposes deprecation, migration notes, changelogs and a two-sided compatibility rule.
  - Revision: development branch; checked 2026-12-04
- [ARCH-ADR-7: Core and extensions](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/ADR/ARCH-ADR-7.md>)
  - Shows a working-group decision with a dated outcome, an example of the decision channel.
  - Revision: development branch; checked 2026-12-04
- [Architecture: version history](<https://specs.govstack.global/architecture/1-version-history>)
  - Records the architecture releases and their dates.
  - Revision: Checked 2026-12-04
- [GovSpecs 2.0 Strategy (2025-2027)](<https://govstack.global/news/govspecs-2-0-strategy-2025-2027-a-blueprint-for-future-ready-digital-public-services/>)
  - Sets the 2025-2027 agenda, including AI-readiness from 2026.
  - Revision: Published 2025-08-19; checked 2026-12-04

## Related records

- [govstack-working-groups](<https://mgifford.github.io/oln/records/govstack-working-groups/>)
- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-upstream-contribution-question](<https://mgifford.github.io/oln/records/govstack-upstream-contribution-question/>)
- [govstack-total-cost-question](<https://mgifford.github.io/oln/records/govstack-total-cost-question/>)
- [govstack-requirements-traceability-question](<https://mgifford.github.io/oln/records/govstack-requirements-traceability-question/>)

## Next steps

Ask GovStack for an example of an implementation finding that changed a specification. Ask how a listing is re-assessed after a specification or software change. Read the playbook issue backlog for unresolved implementation findings.

## Cite this record

Mike Gifford. "How can implementation evidence feed back into GovStack specifications, and what happens to conformance when upstream changes." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-standards-feedback-question/

Stable identifier: `govstack-standards-feedback-question`
