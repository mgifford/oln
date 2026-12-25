# How can emergency access be authorized and audited without permanently widening access?

- Record: `individual-data-emergency-access`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the question and its links from the cited public sources; did not answer, verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/individual-data-emergency-access/>

## Summary

Emergency care may require access to information before a normal permission can be obtained. This question asks how an emergency override can be bounded, recorded and reviewed so it does not become a lasting exception.

## Notes

What exists. FHIR Consent, AuditEvent and Provenance can record a decision, an event and its lineage. SMART App Launch can authorize an application. None of these alone defines who may invoke an emergency override, what they may see, how long the access lasts or who reviews it. Break-glass access is a common design pattern, but evidence about misuse and review is uneven.

What is missing. A bounded emergency rule, a record of the justification and the reviewer, and a way to ensure that access after the emergency ends is not automatic.

## Sources and positions

- [AuditEvent - FHIR v5.0.0](<https://hl7.org/fhir/auditevent.html>)
  - Can record access events; does not define emergency rules.
  - Revision: Read 2026-12-16
- [ODRL Information Model 2.2](<https://www.w3.org/TR/odrl-model/>)
  - Can express exceptions or prohibitions in a policy, but does not enforce them.
  - Revision: Read 2026-12-16

## Related records

- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [fhir-audit-event](<https://mgifford.github.io/oln/records/fhir-audit-event/>)
- [fhir-provenance](<https://mgifford.github.io/oln/records/fhir-provenance/>)
- [smart-app-launch](<https://mgifford.github.io/oln/records/smart-app-launch/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)

## Next steps

Look for a published emergency-access policy and any audit of its use. Record whether access was time-limited and reviewed.

## Cite this record

Mike Gifford. "How can emergency access be authorized and audited without permanently widening access." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/individual-data-emergency-access/

Stable identifier: `individual-data-emergency-access`
