# A map of health standards: what each is strongest at, and why the starting point matters

- Record: `health-standards-map`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-04
- AI assistance: Claude Code (Claude): read each standard's own description at the maintainer's request and drafted the map and its editorial readings, building on the maintainer's framing of person versus programme and Seeing Like a State; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-standards-map/>

## Summary

A draft map of health data standards, grouped by where they start. openEHR, FHIR, the International Patient Summary and SNOMED CT start from a person and their care team. DHIS2, IHE's aggregate data profiles, ICD and OMOP start from a programme or a population. WHO's SMART guidelines and FHIR's MeasureReport bridge the two. The editorial reading is that FHIR is strongest at exchange, and that starting from a disease programme rather than a person changes what a system can see. James C. Scott's Seeing Like a State is used as a lens.

## Notes

How to read this map. Each paragraph names a standard, quotes or paraphrases what it says it is for, and says where it starts: with a person and their care team, or with a programme and a population. Where a paragraph says what a standard is strongest at, that is labelled as an editorial reading. The map is a draft for discussion, prompted by the maintainer's question at GDHF 2026: people use FHIR for many things, but what is it best at?

Starting from a person and their care team. openEHR describes itself as an open standard for storing and sharing health data so that a patient's record can last a lifetime and outlive any single piece of software. It is one patient-centric record that everyone in a person's care can contribute to, with content models written by clinicians. FHIR describes itself as a standard for exchanging healthcare information electronically. Its resources cover the core information shared by most implementations, and profiles and extensions add local meaning. FHIR's Immunization resource records each vaccine given to a patient and their immunization history. HL7's International Patient Summary is a minimal, non-exhaustive summary for unplanned care across borders, though not limited to it. SNOMED CT gives clinical terms their meaning (see snomed-ct).

Starting from a programme and a population. DHIS2 is most commonly used as a health management information system. It says 80+ low and middle-income countries use it as the government-wide system of record for health data, and it is increasingly used for individual records too. IHE's ADX and mADX profiles move aggregate reports, typically weekly, monthly or quarterly counts from a facility to a district or higher. mADX expresses them as FHIR Measure and MeasureReport. WHO describes ICD as the basis for comparable statistics on causes of death and disease between places and over time. The OMOP Common Data Model standardises observational data for research after the fact.

Bridges between the two. WHO's Digital Adaptation Kits are organised by programme (antenatal care, HIV, TB, immunizations and others) but written as person-level workflows, data elements and decision logic, plus indicators built from those data elements (see who-smart-guidelines). WHO's SMART Immunizations guide writes both the decision support and the indicators in CQL that can run directly against FHIR resources. The same record of a dose drives the next appointment and the monthly coverage figure. FHIR's MeasureReport works at three levels: individual, list of subjects, and summary. OpenHIE frames national health information exchange around both patient care and public health, with shared registries of clients, health workers and facilities. Australia's AUCDI sits between openEHR and FHIR as a national clinical data set (see sparked-csiro).

Editorial reading, not a source claim. FHIR is strongest at exchange. It gives data a common shape and a web API as it moves between systems, apps and organisations, and it has a large tooling ecosystem. It feels like it is used for everything because profiles let it reach into each part of this map: IPS for the summary that travels, mADX for aggregate reports, SMART guides for decision support and indicators. Whether a profile does the job well depends on the profile, not on FHIR. A long-lived, clinician-governed record is openEHR's stated purpose, not FHIR's. Comparable statistics are ICD's. Research-ready analytics are OMOP's.

Editorial reading, not a source claim. Where you start changes the problem. Starting with a person, the questions are about continuity: who is on the care team, what happened before, what the person has agreed to share. The unit is a person over a lifetime, and the data is rich and uneven. Starting with a national vaccination programme, the questions are coverage, doses by antigen and age, stock and denominators. The unit is a dose counted against a catchment population, sent upward on a schedule. One event, a child's measles dose, can serve both: a person-level Immunization record and one more in a monthly count. Person-level records can be counted into indicators. Indicators cannot be turned back into people.

