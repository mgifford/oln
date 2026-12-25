# W3C Verifiable Credentials Data Model 2.0: claims, issuers, holders and verifiers

- Record: `w3c-verifiable-credentials-2`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the public specification page; did not independently implement or verify it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/w3c-verifiable-credentials-2/>

## Summary

The W3C Verifiable Credentials Data Model 2.0 is a W3C Recommendation dated 15 May 2025. It defines an extensible data model for verifiable credentials, how they can be secured from tampering, and a three-party ecosystem of issuers, holders and verifiers. It discusses identifiers, verification material and status information such as revocation registries, but does not mandate a single revocation service or trust framework.

## Notes

What it specifies. A verifiable credential expresses a set of claims made by an issuer, such as a licence or certificate. The data model describes the credential, its securing against tampering, and the issuer, holder and verifier roles. It also covers identifiers, verification material, credential status, schemas, privacy, internationalisation and accessibility considerations.

What it does not specify (OLN reading). It does not mandate one revocation registry or mechanism, a legal trust framework, a universal issuer directory, retention rules, or how a credential's claims map to a health consent or an ongoing care relationship. A credential can be valid and still not authorise the access a holder wants.

Policy or enforcement. It describes claims and their verification. It is not an access-control protocol; a verifier still decides what a verified credential permits.

Identity and trust. Trust is placed in an issuer and in verification material. The model does not guarantee that an issuer is authorised to make a claim in a particular jurisdiction.

Boundaries and relations. ODRL can express usage policies; FHIR Consent records a health decision; SMART App Launch authorises an app. Credentials can carry evidence of role or relationship, but none of these alone provides distributed revocation or continuity of authorization.

Implementation evidence. OLN cites the recommendation only. No issuer, holder or verifier implementation is tested here.

## Claims

### Verifiable Credentials Data Model 2.0 is a W3C Recommendation published on 15 May 2025.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The specification describes a three-party ecosystem of issuers, holders and verifiers and a data model for claims secured against tampering.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The specification mentions revocation registries and credential status as part of the surrounding ecosystem, without mandating one revocation mechanism.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Verifiable Credentials Data Model v2.0](<https://www.w3.org/TR/vc-data-model-2.0/>)
  - W3C Recommendation, 15 May 2025.
  - Revision: 2.0 (2025-05-15)

## Related records

- [odrl-information-model](<https://mgifford.github.io/oln/records/odrl-information-model/>)
- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [fhir-audit-event](<https://mgifford.github.io/oln/records/fhir-audit-event/>)
- [solid-protocol](<https://mgifford.github.io/oln/records/solid-protocol/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)
- [indigenous-data-governance-standards](<https://mgifford.github.io/oln/records/indigenous-data-governance-standards/>)

## Cite this record

Mike Gifford. "W3C Verifiable Credentials Data Model 2.0: claims, issuers, holders and verifiers." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/w3c-verifiable-credentials-2/

Stable identifier: `w3c-verifiable-credentials-2`
