# SNOMED CT Global Patient Set: free worldwide identifiers under CC BY-ND 4.0

- Record: `snomed-global-patient-set`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/snomed-global-patient-set/>

## Summary

The SNOMED CT Global Patient Set (GPS) is a free, worldwide distribution of SNOMED CT identifiers, fully specified names, preferred terms and active status. It is licensed CC BY-ND 4.0, needs neither membership nor an affiliate licence, and since March 2026 covers all International Edition content, but it excludes relationships, hierarchies, translations, maps, reference sets and extensions. It is intended for cross-border and low-resource use as opaque codes, not as a substitute for full SNOMED CT.

## Notes

The GPS is the most misunderstood SNOMED artefact. It is free and worldwide, but it is not "SNOMED CT without the fee": it strips the relationships and hierarchies that make SNOMED CT a terminology rather than a list. It is useful for cross-border patient summaries and simple coding, where an identifier and a display name are enough.

The NoDerivatives term is a real constraint. A country cannot take the GPS, add translations or relationships, and redistribute the result as its own GPS-derived product without approval. That is different from CIEL's CC BY 4.0, which allows adaptation with attribution.

OCL Online preloads SNOMED-GPS, which is one reason a project can evaluate SNOMED-coded content without a full SNOMED licence. That does not change the GPS terms.

## Claims

### The GPS gives free worldwide access to every SNOMED CT identifier, fully specified name, preferred term and active status under CC BY-ND 4.0, without relationships, hierarchies, translations, maps, reference sets or extensions.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The GPS needs no SNOMED CT membership or affiliate licence, and since March 2026 covers all International Edition content.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The GPS is not a substitute for full SNOMED CT: it lacks the semantic structure needed for ECL, subsumption and many decision-support uses.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [GPS \| SNOMED International](<https://www.snomed.org/gps>)
  - The GPS is an open, freely accessible collection of SNOMED CT terms: every identifier, fully specified name, preferred term in international English and active/inactive status. It does not include relationships, hierarchies or remaining descriptions. It is CC BY-ND 4.0; modified material may not be distributed without prior approval.
  - Revision: read 2026-12-04
- [SNOMED International significantly expands the scope of the Global Patient Set](<https://www.snomed.org/news/snomed-international-significantly-expands-the-scope-of-the-global-patient-set>)
  - The GPS, first released in 2019, now covers all content in the SNOMED CT International Edition. It excludes the full semantic structure and derivatives including reference sets, maps, extensions and translations. It is designed to complement FHIR and the European Health Data Space.
  - Revision: read 2026-12-04
- [GPS implementation guide: technical application](<https://docs.snomed.org/implementation-guides/gps-implementation-guide/technical-application>)
  - The GPS can be downloaded without SNOMED CT membership or an affiliate licence; it is CC BY-ND 4.0 and is accessed through the GPS site.
  - Revision: read 2026-12-04
- [Licensing \| SNOMED](<https://www.snomed.org/licensing>)
  - Full SNOMED CT in a non-member territory needs an annual licence; the GPS is the free alternative for the limited identifier set.
  - Revision: read 2026-12-04

## Related records

- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [snomed-international](<https://mgifford.github.io/oln/records/snomed-international/>)
- [terminology-content-licensing](<https://mgifford.github.io/oln/records/terminology-content-licensing/>)
- [ocl-online-services](<https://mgifford.github.io/oln/records/ocl-online-services/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)

## Next steps

Download the current GPS release and check the actual file format, identifier coverage and update cadence. Test whether a FHIR ValueSet can be built from GPS codes without relationships. Check SNOMED International's approval process for translations.

## Cite this record

Mike Gifford. "SNOMED CT Global Patient Set: free worldwide identifiers under CC BY-ND 4.0." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/snomed-global-patient-set/

Stable identifier: `snomed-global-patient-set`
