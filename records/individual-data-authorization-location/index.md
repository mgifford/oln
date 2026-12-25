# How can authorization change independently of where data is stored?

- Record: `individual-data-authorization-location`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the question and its links from the cited public sources; did not answer, verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/individual-data-authorization-location/>

## Summary

Information can be replicated, cached or moved while the authority to use it changes with a relationship, purpose or law. This question asks what a system would need for authorization decisions to follow the current relationship and jurisdiction rather than the location of a copy.

## Notes

What exists. Solid separates storage from applications and uses access control on resources. ODRL can express constraints over an asset. FHIR Consent records a decision. None of these makes an authorization state travel with a copy across independently governed stores.

What is missing. A way to identify the current authority, a way for a new holder to know that an earlier permission ended, and an audit trail that a person can inspect. Data localisation rules can also require that certain information stay in a jurisdiction, which is a separate constraint from authorization.

## Sources and positions

- [Solid Protocol](<https://solidproject.org/TR/protocol>)
  - Storage and access control over external resources.
  - Revision: Read 2026-12-16
- [ODRL Information Model 2.2](<https://www.w3.org/TR/odrl-model/>)
  - Constraints on use of an asset.
  - Revision: Read 2026-12-16

## Related records

- [solid-protocol](<https://mgifford.github.io/oln/records/solid-protocol/>)
- [odrl-information-model](<https://mgifford.github.io/oln/records/odrl-information-model/>)
- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)

## Next steps

Look for implementations that keep authorization state separate from storage location, and for evidence of what happens when a copy is made.

## Cite this record

Mike Gifford. "How can authorization change independently of where data is stored." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/individual-data-authorization-location/

Stable identifier: `individual-data-authorization-location`
