# Where do GovStack building blocks meet health standards and health software? Preliminary relationships

- Record: `govstack-health-relationships`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: Claude Code (Claude): read the sources listed, proposed the relations and research questions, and drafted the record. It did not verify or approve it, and every relation it proposed is marked as drafted by a model
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-health-relationships/>

## Summary

Preliminary, and marked as such: how GovStack's building block specifications relate to the health standards and software OLN already tracks. Four links are documented by a source. GovStack's data requirements recommend domain standards such as HL7 FHIR for health. WHO's draft reference architecture for digital public infrastructure for health cites GovStack's Information Mediator as the exchange layer, and keeps clinical meaning out of it. Open Care Commons keeps openEHR as its clinical foundation, with FHIR at the boundary and GovStack upstream. EHRbase is OCC's openEHR reference implementation. Everything else here is a proposal or a hypothesis for investigation. Nothing here suggests replacing a clinical data foundation with a generic registry or exchange layer.

## Notes

Status of everything here. This is a question record. Four relations are documented: a named source states them, and each points to a claim with supporting evidence. The rest are proposed (worth investigating) or hypotheses (inferences with no source yet). A model drafted all of them, and none has been reviewed. They are recorded so that people can test them, not so that anyone builds on them.

The architectural boundary to keep. Two independent sources draw the same line. WHO's draft says the exchange layer should move and log health data without interpreting it, and that semantic alignment belongs at the source. Open Care Commons makes openEHR the required clinical information foundation and keeps FHIR at the boundary. Read together, GovStack's Information Mediator and Digital Registries sit beneath or beside a clinical record, as transport and as master data. They do not replace it. OLN records no proposal to substitute a generic registry or mediator for a clinical data foundation, and would treat one as a conflict with both sources.

Research questions. 1. For each building block, where does it sit relative to an openEHR foundation: beneath (Information Mediator, transport), beside (Digital Registries, Consent, Identity), around (Workflow, Messaging, Scheduler) or outside (Payments, e-Marketplace)? 2. Can GovStack Consent express collective or community consent, which Indigenous data governance needs, as well as individual consent? 3. Should GovStack's data requirement name clinical terminologies such as SNOMED CT and ICD beside exchange standards? Its draft guidance for domain reference architectures already names FHIR and ICD. 4. What does DHIS2's self-assessment against Digital Registries 23Q4 cover, given that OCC treats DHIS2 as aggregate public-health reporting and not a clinical system? 5. Would a GovStack health domain reference architecture cite WHO's DPI-H architecture, and would the two agree on the boundary above? 6. Can GovStack Workflow run what WHO SMART Guidelines encode, or do they describe the same work at different levels?

A note for Open Care Commons. OCC's provenance check found no version manifest for GovStack specifications. GovStack's transition-specs repository, marked temporary and internal, does hold a metadata.yml per building block with URNs and a latest version, and each published version-history page lists released versions. Neither is a stable, licensed manifest, so OCC's finding stands in substance. But OCC could record the URN and the version-history label now, and the two sources do not always agree (see govstack-building-blocks). The building-block classification in OCC's ADR 0004 could also be compared with question 1.

Names. The owner's brief called the project Open Clinical Commons; its repository calls itself Open Care Commons. This record uses the repository's name.

## Claims

