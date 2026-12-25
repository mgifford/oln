# Can OCC's terminology layer be met by OCL, Snowstorm, or both?

- Record: `occ-terminology-architecture`
- Type: question
- Review: human-reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/occ-terminology-architecture/>

## Summary

OCC's terminology block requires a FHIR terminology service with $lookup, $validate-code and $expand, and lists OCL and Snowstorm as candidates. OCL meets those plus $translate but lacks $subsumes and ECL; Snowstorm meets those plus $subsumes and ECL but is SNOMED-centric. OCC's catalogue does not list CIEL, OpenMRS, OpenSRP or OpenHIE, and OCL's hosted API now requires authentication. The claim that both servers are required is an architectural hypothesis, not an evaluated finding.

## Notes

The OCC assumption is a division of labour: openEHR for the record, FHIR for exchange, SNOMED CT for meaning, OCL for terminology management and Snowstorm for specialised SNOMED services. The division is plausible, but the evidence for requiring both servers is thin.

What the evidence supports:
\- OCL is the stronger collaborative dictionary and mapping tool, and it is the natural home for CIEL/OpenMRS-style content.
\- Snowstorm is the stronger SNOMED CT server for ECL, subsumption and authoring.
\- OCL's FHIR Core is beta/R4B and lacks $subsumes; Snowstorm has $subsumes and ECL but is not a general dictionary manager.
\- OCL Online is no longer an anonymous public API; an OCC deployment must plan for accounts, quotas or self-hosting.

What challenges OCC:
\- The catalogue omits CIEL, OpenMRS, OpenSRP and OpenHIE, which are central to the LMIC/HIE contexts OCC claims to serve.
\- "Both OCL and Snowstorm" doubles the operational footprint (PostgreSQL/Elasticsearch for OCL; Java/Elasticsearch for Snowstorm) without a demonstrated workflow that needs both.
\- Content licences, not server licences, decide whether a country can use SNOMED CT, GPS or CIEL. OCC should make that a first-class adoption constraint.

Recommended framing: treat OCL and Snowstorm as alternative or complementary candidates, not a required pair. Start with the operations the clinical workflow actually needs; add the second server only when a named workflow cannot be met.

## Claims

### OCC's terminology block requires $lookup, $validate-code and $expand. OCL supports those plus $translate; Snowstorm supports those plus $subsumes and ECL. Neither has full parity with the other.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OCC's software catalogue lists OCL and Snowstorm but not CIEL, OpenMRS, OpenSRP or OpenHIE, which are material to LMIC, EMR and HIE contexts.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The claim that OCC needs both OCL and Snowstorm is an unverified architectural hypothesis; the operational cost and functional overlap have not been measured.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OCL's hosted API requires authentication and paid plans, so an OCC assumption of a free public OCL endpoint is not supported.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Open Care Commons](<https://github.com/mgifford/occ>)
  - OCC is a discussion draft v0.3. It makes openEHR the required clinical information foundation, uses FHIR for exchange, and treats OCL and Snowstorm as candidate terminology services. It says it is not an official initiative of any referenced organisation.
  - Revision: read 2026-12-04
- [OCC building blocks](<https://github.com/mgifford/occ/blob/main/data/blocks.json>)
  - The terminology block requires FHIR $lookup, $validate-code and $expand, pinned SNOMED CT editions and extensions, and content licensing. It lists OCL and Snowstorm as software.
  - Revision: read 2026-12-04
- [OCC software catalogue](<https://github.com/mgifford/occ/blob/main/data/software.json>)
  - OCC lists OCL (MPL-2.0) and Snowstorm (Apache-2.0) as candidate terminology services with no conformance evaluation. It lists EHRbase, DHIS2 and other components, but not CIEL, OpenMRS, OpenSRP or OpenHIE.
  - Revision: read 2026-12-04
- [Announcing the OCL FHIR Core (beta)](<https://openconceptlab.org/blog/ocl-fhir-core-beta>)
  - OCL supports $lookup, $validate-code, $expand and $translate; no $subsumes or ECL.
  - Revision: read 2026-12-04
- [IHTSDO/snowstorm](<https://github.com/IHTSDO/snowstorm>)
  - Snowstorm supports FHIR R4 terminology, ECL v2.0, $subsumes and ConceptMap translate.
  - Revision: read 2026-12-04
- [Pricing \| Open Concept Lab](<https://openconceptlab.org/pricing>)
  - OCL Online plans and API limits; the API is authenticated and paid plans add capacity.
  - Revision: read 2026-12-04
- [CIEL terminology \| Digital Public Goods Alliance](<https://app.digitalpublicgoods.net/a/11053>)
  - CIEL is a CC BY 4.0 dictionary used by OpenMRS and LMIC implementations, absent from OCC's catalogue.
  - Revision: read 2026-12-04
- [OpenHIE Clinical Terminology Services](<https://ohie.org/practice-area/clinical-terminology/>)
  - OpenHIE has a clinical terminology practice area and terminology service workflows, but OCC's catalogue does not list OpenHIE.
  - Revision: read 2026-12-04

## Related records

- [ocl-open-concept-lab](<https://mgifford.github.io/oln/records/ocl-open-concept-lab/>)
- [ocl-terminology-toolkit](<https://mgifford.github.io/oln/records/ocl-terminology-toolkit/>)
- [ocl-online-services](<https://mgifford.github.io/oln/records/ocl-online-services/>)
- [snomed-snowstorm](<https://mgifford.github.io/oln/records/snomed-snowstorm/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [ciel](<https://mgifford.github.io/oln/records/ciel/>)
- [ehrbase](<https://mgifford.github.io/oln/records/ehrbase/>)
- [terminology-server-comparison](<https://mgifford.github.io/oln/records/terminology-server-comparison/>)
- [terminology-content-licensing](<https://mgifford.github.io/oln/records/terminology-content-licensing/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)
- [govstack-lifecycle](<https://mgifford.github.io/oln/records/govstack-lifecycle/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)

## Next steps

Run the OCC terminology block against both candidates with the same five FHIR operations. Add CIEL/OpenMRS/OpenHIE to the OCC catalogue or explain their exclusion. Measure the operational cost of one versus two servers. Ask OCC maintainers which clinical workflow requires both.

## Cite this record

Mike Gifford. "Can OCC's terminology layer be met by OCL, Snowstorm, or both." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/occ-terminology-architecture/

Stable identifier: `occ-terminology-architecture`
