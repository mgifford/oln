# HL7 FHIR Consent (R5): a resource for recording a consumer's choices

- Record: `fhir-consent`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the public specification page; did not independently implement or verify it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/fhir-consent/>

## Summary

The HL7 FHIR Consent resource is part of FHIR R5 5.0.0, where the page labels it Trial Use at maturity level 2. It provides a record of a healthcare consumer's choices, or choices made on their behalf by a third party, that permits or denies identified uses or disclosures. The resource is a data model for expressing a consent decision; it does not by itself enforce that decision across systems.

## Notes

What it specifies. The Consent resource carries a record of a healthcare consumer's choices, or choices made on their behalf by a third party, which permits or denies identified handling of information. The R5 page is labelled Trial Use, maturity level 2.

What it does not specify (OLN reading, not a source claim). The resource does not define a distributed enforcement protocol, a cross-system revocation mechanism, legal validity in any jurisdiction, identity proofing or a trust anchor. It expresses a decision or permission; other systems decide whether to honour it and how to audit that.

Policy or enforcement. It represents policy. The page does not claim to enforce access control; enforcement and audit belong to the systems and workflows that use the resource.

Identity and trust. Consent references actors and patients through FHIR references. It does not define how a person's identity is established or how a relying party establishes trust in the recording system.

Boundaries and relations. IHE's Privacy Consent on FHIR profile uses FHIR Consent for a narrower document-sharing exchange scope. SMART App Launch addresses app authorization and ODRL addresses policy expression; neither replaces Consent or solves distributed revocation.

Implementation evidence. This record cites the specification only. OLN holds no independent evidence here that a particular deployment enforces Consent faithfully. The page reports Trial Use maturity 2, which is a publication status rather than an implementation measure.

## Claims

### The Consent page is part of FHIR R5 5.0.0 and is labelled Trial Use with maturity level 2.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The page describes Consent as a record of a healthcare consumer's choices, or choices made on their behalf by a third party, which permits or denies identified actions.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Consent - FHIR v5.0.0](<https://hl7.org/fhir/consent.html>)
  - Resource page, labelled Trial Use with maturity level 2.
  - Revision: FHIR R5 5.0.0

## Related records

- [ihe-privacy-consent-on-fhir](<https://mgifford.github.io/oln/records/ihe-privacy-consent-on-fhir/>)
- [smart-app-launch](<https://mgifford.github.io/oln/records/smart-app-launch/>)
- [odrl-information-model](<https://mgifford.github.io/oln/records/odrl-information-model/>)
- [w3c-verifiable-credentials-2](<https://mgifford.github.io/oln/records/w3c-verifiable-credentials-2/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)
- [health-international-patient-summary](<https://mgifford.github.io/oln/records/health-international-patient-summary/>)

## Cite this record

Mike Gifford. "HL7 FHIR Consent (R5): a resource for recording a consumer's choices." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/fhir-consent/

Stable identifier: `fhir-consent`
