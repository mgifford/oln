# How can information remain available to an individual throughout their lifetime while permissions to access it change as relationships, institutions and jurisdictions change?

- Record: `individual-data-governance-lifetime`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the question and its links from the cited public sources; did not answer, verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/individual-data-governance-lifetime/>

## Summary

This is the central question of an OLN research thread on individual-centred data governance. A person may receive care in several places over a lifetime, and the relationships, institutions and laws around that information change. Continuity of information does not imply continuity of authorization. The thread is anchored in health examples but asks about a domain-independent problem: how to keep information usable while making permissions specific to purpose, time, relationship and jurisdiction.

## Notes

Why this is a thread. The subquestions cover authorization that is independent of data location, inspection and management of access, purpose and time limits, revocation, copies, delegation, access without devices, accessible controls, cognitive burden, emergency access, conflicting national laws, and collective and Indigenous data sovereignty. Each is a separate question; this record is the thread that relates them.

What exists. Standards already express pieces: FHIR Consent records a choice, AuditEvent records an event, Provenance records lineage, SMART App Launch authorizes an application, ODRL expresses usage policy, Verifiable Credentials express issuer claims, and Solid explores permissioned external storage. None of these alone provides lifetime authorization that changes with relationships across independent systems. IHE PCF explicitly limits its scope to a document-sharing exchange context.

What this is not. OLN is not designing a health authorization framework or a cross-border record exchange. The question is a research and evidence gap, not a product requirement.

## Sources and positions

- [Consent - FHIR v5.0.0](<https://hl7.org/fhir/consent.html>)
  - A health-specific consent resource.
  - Revision: Read 2026-12-16
- [ODRL Information Model 2.2](<https://www.w3.org/TR/odrl-model/>)
  - A general policy expression model.
  - Revision: Read 2026-12-16
- [Solid Protocol](<https://solidproject.org/TR/protocol>)
  - Permissioned access to externally stored data.
  - Revision: Read 2026-12-16

## Related records

- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [fhir-audit-event](<https://mgifford.github.io/oln/records/fhir-audit-event/>)
- [fhir-provenance](<https://mgifford.github.io/oln/records/fhir-provenance/>)
- [smart-app-launch](<https://mgifford.github.io/oln/records/smart-app-launch/>)
- [ihe-privacy-consent-on-fhir](<https://mgifford.github.io/oln/records/ihe-privacy-consent-on-fhir/>)
- [odrl-information-model](<https://mgifford.github.io/oln/records/odrl-information-model/>)
- [w3c-verifiable-credentials-2](<https://mgifford.github.io/oln/records/w3c-verifiable-credentials-2/>)
- [solid-protocol](<https://mgifford.github.io/oln/records/solid-protocol/>)
- [who-global-digital-health-certification-network](<https://mgifford.github.io/oln/records/who-global-digital-health-certification-network/>)
- [health-international-patient-summary](<https://mgifford.github.io/oln/records/health-international-patient-summary/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [openehr-indigenous-data-sovereignty-question](<https://mgifford.github.io/oln/records/openehr-indigenous-data-sovereignty-question/>)

## Next steps

Write one synthesis across the standards records, keep a list of unanswered subquestions, and look for implementation evidence that a permission can be revoked or expire across independently operated systems. Do not turn the thread into a health-specific framework.

## Cite this record

Mike Gifford. "How can information remain available to an individual throughout their lifetime while permissions to access it change as relationships, institutions and jurisdictions change." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/individual-data-governance-lifetime/

Stable identifier: `individual-data-governance-lifetime`
