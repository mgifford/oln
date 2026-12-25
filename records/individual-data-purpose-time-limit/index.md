# How can permissions be limited to a purpose, a time period or a care relationship?

- Record: `individual-data-purpose-time-limit`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the question and its links from the cited public sources; did not answer, verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/individual-data-purpose-time-limit/>

## Summary

A permission that never expires or is not tied to a purpose becomes broader than the relationship that justified it. This question asks how purpose, time and relationship limits can be expressed and enforced without assuming one legal basis or one vendor.

## Notes

What exists. ODRL has constraints, including temporal and purpose-style restrictions in profiles, and a language for permission, prohibition and duty. FHIR Consent can record a decision, but purpose and time are not by themselves enforcement. A care relationship can change while a copy remains.

What is missing. A portable way to state the limit, a way for a relying party to check it, and evidence that the limit is honoured after the relationship ends. Consent is not the only legal basis for processing; statutory obligations and professional retention can require that some information be kept.

## Sources and positions

- [ODRL Information Model 2.2](<https://www.w3.org/TR/odrl-model/>)
  - Permission, prohibition, duty and constraints.
  - Revision: Read 2026-12-16
- [Consent - FHIR v5.0.0](<https://hl7.org/fhir/consent.html>)
  - A resource for a consent decision.
  - Revision: Read 2026-12-16

## Related records

- [odrl-information-model](<https://mgifford.github.io/oln/records/odrl-information-model/>)
- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)
- [openehr-data-sovereignty-fit](<https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>)

## Next steps

Find one published policy that limits a permission by purpose and time, then test whether a receiving system could check the limit.

## Cite this record

Mike Gifford. "How can permissions be limited to a purpose, a time period or a care relationship." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/individual-data-purpose-time-limit/

Stable identifier: `individual-data-purpose-time-limit`
