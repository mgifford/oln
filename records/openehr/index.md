# openEHR: an open clinical information model, separate from exchange and terminology

- Record: `openehr`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/openehr/>

## Summary

openEHR is an open specification for a lifelong, person-centred clinical information model, built from archetypes and templates and implemented by repositories such as EHRbase. It is a model, not an exchange format or a terminology: FHIR handles exchange and SNOMED CT/LOINC/ICD supply meanings. openEHR specifications are CC BY-ND 3.0 and archetypes CC BY-SA, so the model is open to use but not to modified redistribution as an openEHR specification.

## Notes

openEHR is often described as a "standard" and then compared with FHIR as if they were alternatives. They are not the same layer: openEHR defines a persistent clinical information model; FHIR defines resources and exchange. A system can use both, as Sparked does with AUCDI archetypes and AU Core FHIR profiles.

The licence is open but not unrestricted. Specifications are CC BY-ND 3.0; archetypes are CC BY-SA. A vendor can implement the specification, but cannot republish a modified specification as openEHR. That is similar to the W3C document model.

OCC makes openEHR the required foundation. That is a defensible architectural choice, but it is a choice: other systems start from FHIR resources or from a relational EMR. The OLN record should document the trade-off, not present openEHR as the only possible foundation.

## Claims

### openEHR is a clinical information model and specification, not an exchange format or a terminology; FHIR, SNOMED CT, LOINC and ICD serve different layers.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### openEHR specifications are published under CC BY-ND 3.0, while archetypes use CC BY-SA; the model can be implemented freely but modified specifications cannot be redistributed as openEHR specifications.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [openEHR International](<https://openehr.org/>)
  - openEHR describes itself as an open specification for health information models, with a focus on a lifelong, person-centred record and separate clinical models.
  - Revision: read 2026-12-04
- [openEHR specifications](<https://specifications.openehr.org/>)
  - The specifications are published by openEHR International; the site carries an IP and licensing section.
  - Revision: read 2026-12-04
- [openEHR CDS, Guidelines and Planning Examples](<https://specifications.openehr.org/releases/PROC/Release-1.7.0/process_examples.html>)
  - The specification page states a Creative Commons Attribution-NoDerivs 3.0 Unported licence for the document.
  - Revision: read 2026-12-04
- [ehrbase/ehrbase](<https://github.com/ehrbase/ehrbase>)
  - EHRbase is an Apache-2.0 open-source openEHR server, a reference implementation of the model.
  - Revision: read 2026-12-04
- [openEHR licensing changes policy (community consultation)](<https://discourse.openehr.org/t/community-consultation-openehr-licensing-changes-policy/11688/5>)
  - The openEHR Foundation says it uses Creative Commons licences: CC BY-SA for archetypes and CC BY-ND for specifications and other technical documentation.
  - Revision: read 2026-12-04

## Related records

- [ehrbase](<https://mgifford.github.io/oln/records/ehrbase/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [openehr-data-sovereignty-fit](<https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [occ-terminology-architecture](<https://mgifford.github.io/oln/records/occ-terminology-architecture/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)

## Next steps

Read the openEHR licensing policy and the current specification release. Compare the openEHR archetype/terminology binding mechanism with FHIR TerminologyBinding. Test EHRbase with a small template and external terminology server.

## Cite this record

Mike Gifford. "openEHR: an open clinical information model, separate from exchange and terminology." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/openehr/

Stable identifier: `openehr`
