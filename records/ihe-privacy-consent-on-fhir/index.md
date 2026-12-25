# IHE Privacy Consent on FHIR (PCF) 1.1.0: consent and access control for document-sharing exchanges

- Record: `ihe-privacy-consent-on-fhir`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the public specification page; did not independently implement or verify it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/ihe-privacy-consent-on-fhir/>

## Summary

The IHE IT Infrastructure Privacy Consent on FHIR (PCF) profile is version 1.1.0, a publication based on FHIR R4, active as of 23 February 2024. It supports patient privacy consents and access control where a FHIR API is used to access Document Sharing Health Information Exchanges, refining consent handling from MHDS. Its own scope statement says it does not cover all consent use cases, such as consent within an organisation or more advanced consent use cases.

## Notes

What it specifies. The PCF profile provides support for patient privacy consents and access control where a FHIR API is used to access Document Sharing Health Information Exchanges, and refines the consent handling defined in MHDS. Its guide includes an Access Consent transaction \[ITI-108\] and Consent Patterns.

What it does not specify. The guide's scope statement explicitly says it does not intend to cover all consent use cases, such as consent inside one organisation or more advanced consent use cases. It is not a general cross-jurisdiction authorization framework, and it does not by itself prove identity or settle legal validity.

Policy or enforcement. The profile defines actors, transactions and content that exchange consent information. Enforcement remains the responsibility of the systems and policy decisions that use the profile.

Identity and trust. The profile is based on FHIR R4 and the IHE actor model. It does not supply a cross-border identity trust anchor.

Boundaries and relations. FHIR Consent is the underlying resource; PCF narrows it to a document-sharing exchange context. It complements AuditEvent and Provenance, which record events and lineage.

Implementation evidence. OLN cites the profile guide only. No transaction test, actor conformance test or deployment is recorded here.

## Claims

### The PCF home page identifies version 1.1.0, based on FHIR R4, active as of 23 February 2024.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The profile says it supports patient privacy consents and access control where a FHIR API is used to access Document Sharing Health Information Exchanges, refining consent handling in MHDS.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The profile's scope statement says it does not intend to cover all consent use cases, such as consent within an organisation or more advanced consent use cases.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Privacy Consent on FHIR (PCF) v1.1.0](<https://profiles.ihe.net/ITI/PCF/>)
  - Profile home page, version 1.1.0, based on FHIR R4, active as of 2024-02-23.
  - Revision: v1.1.0

## Related records

- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [fhir-audit-event](<https://mgifford.github.io/oln/records/fhir-audit-event/>)
- [fhir-provenance](<https://mgifford.github.io/oln/records/fhir-provenance/>)
- [health-international-patient-summary](<https://mgifford.github.io/oln/records/health-international-patient-summary/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)

## Cite this record

Mike Gifford. "IHE Privacy Consent on FHIR (PCF) 1.1.0: consent and access control for document-sharing exchanges." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/ihe-privacy-consent-on-fhir/

Stable identifier: `ihe-privacy-consent-on-fhir`
