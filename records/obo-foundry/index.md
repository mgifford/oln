# OBO Foundry: openly licensed biomedical ontologies under shared principles

- Record: `obo-foundry`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-05
- Updated: 2026-12-12
- AI assistance: Claude Code (Claude): read the OBO Foundry pages and registry at the maintainer's request, counted the registry and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/obo-foundry/>

## Summary

The Open Biological and Biomedical Ontology (OBO) Foundry is a community developing interoperable ontologies for the biological sciences under shared principles. On 5 December 2026 its registry listed 269 ontologies, 193 of them active; 188 of the active ones are CC BY or CC0, and 42 are in its health domain, among them the Human Disease Ontology and Mondo. The principles require openness, permanent identifiers, versioning and definitions, and a new identifier whenever a change would alter what a term refers to.

## Notes

Recorded on 5 December 2026 at the maintainer's request, from the OBO Foundry home page, its principles summary and its registry data, all read that day.

What the sources say. The principles are written as requirements for ontologies seeking inclusion. Among them: open availability (1), a common formal format (2), a permanent URL as identifier (3), documented and marked versions (4), a clear scope (5), textual definitions for most classes (6), reuse of existing relations, with new ones submitted to the Relations Ontology (7), documentation (8), evidence of use by several independent people or organisations (9), collaboration (10), a named person responsible for communication with the community (11), unique names (12), advance notice of major changes (13), maintenance that follows scientific consensus and community requests (16), term stability (19) and responsiveness (20).

The registry. Of 269 entries, 193 are active, 71 inactive and 5 orphaned. All 193 active ontologies publish an OWL file, and 190 keep their repository on GitHub. The 42 active health ontologies include the Human Disease Ontology (CC0), Mondo Disease Ontology (CC BY 4.0), the Symptom Ontology (CC0), the Vaccine Ontology, the Infectious Disease Ontology, the Ontology of Adverse Events, the NCI Thesaurus OBO Edition and the Ontology for General Medical Science. The Human Phenotype Ontology, in the phenotype domain, is listed under its own licence, which was not read.

Editorial reading, not a source claim. OLN's licensing record (terminology-content-licensing) finds the clinical terminologies used in health records restrictive: SNOMED CT needs a licence, and ICD-11, LOINC and UCUM forbid or limit derivatives. OBO's openness rule is different in kind: it allows changes and asks only that an altered version not be passed off under the original name or identifiers. That protects identity without blocking translation or extension. The registry shows open licensing of biomedical vocabularies working at scale. Whether OBO health ontologies could stand in for clinical terminologies in a health record was not assessed, and the sources read say nothing about binding them to information models such as FHIR or openEHR, the boundary Rector's 2001 paper addresses (see health-terminology-ecosystem).

Editorial reading, not a source claim. The principles echo OLN's own rules. Term stability, a new identifier rather than a changed meaning, is the same idea as OLN's immutable approved records changed only through reviewed updates; permanent URLs match OLN's stable record pages; a named person responsible matches maintainer review. The 71 inactive and 5 orphaned ontologies are a reminder that open vocabularies need maintainers as much as open software does. The home page carries the whole ontology table and was about 870 KB of HTML as downloaded; its accessibility was not tested.

## Claims

### OBO Foundry principle 1 requires an ontology to be openly available to all, with only two constraints: its origin must be acknowledged, and it must not be altered and redistributed under the original name or with the same identifiers.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OBO Foundry principle 19 requires that a term's definition always denote the same things; a change that would substantially alter them needs a new term with a new IRI.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 5 December 2026 the OBO Foundry registry listed 269 ontologies (193 active, 71 inactive, 5 orphaned); 188 of the 193 active ontologies were licensed CC BY 4.0, CC BY 3.0, CC BY 2.0 or CC0, and 42 were in the health domain.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [The OBO Foundry](<https://obofoundry.org/>)
  - The Foundry's home page: 'Community development of interoperable ontologies for the biological sciences', with its principles, a code of conduct, operations and working groups, a GitHub issue tracker, a submission process and the full table of ontologies.
  - Revision: read 2026-12-05
- [Principles: Overview](<https://obofoundry.org/principles/fp-000-summary.html>)
  - The principles are normative for OBO Foundry ontologies and are applied, with RFC 2119 wording, when an ontology is reviewed for inclusion. The page notes an ongoing process to clarify their wording.
  - Revision: read 2026-12-05
- [OBO Foundry registry (JSON-LD)](<https://obofoundry.org/registry/ontologies.jsonld>)
  - The machine-readable registry behind the home page table: for each ontology its activity status, licence, domain, repository and products. Counts in this record were computed from it on 2026-12-05.
  - Revision: downloaded 2026-12-05

## Related records

- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)
- [terminology-content-licensing](<https://mgifford.github.io/oln/records/terminology-content-licensing/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [ciel](<https://mgifford.github.io/oln/records/ciel/>)
- [ocl-open-concept-lab](<https://mgifford.github.io/oln/records/ocl-open-concept-lab/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)

## Next steps

Maintainer: decide whether OBO belongs in OLN's terminology map as a peer of the clinical terminologies or as a research resource. Read the Human Phenotype Ontology's licence and the full text of principles 1 and 20. Check whether OCL, CIEL or any national health information system maps to OBO health ontologies such as Mondo or the Human Disease Ontology. Test the OBO site and an ontology browser with a keyboard and a screen reader.

## Cite this record

Mike Gifford. "OBO Foundry: openly licensed biomedical ontologies under shared principles." Mike Gifford \| Open Learning Network, 2026-12-12. https://mgifford.github.io/oln/records/obo-foundry/

Stable identifier: `obo-foundry`