### GovStack's cross-functional data requirement govstack-cfr-data\#req-6 (RECOMMENDED) says a building block should adopt a recognised domain data standard where one exists, naming DICOM, HL7 and FHIR for healthcare, and document which it uses and where it deviates.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### WHO's public-comment draft reference architecture for DPI for health cites GovStack's Information Mediator building block for foundational data exchange. It says the health sector can reuse mature national exchange DPI instead of building a parallel capability, that exchange should not interpret clinical content, and that health's own extension is semantic and clinical, not a duplicate transport.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Open Care Commons' accepted decision records make openEHR the required clinical information foundation, FHIR the exchange and application-integration layer around it, and GovStack an upstream reference cited by identifier and version, without any claim of GovStack endorsement or conformance.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Open Care Commons uses EHRbase 2.39.0 (Apache-2.0) as its initial openEHR reference implementation, supporting the openEHR Reference Model 1.1.0, ADL 1.4 and the REST API, and says this is not a conformance assessment.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [6.6 Data (cross-functional requirements)](<https://specs.govstack.global/architecture/6-cross-functional-requirements/6.6-data>)
  - govstack-cfr-data\#req-6, 'Use existing standards for domain data' (RECOMMENDED, EXTENSIBLE, AUDITABLE; previously 5.24): adopt a recognised domain standard such as DICOM, HL7 and FHIR for healthcare, document which standards are used and where the specification deviates, and publish a machine-readable data model where no standard exists.
  - Revision: Read 2026-12-04 through the MCP getPage tool and the site
- [Reference Architecture and Guidance for Digital Public Infrastructure for Health (draft for public comment)](<https://cdn.who.int/media/docs/default-source/digital-health-documents/draft-for-public-comments_-reference-architecture-for-digital-public-infrastructure-for-health-guidance.pdf?sfvrsn=e2735a95_3>)
  - The exchange substrate should move and log health data faithfully without interpreting its clinical content, with semantic alignment at the source. Where a country has mature foundational data exchange DPI, health can reuse it rather than build a parallel capability. Note 29 cites the GovStack Information Mediator building block.
  - Revision: PDF last modified 2 September 2026; lines 856-895 and note 29 read 2026-12-04
- [Open Care Commons (OCC)](<https://github.com/mgifford/occ>)
  - An independent discussion draft (v0.3) for person-centred, federated digital health infrastructure, maintained by the maintainer of this node. Accepted decision records: 0001 openEHR foundation, 0002 FHIR boundary, 0003 GovStack dependency, 0004 block classification. Reference-implementation notes for EHRbase and DHIS2, and a draft EHRbase and DHIS2 demonstrator proposal. Code AGPL-3.0-only; content CC BY-SA 4.0.
  - Revision: Commit 7d66098 (2026-12-04)
- [OCC: GovStack specification provenance](<https://github.com/mgifford/occ/blob/main/docs/upstream/govstack-provenance.md>)
  - Finds no tags and no version manifest in GovStack's specifications repository, so OCC records version null and maturity unknown for each building block and asks GovStack for a manifest.
  - Revision: Checked 2026-12-04
- [govstack-process: Reference Architectures](<https://github.com/GovStackWorkingGroup/govstack-process>)
  - The draft chapter on Domain Reference Architectures requires a section on domain standards, giving 'HL7 FHIR and ICD in health' as the example.
  - Revision: Commit b12ef0e (2026-11-18)
- [GovStack testing: compliance list (JSON)](<https://api.testing.govstack.global/compliance/list>)
  - Includes provider self-assessments by DHIS2 and openIMIS against Digital Registries 23Q4; see govstack-building-blocks.
  - Revision: Read 2026-12-04

## Related records

- [govstack](<https://mgifford.github.io/oln/records/govstack/>)
- [govstack-building-blocks](<https://mgifford.github.io/oln/records/govstack-building-blocks/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)
- [openimis](<https://mgifford.github.io/oln/records/openimis/>)
- [indigenous-data-governance-standards](<https://mgifford.github.io/oln/records/indigenous-data-governance-standards/>)

## Next steps

Test the hypotheses one at a time, starting with Consent and collective consent, by reading the Consent 1.3 functional requirements. Ask GovStack whether a health domain reference architecture is planned. Read the answer to GovStack's DPGA question. Promote a relation to documented only with a claim and a source that says it.

## Cite this record

Mike Gifford. "Where do GovStack building blocks meet health standards and health software? Preliminary relationships." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-health-relationships/

Stable identifier: `govstack-health-relationships`
