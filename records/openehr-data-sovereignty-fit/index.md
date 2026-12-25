# openEHR as a substrate for Indigenous data authority: a first fit test

- Record: `openehr-data-sovereignty-fit`
- Type: resource
- Review: human-reviewed
- Verification: partially-verified
- Learning views: domain
- Captured: 2026-11-30
- Updated: 2026-11-30
- AI assistance: DeepSeek Harness (deepseek-flash): drafting
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>

## Summary

openEHR provides strong provenance and versioning: imported data can carry a feeder audit, committed changes carry audit details and contributions, and objects are versioned. It models access control as an EHR-wide settings object, but the rules and consent it contains are supplied by the implementation. Collective authority and benefit are governance requirements the specification does not model.

## Claims

### openEHR carries provenance: imported data can carry a feeder audit, committed change carries audit details and contributions, and objects are versioned.

- Claim review: unreviewed by none recorded, not dated
- Supports — [standard](<https://specifications.openehr.org/releases/RM/latest/common.html>): FEEDER\_AUDIT records the originating and feeder systems for imported data; AUDIT\_DETAILS records committal; change control versions each object.
  - Limitation: A specification: it defines structures, not whether an implementation uses them.
- Supports — [standard](<https://specifications.openehr.org/releases/RM/latest/ehr.html>): Contributions document change-sets and compositions are versioned.
  - Limitation: A specification.

### openEHR models access control as an EHR-wide settings object; the rules and consent it contains are supplied by the implementation, not the specification.

- Claim review: unreviewed by none recorded, not dated
- Supports — [standard](<https://specifications.openehr.org/releases/RM/latest/ehr.html>): EHR\_ACCESS is described as an object containing access control settings for the record.
  - Limitation: The specification provides the container; the policy content is implementation-defined.

### CARE Authority to Control and OCAP ownership and control are collective governance requirements; openEHR has no concept of a Nation or community as the data authority.

- Claim review: unreviewed by none recorded, not dated
- Supports — [standard](<https://www.gida-global.org/careprinciples>): 'Authority to Control' is one of the four CARE principles.
  - Limitation: Principles, not an enforceable standard.
- Supports — [practice-guidance](<https://fnigc.ca/ocap-training/>): Ownership and control are two of the four OCAP principles for First Nations data in Canada.
  - Limitation: A Canadian First Nations framework; other Nations have their own protocols.

### AQL makes cross-record and historical queries technically easy; whether a query is permitted is a policy decision the query language does not make.

- Claim review: unreviewed by none recorded, not dated
- Supports — [standard](<https://specifications.openehr.org/releases/QUERY/latest/AQL.html>): AQL is a declarative query language over archetype data, including historical versions.
  - Limitation: A query language has no notion of permission or purpose.
- Supports — [standard](<https://www.gida-global.org/careprinciples>): CARE asks who benefits and who authorises use, questions AQL cannot answer.
  - Limitation: Principles, not an enforceable standard.

## Sources and positions

- [openEHR EHR Information Model](<https://specifications.openehr.org/releases/RM/latest/ehr.html>)
  - Defines EHR\_ACCESS as an access-control settings object, Contributions as change-set audits, and versioned compositions. GEHR requirements included medico-legal traceability, audit and secondary uses.
- [openEHR Common Information Model](<https://specifications.openehr.org/releases/RM/latest/common.html>)
  - Defines FEEDER\_AUDIT for data received from other systems, AUDIT\_DETAILS and contributions for committal, attestations, and versioning semantics.
- [openEHR Archetype Query Language (AQL)](<https://specifications.openehr.org/releases/QUERY/latest/AQL.html>)
  - Declarative queries over archetype-based data, including historical versions. It says nothing about who is permitted to ask.
- [CARE Principles for Indigenous Data Governance](<https://www.gida-global.org/careprinciples>)
  - Collective Benefit, Authority to Control, Responsibility and Ethics.
- [First Nations principles of OCAP®](<https://fnigc.ca/ocap-training/>)
  - Ownership, Control, Access and Possession for First Nations data in Canada.

## Related records

- [openehr-indigenous-lineage](<https://mgifford.github.io/oln/records/openehr-indigenous-lineage/>)
- [indigenous-data-rights-foundations](<https://mgifford.github.io/oln/records/indigenous-data-rights-foundations/>)
- [openehr-indigenous-data-sovereignty-question](<https://mgifford.github.io/oln/records/openehr-indigenous-data-sovereignty-question/>)
- [indigenous-health-data-evaluation-question](<https://mgifford.github.io/oln/records/indigenous-health-data-evaluation-question/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)

## Cite this record

Mike Gifford. "openEHR as a substrate for Indigenous data authority: a first fit test." Mike Gifford \| Open Learning Network, 2026-11-30. https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/

Stable identifier: `openehr-data-sovereignty-fit`
