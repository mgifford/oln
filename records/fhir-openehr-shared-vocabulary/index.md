# Is there a shared dictionary of FHIR and openEHR terms, and what would one need?

- Record: `fhir-openehr-shared-vocabulary`
- Type: question
- Review status: approved
- Verification: unverified
- Captured: 2026-12-04
- Updated: 2026-12-04
- AI assistance: Claude Code (Claude): read the FHIR, openEHR, FHIRconnect, openFHIR and press release pages cited, searched for a joint glossary, and drafted this record and its working list; the maintainer raised the question; did not verify or approve it
- Snapshot: `d0894112a905.71b16e089e34`

Canonical page: <https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>

## Summary

No standard dictionary or crosswalk of FHIR and openEHR terms was found. FHIR's comparison appendix covers only HL7's own standards, and its glossary translates FHIR words into other languages. openEHR's terminology is its own internal code sets. The nearest thing is FHIRconnect, an Apache 2.0 mapping language and engine: it pairs a handful of data types and maps 24 archetypes to 15 FHIR profiles. The two standards even use the same word, Composition, for different things. HL7 and openEHR have met twice since 2025 to align their standards; no joint glossary was found.

## Notes

Recorded on 4 December 2026 at the maintainer's request. The maintainer's observation: there seems to be no standard dictionary or thesaurus of FHIR and openEHR terms.

What was found. Neither standard publishes one. FHIR's comparison appendix is about HL7's own families. Its glossary helps translate FHIR's English words into other languages. openEHR's terminology component holds its internal code sets. The FHIRconnect work comes closest. It defines a mapping language, a mapping library and an engine. Its specification includes a short table pairing data types, but it is a set of mappings, not a dictionary of concepts. HL7 International and openEHR International have met twice, in Amsterdam in 2025 and in Dublin in 2026. They set up joint working groups and report progress on technical alignment, but have not published the five areas or any glossary.

A working list, drawn from the sources above. Editorial reading, not a source claim: it is a starting point, not a standard.
\- Resource (FHIR) and reference model class plus archetype (openEHR). A FHIR resource is a modular structure for a clinical or administrative concept. openEHR splits that role between a generic reference model and community-agreed archetypes.
\- Profile (FHIR) and template (openEHR). Both adapt models to a use case. A FHIR profile constrains a generic resource and can add fields through extensions. An openEHR template constrains maximal archetypes and removes what is not needed.
\- Extension (FHIR) has no direct openEHR counterpart. In openEHR, missing fields are added to archetypes through the international modelling process.
\- Composition is the same word for different things. In openEHR it is the record's primary data container and the unit of change and attestation. In FHIR it is the structure from which documents are built, and on its own it is not a document.
\- Data types: Coding and CODE\_PHRASE, CodeableConcept and DV\_CODED\_TEXT, Quantity and DV\_QUANTITY (with DV\_ORDINAL and DV\_COUNT), string and DV\_TEXT, dateTime and DV\_DATE\_TIME.
\- Where meaning lives. FHIR identifies a concept mainly by an external code, such as SNOMED CT or LOINC (see snomed-ct). openEHR identifies it by its place in an archetype, with optional terminology bindings.

Editorial reading, not a source claim. The missing dictionary matters beyond implementers. WHO's draft reference architecture for digital public infrastructure in health recommends FHIR for exchange and names openEHR for content (see who-dpi-h-reference-architecture). A ministry that follows it will have to work in both vocabularies, and words like Composition, template and profile will mislead people who move between them.

Editorial reading, not a source claim. The available mapping work comes from one side. FHIRconnect's authors include Jordi Piera Jiménez, now openEHR International's chief executive, and its conclusion recommends adopting openEHR directly. That does not make the mappings wrong, but a crosswalk both communities trust would need authors from both, as the joint working groups might provide.

Editorial reading, not a source claim. Translating codes between the standards depends on ConceptMaps. In openFHIR, the built-in terminology service is outside the standard licence. A shared dictionary of terms, and openly licensed maps of codes, are different gaps, and both are open.

## Claims

### FHIR R5's comparison appendix covers FHIR's relationship to other HL7 standards and does not mention openEHR.

No reviewed evidence yet.


### FHIR and openEHR both define a 'Composition' with different scope: in openEHR it is the primary data container and the unit of modification, transmission and attestation of the record; in FHIR it is the basic structure from which documents are built.

No reviewed evidence yet.


### FHIRconnect, an Apache 2.0 mapping language and engine, maps 24 openEHR international archetypes to 15 FHIR profiles and pairs a small set of data types between the standards.

No reviewed evidence yet.


### openFHIR's documentation says its terminology translation service, which uses FHIR ConceptMaps, is not included in the standard licence.

No reviewed evidence yet.


### HL7 International and openEHR International have held joint meetings in 2025 and 2026 with joint working groups on aligning their standards.

No reviewed evidence yet.


## Sources and positions

