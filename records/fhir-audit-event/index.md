# HL7 FHIR AuditEvent (R5): a record of an event for privacy, security and operations

- Record: `fhir-audit-event`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the public specification page; did not independently implement or verify it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/fhir-audit-event/>

## Summary

The HL7 FHIR AuditEvent resource is part of FHIR R5 5.0.0, labelled Trial Use at maturity level 4. It records an event relevant to purposes such as operations, privacy, security and maintenance. It is an event record, not an access-control decision or a complete audit infrastructure.

## Notes

What it specifies. AuditEvent is a FHIR resource that records an event relevant to operations, privacy, security, maintenance and related purposes. The R5 page labels it Trial Use, maturity level 4.

What it does not specify (OLN reading). It does not define who may read or change audit records, how long they are retained, whether they are tamper-evident, how events from independently operated systems are aggregated, or whether they are admissible in a legal process.

Policy or enforcement. It records that an event occurred. It is not itself the rule that allowed or denied the event; that policy sits elsewhere.

Identity and trust. The resource can reference agents and entities, but does not establish their identity assurance or the trustworthiness of the logging system.

Boundaries and relations. AuditEvent and FHIR Provenance both record aspects of what happened. Provenance describes entities and processes involved in a resource; AuditEvent records an event. A system can record either, both or neither. Neither guarantees that the record is complete or independently verifiable.

Implementation evidence. OLN cites the specification page only. No audit deployment, retention test or tamper-resistance test is recorded here.

## Claims

### The AuditEvent page is part of FHIR R5 5.0.0 and is labelled Trial Use with maturity level 4.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The page describes AuditEvent as a record of an event relevant for purposes such as operations, privacy, security and maintenance.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [AuditEvent - FHIR v5.0.0](<https://hl7.org/fhir/auditevent.html>)
  - Resource page, labelled Trial Use with maturity level 4.
  - Revision: FHIR R5 5.0.0

## Related records

- [fhir-provenance](<https://mgifford.github.io/oln/records/fhir-provenance/>)
- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [w3c-verifiable-credentials-2](<https://mgifford.github.io/oln/records/w3c-verifiable-credentials-2/>)

## Cite this record

Mike Gifford. "HL7 FHIR AuditEvent (R5): a record of an event for privacy, security and operations." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/fhir-audit-event/

Stable identifier: `fhir-audit-event`
