# The clinical terminology ecosystem: standards, servers and platforms

- Record: `health-terminology-ecosystem`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-27
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- AI assistance: Claude Code (Claude): added Rector (2001) and the OBO Foundry at the maintainer's request and drafted the additions; did not verify or approve them
- Snapshot: `60c914aa8649.6413a23166fb`

Canonical page: <https://mgifford.github.io/oln/records/health-terminology-ecosystem/>

## Summary

The terminology ecosystem separates meanings, models, exchange and applications. LOINC covers laboratory tests and observations; ICD classifies disease for reporting; UCUM defines units; openEHR models clinical data; FHIR exchanges it; OpenHIE specifies HIE components; OpenMRS, DHIS2 and OpenSRP are applications; GovStack supplies reusable government building blocks; the DPGA recognises digital public goods. Their licences differ, and documented integration is uneven.

## Notes

This is a map, not a taxonomy. The useful distinction is by job:

\- Meaning: SNOMED CT (clinical concepts), LOINC (observations), ICD (classification/reporting), UCUM (units), CIEL (interface dictionary). Open biomedical ontologies from the OBO Foundry, such as the Human Disease Ontology and Mondo, also carry meaning (see obo-foundry).
\- Model: openEHR archetypes/templates; FHIR resources/profiles.
\- Exchange: FHIR; OpenHIE architecture and IHE profiles.
\- Application: OpenMRS (EMR), DHIS2 (HMIS), OpenSRP (frontline).
\- Reusable government infrastructure: GovStack building blocks.
\- Recognition: DPGA.

Licences are not uniform. LOINC and UCUM are free but restrictive; ICD-11 is CC BY-ND; openEHR specifications are CC BY-ND and archetypes CC BY-SA; OpenMRS is MPL-2.0; DHIS2 is BSD-3; OpenSRP is Apache-2.0. Most active OBO Foundry ontologies are CC BY or CC0. A "global health stack" that mixes them needs a licence matrix, not a single open-source label.

Integration evidence is uneven. OpenMRS/OCL/CIEL is the strongest documented chain. DHIS2 and OpenHIE have terminology and interoperability documentation. OpenSRP is FHIR-native, but no OCL/SNOMED integration was found. Do not infer integration from architectural compatibility.

Where the boundaries fall. A 2001 paper by A.L. Rector argues that information models, terminologies and inference models overlap, that principled criteria are needed to decide which of them holds each item of information, and that those choices, with their mutual constraints, form an interface that lets work on each proceed independently. The paper outlines criteria and a possible notation for recording the choices. Only its abstract was read.

Editorial reading, not a source claim. This map's split between meaning and model is the interface Rector describes, and it is still not settled: FHIR places meaning mainly in external codes, openEHR in archetype paths with terminology bindings (see fhir-openehr-shared-vocabulary). A licence matrix tells an implementer what they may use; an agreed boundary tells them where each piece of meaning should live.

## Claims

### LOINC covers laboratory/observations, ICD classifies disease for reporting, UCUM defines units, openEHR models clinical data, FHIR exchanges it, OpenHIE specifies HIE components, OpenMRS/DHIS2/OpenSRP are applications, GovStack provides government building blocks, and DPGA recognises digital public goods.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### LOINC and UCUM use custom free-but-restrictive licences; ICD-11 is CC BY-ND 3.0 IGO; openEHR specifications are CC BY-ND 3.0 and archetypes CC BY-SA; OpenMRS is MPL-2.0; DHIS2 is BSD-3-Clause; OpenSRP is Apache-2.0.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Documented integration varies: OpenMRS-OCL-CIEL and DHIS2/OpenHIE terminology links are documented; OpenSRP is FHIR-native but no evidence was found that it uses OCL or SNOMED CT.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Rector (2001) argued that information, terminology and inference models overlap and need principled criteria for allocating information among them, forming an interface that lets work on each proceed independently.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [LOINC License](<https://loinc.org/kb/license/>)
  - LOINC is free to use, copy and distribute with attribution; it forbids changing LOINC content or creating another vocabulary standard from it.
  - Revision: read 2026-12-04