Editorial reading, not a source claim. Disease programmes see differently again. The maintainer's observation is that starting from TB, malaria, cholera and HIV brings a different level of attention than starting from people. The standards reflect that structure. WHO's adaptation kits are organised by programme, and IHE publishes a disease-specific ADX-HIV profile alongside the general one. A person who is pregnant and living with HIV and TB can appear in three programmes' forms and indicators without ever being seen as one person. Person-centred records and shared registries are the counterweight.

Editorial reading, not a source claim. Seeing Like a State. James C. Scott argued that states make their subjects legible through standards that simplify, and that this makes the centre blind to local knowledge. Health standards are legibility tools: ICD codes, indicators and aggregate reports make a health system visible from the centre. Scott was not against the state; vaccinations are one of his examples of necessary central action. The risk he describes is the centre's view becoming the only legitimate one, so that the indicator stands in for the person. What doesn't fit the form is lost, including Indigenous and local knowledge, and questions of who owns the data (see openehr-indigenous-data-sovereignty-question). An architecture that computes the centre's view from person-level care data, as the SMART Immunizations guide does, keeps the person in the system, but it also makes the person more visible to the state. That trade-off is a governance decision, not a technical one.

Editorial reading, not a source claim. Accessibility is missing from the map. None of the standards pages read for it mentions accessibility for disabled people. WHO's ICD page links to the International Classification of Functioning, Disability and Health, which classifies disability for statistics; it is not an accessibility requirement for the systems themselves. The antenatal care adaptation kit's 69 non-functional requirements have none on accessibility (see who-smart-guidelines).