- [Comparison - FHIR v5.0.0](<https://hl7.org/fhir/R5/comparison.html>)
  - FHIR's informative appendix on 'The Relationship between FHIR and other HL7 Standards': HL7 v2, v3, CDA and other HL7 standards. It notes relationships to non-HL7 standards such as DICOM and IHE in individual resources. It does not mention openEHR.
- [Comparison-other - FHIR v5.0.0](<https://hl7.org/fhir/R5/comparison-other.html>)
  - The 'Other HL7 Standards' page of the appendix: the EHR Functional Model, CCOW, Arden Syntax and the Virtual Medical Record. It does not mention openEHR.
- [Glossary - FHIR v5.0.0](<https://hl7.org/fhir/R5/glossary.html>)
  - A 'Language Glossary' of words FHIR uses in particular ways, with suggested equivalents in other human languages (Portuguese on this page). It is not a glossary across standards.
- [Composition - FHIR v5.0.0](<https://hl7.org/fhir/R5/composition.html>)
  - Defines the FHIR Composition resource as 'the basic structure from which FHIR Documents' are built, 'a set of healthcare-related information that is assembled together into a single logical package'. It notes that 'a Composition alone does not constitute a document'.
- [openEHR EHR Information Model](<https://specifications.openehr.org/releases/RM/latest/ehr.html>)
  - Defines the openEHR COMPOSITION class. 'The Composition is the primary "data container" in the openEHR EHR and is the root point of clinical content.' It is 'the unit of modification of the record, the unit of transmission in record Extracts, and the unit of attestation by authorising clinicians'.
- [openEHR Terminology (TERM) Component](<https://specifications.openehr.org/releases/TERM/latest>)
  - The documentary form of 'the openEHR terminology, which is a set of vocabularies and code sets used by RM, AM and SM'. These are openEHR's internal code sets, not a mapping to other standards.
- [FHIRconnect: Towards a seamless integration of openEHR and FHIR](<https://arxiv.org/abs/2511.14618>)
  - Kohler, Piera Jiménez, Leslie and nine other authors present FHIRconnect, a mapping language and open-source engine (openFHIR) for exchanging data both ways between openEHR and FHIR. They mapped 24 international archetypes to 15 FHIR profiles across seven clinical domains, with 65% mapping reuse. They say the two standards model meaning differently. openEHR defines it through archetype node paths with terminology bindings. FHIR 'relies heavily on external terminologies' such as SNOMED and LOINC, and needs custom codes where none exist. Some data types did not align and needed workarounds, which were reported to both communities. The specification, mapping library and engine are Apache 2.0. The paper concludes that adopting openEHR directly 'can save resources and ensure higher semantic precision'.
- [FHIRconnect-spec (README)](<https://github.com/SevKohler/FHIRconnect-spec>)
  - The current FHIRconnect specification repository, licensed Apache 2.0. It describes FHIRconnect as a 'YAML-based mapping language designed to bidirectionally transform data between openEHR and FHIR', serving as both a transformation tool and documentation. It says it is 'the result of a research project'.
- [fhir-connect-mapping-spec (README)](<https://github.com/better-care/fhir-connect-mapping-spec>)
  - The original FHIR Connect specification. It is marked deprecated: as of 2024 Better Ltd. no longer develops it and points to the FHIRconnect-spec repository. Its data types table pairs FHIR and openEHR types: Quantity with DV\_QUANTITY (and DV\_ORDINAL and DV\_COUNT), dateTime with DV\_DATE\_TIME, CodeableConcept with DV\_CODED\_TEXT, Coding with CODE\_PHRASE, and string with DV\_TEXT. It notes that FHIR and openEHR 'have different paradigms on base data types'.
- [Terminology — openFHIR 3.0.4 documentation](<https://open-fhir.com/documentation/3.0.4/terminology.html>)
  - openFHIR translates codes between the standards with FHIR ConceptMaps or inline mappings, because 'something coded in openEHR is entirely different than what's coded in FHIR'. The page says access to the terminology service 'is not included in the standard license', and that its terminology section is an extension outside the FHIR Connect specification.
- [Press Release: HL7 FHIR-openEHR collaboration](<https://openehr.org/press-release-hl7-fhir-openehr-collaboration/>)
  - openEHR International and HL7 International held a joint workshop in Amsterdam on 2 and 3 June 2025. It identified five strategic areas for joint work, set up joint groups for each, and promised an announcement on the areas 'in due course'. The release does not name the five areas.
- [Press Release: Converge & Collaborate 2026](<https://openehr.org/press-release-converge-collaborate-2026/>)
  - A joint statement on the second annual meeting, in Dublin on 12 and 13 May 2026. The joint working groups 'reported substantial progress across technical alignment between standards', and the next phase will broaden into governance, education, policy and tooling. The statement names SNOMED among the standards to bring together, and plans a permanent international forum. It does not mention a glossary or dictionary.

## Related records

- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [openehr-indigenous-data-sovereignty-question](<https://mgifford.github.io/oln/records/openehr-indigenous-data-sovereignty-question/>)
- [openehr-data-sovereignty-fit](<https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>)
- [health-bangladesh-core-fhir](<https://mgifford.github.io/oln/records/health-bangladesh-core-fhir/>)

## Next steps

Ask the HL7 and openEHR joint working groups whether a shared glossary is among the five strategic areas, and what the Dublin progress was. Read the current FHIRconnect specification site and mapping library. Check whether ISO 13940 (a system of concepts for continuity of care) or ISO 13606 could serve as a neutral reference; neither was read. Read Bönisch and colleagues' 2022 metadata crosswalk of FHIR, OMOP, CDISC and openEHR (PubMed Central, PMC9616884), which was blocked by a browser check. Decide whether this node should keep a cited crosswalk of its own, one pair per entry, each with both standards' definitions.

## Cite this record

Mike Gifford. "Is there a shared dictionary of FHIR and openEHR terms, and what would one need." Mike Gifford \| Open Learning Network, 2026-12-04. https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/

Stable identifier: `fhir-openehr-shared-vocabulary`
