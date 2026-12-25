# SMART App Launch 2.2.0 (STU 2.2): client authorization for FHIR apps

- Record: `smart-app-launch`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the public specification page; did not independently implement or verify it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/smart-app-launch/>

## Summary

SMART App Launch is an HL7 implementation guide at version 2.2.0, STU 2.2, based on FHIR R4 and described as compatible with FHIR releases from DSTU2 onward. It specifies how a user-facing client discovers a server's authorization capabilities and obtains scoped access through standalone and EHR launch patterns, plus backend services. It governs app authorization, not the underlying consent policy or legal authority.

## Notes

What it specifies. The guide describes discovery of server authorization capabilities at .well-known/smart-configuration relative to a FHIR server base URL, standalone and EHR launch patterns, authorization code and token requests, scopes and launch context, backend services, token introspection and client authentication. The page states that the publication is based on FHIR R4 and is compatible with any version of FHIR from DSTU2 onward.

What it does not specify (OLN reading). It does not define a person's consent, a legal basis for processing, a cross-system permission-revocation protocol, identity proofing or a trust framework between institutions. Scopes describe what an app may request; they are not a complete account of what a person or law allows.

Policy or enforcement. It is an authorization protocol. A server may issue a token within a scope, but the policy deciding whether that scope should be available sits outside the guide.

Identity and trust. It relies on OAuth client identity, tokens and launch context. It does not establish that a token holder is the person whose record is accessed.

Boundaries and relations. FHIR Consent expresses a decision about uses and disclosures; AuditEvent records events; SMART App Launch governs how an app gets and uses an access token. Implementing more than one does not automatically produce distributed authorization or meaningful revocation.

Implementation evidence. OLN cites the specification page only. No live launch, token-flow test or server conformance test is recorded here.

## Claims

### The SMART App Launch overview page identifies version 2.2.0 (STU 2.2), based on FHIR R4, and says the guide is compatible with FHIR from DSTU2 onward.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The guide says a server publishes authorization endpoint URLs and supported features at .well-known/smart-configuration, and defines standalone and EHR launch patterns.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Overview - SMART App Launch v2.2.0](<https://hl7.org/fhir/smart-app-launch/>)
  - Implementation guide overview, version 2.2.0, STU 2.2, based on FHIR R4.
  - Revision: v2.2.0

## Related records

- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [fhir-audit-event](<https://mgifford.github.io/oln/records/fhir-audit-event/>)
- [health-international-patient-summary](<https://mgifford.github.io/oln/records/health-international-patient-summary/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)
- [gdhf-2026-digital-health-wallets](<https://mgifford.github.io/oln/records/gdhf-2026-digital-health-wallets/>)

## Cite this record

Mike Gifford. "SMART App Launch 2.2.0 (STU 2.2): client authorization for FHIR apps." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/smart-app-launch/

Stable identifier: `smart-app-launch`
