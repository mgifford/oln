# Snowstorm: an Apache-2.0 SNOMED CT terminology server with FHIR R4 and ECL

- Record: `snomed-snowstorm`
- Type: project
- Review: human-reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/snomed-snowstorm/>

## Summary

Snowstorm is SNOMED International's open-source terminology server, built on Elasticsearch. It exposes an HL7 FHIR R4 terminology API and a specialist SNOMED CT API, supports ECL v2.0, multiple extensions and languages, and powers the SNOMED Browser and Authoring Platform. It is Apache-2.0 and has no commercial support from SNOMED International; support is community-based. A separate Apache-2.0 MCP server exposes lookup, validation, expansion and subsumption tools.

## Notes

Snowstorm is not a general dictionary manager. Its centre is SNOMED CT: branches, RF2 imports, ECL, extensions and authoring. It can host LOINC and ICD-10/CM, but it is not a collaborative mapping workbench in the way OCL is.

FHIR and MCP. The FHIR API is the recommended integration path and implements R4 terminology. The MCP server is a separate project, Apache-2.0, and exposes a subset of tools; its tool list includes $subsumes but not $translate. That is a server-level difference, not proof that the FHIR API lacks translate: the FHIR docs include ConceptMap translate.

Deployment. Snowstorm needs Elasticsearch and Java; it is a heavier operational component than a simple REST service. The README points to Docker and configuration guides. No performance or cost test was run.

## Claims

### Snowstorm is Apache-2.0; SNOMED International does not offer commercial support for it and directs users to community support.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Snowstorm implements the HL7 FHIR R4 terminology module and a specialist SNOMED CT API, supports ECL v2.0, multiple extensions and national editions, and can import LOINC, ICD-10 and ICD-10-CM.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The separate Snowstorm MCP server is Apache-2.0 and exposes lookup, validate-code, expand and subsumes tools; no translate tool is listed.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [IHTSDO/snowstorm](<https://github.com/IHTSDO/snowstorm>)
  - Snowstorm is "an open source terminology server with special support for SNOMED CT", built on Elasticsearch. It has a FHIR API implementing the Terminology Module and a specialist SNOMED CT API. It powers the SNOMED Browser (International Edition and around 14 national editions) and the Authoring Platform. Apache-2.0; no commercial support.
  - Revision: read 2026-12-04
- [Snowstorm LICENSE.md](<https://github.com/IHTSDO/snowstorm/blob/master/LICENSE.md>)
  - The repository licence is the Apache License 2.0.
  - Revision: read 2026-12-04
- [Using the Snowstorm FHIR API](<https://github.com/IHTSDO/snowstorm/blob/master/docs/using-the-fhir-api.md>)
  - The FHIR API implements the terminology module, R4. It supports CodeSystem lookup, validate-code, subsumes, ValueSet expand/validate-code and ConceptMap translate, and can import LOINC, ICD-10 and ICD-10-CM.
  - Revision: read 2026-12-04
- [IHTSDO/snowstorm-mcp-server](<https://github.com/IHTSDO/snowstorm-mcp-server>)
  - An Apache-2.0 MCP server for querying SNOMED CT through Snowstorm or Snowstorm Lite. Tools include snomed\_expand, snomed\_lookup, snomed\_validate\_code and snomed\_subsumes.
  - Revision: read 2026-12-04

## Related records

- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [snomed-international](<https://mgifford.github.io/oln/records/snomed-international/>)
- [snomed-global-patient-set](<https://mgifford.github.io/oln/records/snomed-global-patient-set/>)
- [terminology-server-comparison](<https://mgifford.github.io/oln/records/terminology-server-comparison/>)
- [occ-terminology-architecture](<https://mgifford.github.io/oln/records/occ-terminology-architecture/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)

## Next steps

Fetch a Snowstorm CapabilityStatement from a public instance and compare the exact operations. Test ECL and $subsumes against a small SNOMED edition. Check the licence and content terms needed to load a national extension.

## Cite this record

Mike Gifford. "Snowstorm: an Apache-2.0 SNOMED CT terminology server with FHIR R4 and ECL." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/snomed-snowstorm/

Stable identifier: `snomed-snowstorm`
