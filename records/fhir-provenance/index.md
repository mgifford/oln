# HL7 FHIR Provenance (R5): lineage of a resource

- Record: `fhir-provenance`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the public specification page; did not independently implement or verify it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/fhir-provenance/>

## Summary

The HL7 FHIR Provenance resource is part of FHIR R5 5.0.0, labelled Trial Use at maturity level 4. It describes entities and processes involved in producing, using or acting on a resource. It records lineage; it does not by itself establish that the record is complete, trusted or retained.

## Notes

What it specifies. Provenance is a FHIR resource that describes entities and processes involved in producing, using or acting on a resource. The R5 page labels it Trial Use, maturity level 4.

What it does not specify (OLN reading). It does not guarantee completeness, independent attestation, tamper-evidence, retention, access rules for the provenance record, or a mapping between provenance records across independently operated systems.

Policy or enforcement. Provenance records who or what was involved. It does not decide whether an action was authorised; a consent decision, policy engine or legal rule may sit elsewhere.

Identity and trust. Provenance references agents and entities, but does not proof their identity or establish a trust anchor. A relying party still needs a trust model.

Boundaries and relations. AuditEvent records events; Provenance records lineage of a resource. W3C Verifiable Credentials express claims made by an issuer; Solid separates data storage from application access. None of these alone gives a portable, revocable and auditable permission across jurisdictions.

Implementation evidence. OLN cites the specification page only. No provenance registry, verification test or cross-system reconciliation is recorded here.

## Claims

### The Provenance page is part of FHIR R5 5.0.0 and is labelled Trial Use with maturity level 4.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The page describes Provenance as a record that describes entities and processes involved in producing, using or acting on a resource.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Provenance - FHIR v5.0.0](<https://hl7.org/fhir/provenance.html>)
  - Resource page, labelled Trial Use with maturity level 4.
  - Revision: FHIR R5 5.0.0

## Related records

- [fhir-audit-event](<https://mgifford.github.io/oln/records/fhir-audit-event/>)
- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [solid-protocol](<https://mgifford.github.io/oln/records/solid-protocol/>)
- [w3c-verifiable-credentials-2](<https://mgifford.github.io/oln/records/w3c-verifiable-credentials-2/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)

## Cite this record

Mike Gifford. "HL7 FHIR Provenance (R5): lineage of a resource." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/fhir-provenance/

Stable identifier: `fhir-provenance`
