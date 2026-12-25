# SNOMED CT: licensing, the free Global Patient Set, and its place beside FHIR

- Record: `snomed-ct`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-04
- AI assistance: Claude Code (Claude): read SNOMED International's pages and drafted this record; the maintainer supplied the link; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/snomed-ct/>

## Summary

SNOMED CT is the clinical terminology maintained by SNOMED International, which says it is used in more than 80 countries. Use outside member countries needs an annual licence, with a published fee of 0 USD for hospitals and practices in low-income territories and waivers for research and humanitarian use. The Global Patient Set gives free worldwide access to every SNOMED CT identifier and its English names under CC BY-ND 4.0, but without the relationships and hierarchies. HL7 International and SNOMED International are working towards renewing their formal collaboration.

## Notes

Recorded on 4 December 2026 at the maintainer's request, during GDHF 2026, where terminology came up more than once.

What SNOMED International says. SNOMED CT is its clinical terminology, which it says is used in more than 80 countries. Member countries license it nationally. Elsewhere each user needs an annual licence, priced per system by World Bank income band, with 0 USD for a hospital, institution or practice in the low-income band. Fee exemptions cover low-income countries, development, non-commercial research and humanitarian use, but exempt users still hold a licence and report every year.

The Global Patient Set. Since its expansion, the GPS gives every SNOMED CT identifier, fully specified name and preferred term in international English, free of charge worldwide. It leaves out relationships, hierarchies, other descriptions, reference sets, maps, extensions and translations. Its implementation guide describes receiving identifiers, for example through FHIR, and treating them as opaque codes. It is licensed CC BY-ND 4.0.

Beside FHIR. HL7 International and SNOMED International describe their standards as complementary: HL7 provides structure, SNOMED CT provides meaning. They have worked together since 2009, including on the International Patient Summary, and are working towards a renewed formal agreement.

Editorial reading, not a source claim. Free is not the same as open. The GPS costs nothing, but its NoDerivatives licence means a modified version, which could include a translation or a plain-language version, cannot be distributed without SNOMED International's approval. It carries English names only. For patient-facing and multilingual services, the terms people actually read still depend on a licence or an approval.

Editorial reading, not a source claim. Without the hierarchy, the GPS supports exchanging and displaying codes but not the reasoning that makes SNOMED CT more than a code list, such as finding every subtype of a condition for reporting. That matters for the analytics and AI uses discussed at GDHF.

Editorial reading, not a source claim. Terminology work surfaced at GDHF 2026 in two places already recorded. The AI Commons clinical decision support group named mapping to SNOMED, ICD and LOINC as slow and done team by team (see gdhf-2026-ai-commons-day-two). A Bangladesh poster reported custom-coded concepts (see gdhf-2026-summary). Licensing terms decide which of those teams can share a mapping once it is made.

## Claims

### Using SNOMED CT in a non-member country requires an annual licence; the published annual fee is 0 USD for a hospital, institution or practice in the low-income band, and fee exemptions cover non-commercial research and humanitarian use.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### SNOMED International's Global Patient Set gives free worldwide access to all SNOMED CT identifiers and their English names under CC BY-ND 4.0, without relationships, hierarchies, translations or other derivatives.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### HL7 International and SNOMED International are working towards renewing their formal collaboration agreement, starting with a joint course on FHIR and SNOMED CT.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [SNOMED International \| SNOMED CT for Interoperability](<https://www.snomed.org/>)
  - SNOMED International's home page. It says the organisation 'determines global standards for health terms' and aims for SNOMED CT to be 'accepted as the global common language for clinical terms'.
  - Revision: read 2026-12-04
- [Licensing \| SNOMED](<https://www.snomed.org/licensing>)
  - Anyone using or deploying SNOMED CT in a non-member country or territory must apply for a licence every year and submit an annual statement of usage. Annual fees are set per data processing system by World Bank income band. The fee table shows 0 USD for a hospital, institution or practice in the low-income band, and 1,954 USD for a hospital or institution in a high-income (Band A) territory. Web and browser deployments need special permission and fees, and mobile app development is licensed on request.
  - Revision: read 2026-12-04
- [Fee exemptions \| SNOMED International](<https://www.snomed.org/fee-exemptions>)
  - Fee exemptions are available in non-member territories for low-income countries, development, qualifying non-commercial research, and humanitarian or charitable use by not-for-profit organisations. Exempt users still need a licence, report annually, and 'SNOMED CT remains the property of SNOMED International'.
  - Revision: read 2026-12-04
- [GPS \| SNOMED International](<https://www.snomed.org/gps>)
  - The Global Patient Set (GPS) is 'an open, and freely accessible collection of SNOMED CT terms'. It gives every SNOMED CT identifier, fully specified name, preferred term in international English and active or inactive status at no cost, but 'does not include SNOMED CT's relationships, hierarchies and remaining descriptions'. Its implementation guide describes receiving identifiers, for example through HL7 FHIR, and treating them 'as opaque codes'. It is licensed CC BY-ND 4.0: modified material may not be distributed 'without prior approval from SNOMED International'. It is aimed at cross-border care, global health programmes and 'environments where SNOMED CT licensing is not available'.
  - Revision: read 2026-12-04
- [SNOMED International significantly expands the scope of the Global Patient Set](<https://www.snomed.org/news/snomed-international-significantly-expands-the-scope-of-the-global-patient-set>)
  - Announces that the GPS, first released in 2019, now covers all content in the SNOMED CT International Edition. It excludes the full semantic structure and 'any SNOMED CT derivatives, including reference sets, maps, extensions or translations'. It says the GPS is designed to complement HL7 FHIR and regional approaches such as the European Health Data Space.
  - Revision: read 2026-12-04; the page shows no date
- [HL7 International and SNOMED International Strengthen Collaboration to Advance Global Health Data Interoperability](<https://www.snomed.org/news/hl7-international-and-snomed-international-strengthen-collaboration-to-advance-global-health-data-interoperability>)
  - The two organisations are 'working toward renewing their formal collaboration agreement'. They have collaborated since 2009, including on the International Patient Summary. They are exploring joint education, technical validation through FHIR Connectathons, and implementation work, starting with a course, 'FHIR + SNOMED CT: Working Together for Semantic Interoperability', in early design. The release says HL7 standards provide structure and SNOMED CT provides meaning, and that SNOMED CT is used in more than 80 countries.
  - Revision: read 2026-12-04; the page shows no date

## Related records

- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [health-bangladesh-core-fhir](<https://mgifford.github.io/oln/records/health-bangladesh-core-fhir/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)

## Next steps

Check which GDHF host and project countries are SNOMED International members. Read the GPS implementation guide and FAQ on translation, and the IPS terminology guide. Find the renewed HL7 and SNOMED International agreement when it is published. Check how the FHIR + SNOMED CT course will be made accessible.

## Cite this record

Mike Gifford. "SNOMED CT: licensing, the free Global Patient Set, and its place beside FHIR." Mike Gifford \| Open Learning Network, 2026-12-04. https://mgifford.github.io/oln/records/snomed-ct/

Stable identifier: `snomed-ct`
