# How can revocation propagate across independently operated systems, and what happens to copies made before revocation?

- Record: `individual-data-revocation-propagation`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: ai, synthesis
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the question and its links from the cited public sources; did not answer, verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/individual-data-revocation-propagation/>

## Summary

When a person withdraws a permission, a single operator may be able to stop access, but copies may sit in other systems, backups or downstream services. This question asks how revocation can propagate and what obligations attach to information that was legitimately copied before the change.

## Notes

What exists. Verifiable Credentials mention credential status and revocation registries as part of the surrounding ecosystem, without mandating one mechanism. AuditEvent and Provenance can record some events and lineage. FHIR Consent records a choice but does not provide a propagation protocol.

What is missing. A bounded and inspectable revocation mechanism across independent systems, treatment of backups and derived copies, and a way to tell a person what was revoked and what remains. A revocation that cannot reach a copy is not the same as deletion.

## Sources and positions

- [Consent - FHIR v5.0.0](<https://hl7.org/fhir/consent.html>)
  - A consent resource without a cross-system revocation protocol.
  - Revision: Read 2026-12-16
- [Verifiable Credentials Data Model v2.0](<https://www.w3.org/TR/vc-data-model-2.0/>)
  - Mentions status and revocation registries in the surrounding ecosystem.
  - Revision: Read 2026-12-16
- [Provenance - FHIR v5.0.0](<https://hl7.org/fhir/provenance.html>)
  - Lineage of a resource, not deletion.
  - Revision: Read 2026-12-16

## Related records

- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [w3c-verifiable-credentials-2](<https://mgifford.github.io/oln/records/w3c-verifiable-credentials-2/>)
- [fhir-provenance](<https://mgifford.github.io/oln/records/fhir-provenance/>)
- [fhir-audit-event](<https://mgifford.github.io/oln/records/fhir-audit-event/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)

## Next steps

Collect implementation evidence on revocation latency, coverage and handling of copies. Distinguish revocation from deletion and legal retention.

## Cite this record

Mike Gifford. "How can revocation propagate across independently operated systems, and what happens to copies made before revocation." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/individual-data-revocation-propagation/

Stable identifier: `individual-data-revocation-propagation`
