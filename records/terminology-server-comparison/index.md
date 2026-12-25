# OCL and Snowstorm: complementary terminology servers, not interchangeable

- Record: `terminology-server-comparison`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-11
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/terminology-server-comparison/>

## Summary

OCL and Snowstorm are complementary, not interchangeable. OCL is a general collaborative dictionary and mapping platform with FHIR R4B operations ($lookup, $validate-code, $expand, $translate) but no SNOMED ECL or $subsumes. Snowstorm is SNOMED-native, with FHIR R4 terminology, ECL v2.0, $subsumes and ConceptMap translate, multiple editions and authoring support. Both are open source. No evidence was found of a direct OCL-Snowstorm production integration, though a community report says Bahmni has used both separately.

## Notes

The comparison should start with the job, not the feature list. If the job is "manage a national dictionary, map local terms, publish releases", OCL is the closer fit. If the job is "serve SNOMED CT with ECL, subsumption and multiple editions", Snowstorm is the closer fit. If the job is "provide FHIR terminology operations for a clinical application", both can do part of it, and the exact operations decide.

What is not established. There is no evidence that OCL and Snowstorm are integrated with each other in production. A community report says Bahmni used both separately. That is integration into one application, not server-to-server integration. OCC should not assume that deploying both creates a combined service without an adapter.

Operational cost. OCL needs PostgreSQL and Elasticsearch; Snowstorm needs Java and Elasticsearch. Two servers mean two upgrade cycles, two backup policies and two content-licence reviews. A two-server architecture needs a measured benefit, not a capability checklist.

## Claims

### OCL and Snowstorm do not have feature parity: the OCL QA CapabilityStatement declares FHIR 4.0.1 and $lookup, $validate-code, $expand and $translate but not $subsumes or ECL; Snowstorm documents FHIR R4, $lookup, $validate-code, $expand, $subsumes and ConceptMap translate, and implements ECL v2.0.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### No evidence was found of a direct OCL-Snowstorm production integration; a community report says Bahmni used both separately, not that the two servers were integrated with each other.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OCL is stronger for collaborative dictionary management, mapping and governance; Snowstorm is stronger for SNOMED CT semantics, ECL and authoring. Requiring both is an architectural choice, not a demonstrated necessity.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Announcing the OCL FHIR Core (beta)](<https://openconceptlab.org/blog/ocl-fhir-core-beta>)
  - OCL FHIR Core supports CRUD for CodeSystem, ValueSet and ConceptMap and the $lookup, $validate-code, $expand and $translate operations. It does not claim $subsumes.
  - Revision: read 2026-12-04
- [OCL FHIR implementation guide](<https://openconceptlab.github.io/ocl-fhir-ig/>)
  - The current OCL FHIR IG is R4B.
  - Revision: read 2026-12-04
- [IHTSDO/snowstorm](<https://github.com/IHTSDO/snowstorm>)
  - Snowstorm has a FHIR R4 terminology API and a specialist SNOMED CT API, supports ECL v2.0, multiple extensions and national editions, and powers the SNOMED Browser and Authoring Platform.
  - Revision: read 2026-12-04
- [Using the Snowstorm FHIR API](<https://github.com/IHTSDO/snowstorm/blob/master/docs/using-the-fhir-api.md>)
  - Documents lookup, validate-code, subsumes, expand and ConceptMap translate, plus LOINC and ICD-10/CM imports.
  - Revision: read 2026-12-04
- [OpenMRS Talk: free public terminology server for FHIR CDSS testing](<https://talk.openmrs.org/t/can-i-set-up-my-own-free-public-terminology-server-for-testing-fhir-compatible-cdss-integration/45537/2>)
  - A community answer says OCL supports much of the FHIR R4B terminology services spec but not SNOMED-specific features such as ECL, while Snowstorm is the SNOMED-focused option.
  - Revision: read 2026-12-04
- [OpenMRS Talk: SNOMED-CT as a source](<https://talk.openmrs.org/t/snomed-ct-as-a-source/37489/8>)
  - A community post says Bahmni has integrated both OCL (through the OCL Subscription module) and a SNOMED terminology service over FHIR, and can point at a Snowstorm server.
  - Revision: read 2026-12-04
- [OCC software catalogue](<https://github.com/mgifford/occ/blob/main/data/software.json>)
  - OCC lists OCL and Snowstorm separately as candidate terminology services, with OCL MPL-2.0 and Snowstorm Apache-2.0.
  - Revision: read 2026-12-04
- [OCL FHIR CapabilityStatement (QA)](<https://fhir.qa.openconceptlab.org/fhir/metadata>)
  - The QA CapabilityStatement declares FHIR 4.0.1 and CodeSystem lookup/validate-code, ValueSet validate-code/expand and ConceptMap translate; no subsumes. Metadata is public; content requests returned 403 anonymously.
  - Revision: read 2026-12-04

## Related records

- [ocl-open-concept-lab](<https://mgifford.github.io/oln/records/ocl-open-concept-lab/>)
- [ocl-terminology-toolkit](<https://mgifford.github.io/oln/records/ocl-terminology-toolkit/>)
- [ocl-online-services](<https://mgifford.github.io/oln/records/ocl-online-services/>)
- [snomed-snowstorm](<https://mgifford.github.io/oln/records/snomed-snowstorm/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [ciel](<https://mgifford.github.io/oln/records/ciel/>)
- [occ-terminology-architecture](<https://mgifford.github.io/oln/records/occ-terminology-architecture/>)
- [terminology-content-licensing](<https://mgifford.github.io/oln/records/terminology-content-licensing/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)

## Next steps

Run the same five FHIR operations against a public OCL instance and a public Snowstorm instance and record the results. Ask Bahmni how it selects between OCL and Snowstorm. Build a small decision table for OCC with the actual operations each clinical workflow needs.

## Cite this record

Mike Gifford. "OCL and Snowstorm: complementary terminology servers, not interchangeable." Mike Gifford \| Open Learning Network, 2026-12-11. https://mgifford.github.io/oln/records/terminology-server-comparison/

Stable identifier: `terminology-server-comparison`