- [ICD-11 License](<https://icd.who.int/docs/icd-api/license/>)
  - ICD-11 is CC BY-ND 3.0 IGO.
  - Revision: moved; read 2026-12-26
- [UCUM License](<https://ucum.org/license>)
  - UCUM is free of charge but forbids derivatives and modification; attribution is required.
  - Revision: read 2026-12-04
- [OpenHIE Clinical Terminology Services](<https://ohie.org/practice-area/clinical-terminology/>)
  - OpenHIE has a clinical terminology practice area, terminology service workflows and a Terminology Clearinghouse; the site is CC BY 4.0.
  - Revision: read 2026-12-04
- [OpenHIE Architecture Specification](<https://ohie.org/architecture-specification/>)
  - OpenHIE specifies a terminology service alongside client, facility and health worker registries, an interoperability layer and a shared health record.
  - Revision: read 2026-12-04
- [OpenMRS](<https://openmrs.org/>)
  - OpenMRS is a global community building electronic medical records; its core is MPL-2.0 and it uses concept dictionaries such as CIEL.
  - Revision: read 2026-12-04
- [DHIS2](<https://dhis2.org/>)
  - DHIS2 is a health information management platform for collection, validation, analysis and reporting; its core is BSD-3-Clause.
  - Revision: read 2026-12-04
- [OpenSRP](<https://opensrp.io/>)
  - OpenSRP describes itself as an open-source, FHIR-native platform for frontline health workers; the server core is Apache-2.0.
  - Revision: read 2026-12-04
- [openEHR specifications](<https://specifications.openehr.org/>)
  - openEHR specifications are CC BY-ND 3.0; archetypes are CC BY-SA.
  - Revision: read 2026-12-04
- [ehrbase/ehrbase](<https://github.com/ehrbase/ehrbase>)
  - EHRbase is an Apache-2.0 openEHR server.
  - Revision: read 2026-12-04
- [GovStack](<https://govstack.global/>)
  - GovStack develops reusable digital government building blocks and specifications.
  - Revision: read 2026-12-04
- [Digital Public Goods Alliance](<https://www.digitalpublicgoods.net/>)
  - The DPGA maintains the DPG Standard and registry.
  - Revision: read 2026-12-04
- [openmrs/openmrs-core](<https://github.com/openmrs/openmrs-core>)
  - GitHub reports the OpenMRS core under the Mozilla Public License 2.0 and active development in December 2026.
  - Revision: read 2026-12-04
- [dhis2/dhis2-core](<https://github.com/dhis2/dhis2-core>)
  - GitHub reports the DHIS2 core under BSD-3-Clause and active development in December 2026.
  - Revision: read 2026-12-04
- [opensrp/opensrp-server-core](<https://github.com/opensrp/opensrp-server-core>)
  - The OpenSRP server core LICENSE is Apache-2.0.
  - Revision: read 2026-12-04
- [The interface between information, terminology, and inference models](<https://pubmed.ncbi.nlm.nih.gov/11604742/>)
  - Argues that information, terminology and inference models overlap and need principled criteria for allocating information among them, the resulting choices forming an interface that lets each be developed independently. Supplied by the maintainer; the PubMed page showed a browser check, so the abstract was read through NCBI's E-utilities. The full text was not read.
  - Revision: Rector AL, Studies in Health Technology and Informatics 84(Pt 1):246-50, 2001; abstract read 2026-12-05
- [The OBO Foundry](<https://obofoundry.org/>)
  - A community developing interoperable, openly licensed ontologies for biology and biomedicine; recorded in obo-foundry.
  - Revision: read 2026-12-05

## Related records

- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [snomed-global-patient-set](<https://mgifford.github.io/oln/records/snomed-global-patient-set/>)
- [ciel](<https://mgifford.github.io/oln/records/ciel/>)
- [openehr](<https://mgifford.github.io/oln/records/openehr/>)
- [ehrbase](<https://mgifford.github.io/oln/records/ehrbase/>)
- [ocl-open-concept-lab](<https://mgifford.github.io/oln/records/ocl-open-concept-lab/>)
- [terminology-content-licensing](<https://mgifford.github.io/oln/records/terminology-content-licensing/>)
- [occ-terminology-architecture](<https://mgifford.github.io/oln/records/occ-terminology-architecture/>)
- [govstack-lifecycle](<https://mgifford.github.io/oln/records/govstack-lifecycle/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [obo-foundry](<https://mgifford.github.io/oln/records/obo-foundry/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)

## Next steps

Add a licence and integration column to the OCC catalogue for each entity. Verify OpenMRS's current OCL module and CIEL release. Check OpenSRP's FHIR terminology use. Check whether OpenHIE's terminology service has a reference implementation. Read Rector (2001) in full for its criteria and notation, and decide whether OBO health ontologies belong on this map as a peer of the clinical terminologies.

## Cite this record

Mike Gifford. "The clinical terminology ecosystem: standards, servers and platforms." Mike Gifford \| Open Learning Network, 2026-12-27. https://mgifford.github.io/oln/records/health-terminology-ecosystem/

Stable identifier: `health-terminology-ecosystem`
