# W3C ODRL Information Model 2.2: expressing usage policies

- Record: `odrl-information-model`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the public specification page; did not independently implement or verify it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/odrl-information-model/>

## Summary

The W3C Open Digital Rights Language (ODRL) Information Model 2.2 is a W3C Recommendation dated 15 February 2018. It provides an information model and vocabulary for expressing permissions, prohibitions and duties about the use of content and services, with parties, assets, actions, constraints, conflict strategies and profiles. It is a policy expression language, not an enforcement or authorization mechanism.

## Notes

What it specifies. ODRL 2.2 is a policy expression language with an information model, vocabulary and encoding mechanisms for statements about the usage of content and services. The model defines parties, assets, actions, constraints, permission, prohibition and duty rules, policy inheritance, conflict strategies and profiles.

What it does not specify (OLN reading). It does not define how a policy is enforced, how a consent is revoked across systems, how a party's identity is proved, how a request is authorised at runtime, or how a policy maps to a particular health consent or data-protection law. A policy expression can be ignored by a system that does not implement it.

Policy or enforcement. It represents policy. Enforcement, logging and revocation propagation are outside the model.

Identity and trust. Parties and their roles are part of the model, but identity proofing and trust anchors are not.

Boundaries and relations. ODRL can express constraints over an asset, including time and purpose in a profile. FHIR Consent is a health-specific resource; Verifiable Credentials express claims by issuers; Solid separates storage from applications. No combination of these specifications alone is a complete distributed authorization system.

Implementation evidence. OLN cites the specification only. No policy engine, profile mapping or enforcement test is recorded here.

## Claims

### ODRL Information Model 2.2 is a W3C Recommendation published on 15 February 2018.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The ODRL Information Model describes a policy expression language for statements about the usage of content and services, with parties, assets, actions and constraints.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The model includes Permission, Prohibition and Duty rule classes and a conflict strategy.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [ODRL Information Model 2.2](<https://www.w3.org/TR/odrl-model/>)
  - W3C Recommendation, 15 February 2018.
  - Revision: 2.2 (2018-02-15)

## Related records

- [fhir-consent](<https://mgifford.github.io/oln/records/fhir-consent/>)
- [w3c-verifiable-credentials-2](<https://mgifford.github.io/oln/records/w3c-verifiable-credentials-2/>)
- [solid-protocol](<https://mgifford.github.io/oln/records/solid-protocol/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)
- [indigenous-data-governance-standards](<https://mgifford.github.io/oln/records/indigenous-data-governance-standards/>)

## Cite this record

Mike Gifford. "W3C ODRL Information Model 2.2: expressing usage policies." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/odrl-information-model/

Stable identifier: `odrl-information-model`