Not yet on the map: HL7 v2 and CDA, ISO 13606 and ISO 13940, CDISC, LOINC (described in Sparked's glossary as the international terminology for laboratory tests and clinical observations), the International Classification of Functioning, logistics and identity standards, and the WHO DPI for health reference architecture (see who-dpi-h-reference-architecture).

## Claims

### FHIR describes itself as a standard for exchanging healthcare information electronically, with resources covering the core information shared by most implementations and an extension mechanism for the rest.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### openEHR describes itself as an open standard for storing and sharing health data so that a patient's record can last a lifetime and outlive any single piece of software.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The International Patient Summary is minimal, non-exhaustive, specialty-agnostic and condition-independent, and designed for unplanned, cross-border care without being limited to it.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### DHIS2 says it is used by 80+ low and middle-income countries as the government-wide system of record for health data.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### IHE's mADX profile supports routine aggregate public health reporting, typically from facilities to a jurisdiction, using FHIR Measure and MeasureReport.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### WHO describes ICD as the basis for comparable statistics on causes of mortality and morbidity between places and over time.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### WHO's SMART Immunizations implementation guide writes decision support and indicators in CQL that can be processed directly from FHIR resources.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Overview - FHIR v5.0.0](<https://hl7.org/fhir/R5/overview.html>)
  - FHIR is 'a standard for exchanging healthcare information electronically'. Its resources define 'the core information set that is shared by most implementations', with a built-in extension mechanism for the rest.
  - Revision: R5; Checked 2026-12-04
- [Summary - FHIR v5.0.0](<https://hl7.org/fhir/R5/summary.html>)
  - FHIR is suitable for 'mobile phone apps, cloud communications, EHR-based data sharing, server communication in large institutional healthcare providers, and much more'; profiles add local meaning to base resources.
  - Revision: R5; Checked 2026-12-04
- [MeasureReport - FHIR v5.0.0](<https://hl7.org/fhir/R5/measurereport.html>)
  - Represents the results of calculating a measure at three levels: individual, subject-list and summary.
  - Revision: R5; Checked 2026-12-04
- [Immunization - FHIR v5.0.0](<https://hl7.org/fhir/R5/immunization.html>)
  - Records current and historical administration of vaccines to patients across all care settings, and a patient's immunization history.
  - Revision: R5; Checked 2026-12-04
- [International Patient Summary Implementation Guide](<https://hl7.org/fhir/uv/ips/>)
  - A minimal, non-exhaustive, specialty-agnostic and condition-independent summary, designed for unplanned, cross-border care but not limited to it.
  - Revision: v2.0.1 STU 2; Checked 2026-12-04
- [What is openEHR](<https://openehr.org/what-is-openehr/>)
  - An open standard for storing and sharing health data 'so that a patient's record can last a lifetime and outlive any single piece of software'; one patient-centric record; clinicians, not developers, define how clinical information is structured.
  - Revision: Checked 2026-12-04
- [International Statistical Classification of Diseases and Related Health Problems (ICD)](<https://www.who.int/standards/classifications/classification-of-diseases>)
  - ICD has been 'the basis for comparable statistics on causes of mortality and morbidity between places and over time'; ICD-11 came into effect on 1 January 2022.
  - Revision: Checked 2026-12-04
- [About DHIS2](<https://dhis2.org/about-2/>)
  - An open-source, web-based platform most commonly used as a health management information system, and increasingly for electronic health records; used by 80+ low and middle-income countries as the government-wide system of record for health data.
  - Revision: Checked 2026-12-04
- [Mobile Aggregate Data Exchange (mADX)](<https://profiles.ihe.net/QRPH/mADX/index.html>)
  - Supports public health reporting of aggregate data, typically routine weekly, monthly or quarterly reports from a facility to a jurisdiction; profiles FHIR Measure and MeasureReport in place of SDMX.
  - Revision: v3.0.0; Checked 2026-12-04
- [IHE Quality, Research and Public Health (QRPH) profiles](<https://profiles.ihe.net/QRPH/>)
  - Lists Aggregate Data Exchange (ADX), a disease-specific ADX-HIV, and mADX.
  - Revision: Checked 2026-12-04
- [OMOP Common Data Model](<https://ohdsi.github.io/CommonDataModel/>)
  - An open community data standard 'designed to standardize the structure and content of observational data and to enable efficient analyses that can produce reliable evidence'.
  - Revision: CDM v5.5 current; Checked 2026-12-04
- [OpenHIE](<https://ohie.org/>)
  - A community building an open framework to support nations as they develop health information exchanges 'to improve patient care, public health, and the management of health resources', including client, health worker and facility registries.
  - Revision: Checked 2026-12-04
- [WHO SMART Guidelines: Immunizations implementation guide](<https://smart.who.int/immunizations/>)
  - Computable FHIR representation of the WHO Digital Adaptation Kit for Immunizations; decision support and indicators are written in CQL that can be processed 'directly from the applicable FHIR resources'.
  - Revision: v1.0.0; Checked 2026-12-04
- [Seeing Like a State (Wikipedia)](<https://en.wikipedia.org/wiki/Seeing_Like_a_State>)
  - Summarises James C. Scott's 1998 book: states force administrative legibility by creating standards that simplify diverse local arrangements, at the cost of local knowledge; Scott is not anti-state and names vaccinations as a programme where the state's central role is necessary.
  - Revision: Checked 2026-12-04

## Related records

- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [sparked-csiro](<https://mgifford.github.io/oln/records/sparked-csiro/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [openehr-indigenous-data-sovereignty-question](<https://mgifford.github.io/oln/records/openehr-indigenous-data-sovereignty-question/>)
- [gdhf-2026-ohs-foundation-session](<https://mgifford.github.io/oln/records/gdhf-2026-ohs-foundation-session/>)

## Next steps

Add the standards listed as not yet on the map, each with its own description. Test the person-versus-programme split against a real case: trace one vaccination from a clinic record to a national coverage report in a DHIS2 country. Ask HL7, openEHR and WHO SMART people to correct the editorial readings. Read Scott's book rather than relying on the Wikipedia summary. Consider a visual version of the map that stays accessible as a table.

## Cite this record

Mike Gifford. "A map of health standards: what each is strongest at, and why the starting point matters." Mike Gifford \| Open Learning Network, 2026-12-04. https://mgifford.github.io/oln/records/health-standards-map/

Stable identifier: `health-standards-map`
