# Sparked (CSIRO): Australia's FHIR accelerator, built on openEHR archetypes

- Record: `sparked-csiro`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-04
- Updated: 2026-12-04
- AI assistance: Claude Code (Claude): read the Sparked, AEHRC and CSIRO pages and the glossary at the maintainer's request and drafted the record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/sparked-csiro/>

## Summary

Sparked is Australia's national FHIR accelerator. It is led by CSIRO's Australian e-Health Research Centre with the Department of Health, Disability and Ageing, the Australian Digital Health Agency and HL7 Australia. Its clinical data set, AUCDI, takes most of its data groups from openEHR archetypes, and the AU Core FHIR implementation guide represents those groups for exchange. In Sparked's words, AUCDI says what data is needed and FHIR says how it is exchanged. Kate Ebrill, the Sparked Lead, spoke at GDHF 2026. CSIRO reports more than 1,500 members and over 30,000 volunteer hours.

## Notes

What Sparked is. Sparked's site describes a community accelerating the creation of national FHIR standards: government, domain experts, technology vendors, practitioners, provider organisations and peak bodies. Its Clinical Design Group develops the Australian data sets, AU Clinical Data for Interoperability (AUCDI) and AU eRequesting Data for Interoperability. Its Technical Projects develop and maintain the AU Core and AU eRequesting FHIR implementation guides. On 4 December 2026 the site listed as current focus the AU Core FHIR IG Release 3 ballot and AUCDI Release 3. It listed as recently published AUCDI Release 3, AU eRequesting FHIR IG Release 1, AU Patient Summary FHIR IG Release 1 and AU Core FHIR IG Release 2. CSIRO's June 2026 release says Sparked is led by CSIRO's Australian e-Health Research Centre (AEHRC) with the Department of Health, Disability and Ageing, the Australian Digital Health Agency and HL7 Australia. AEHRC describes itself as CSIRO's digital health research program and a joint venture between CSIRO and the Queensland Government.

How it joins openEHR and FHIR. Sparked describes AUCDI as a foundation of reusable, standardised information models. It is intentionally agnostic of any single clinical use case, any single vendor, and any single technical implementation or exchange approach, while it provides the clinical data requirements for FHIR AU Core. openEHR archetypes are one of the inputs and the starting point for most AUCDI data groups. Where the Clinical Design Group finds new requirements, Sparked submits change requests to openEHR. In Sparked's words, AUCDI specifies 'what' is necessary and FHIR fulfils the 'how'. AU Core represents the core AUCDI data groups as FHIR artefacts, under HL7 Australia's FHIR management framework.

The glossary. Sparked publishes an acronyms and glossary spreadsheet of about 100 entries. It defines openEHR's archetype ('a reusable, computable information model based on the openEHR specification') and openEHR International next to FHIR's AU Base profiles, SNOMED CT-AU, LOINC, value sets and AUCDI's own data groups and data elements. It says the AU Patient Summary implementation guide is based on IPS and AU Core. It is a list of terms used in the programme, not a crosswalk between the two standards.

Kate Ebrill. In a 2024 Talking HealthTech podcast, as AEHRC summarised it, she argued for practical, incremental change rather than rebuilding systems from scratch: 'Let's not let perfect be the enemy of good.' In CSIRO's June 2026 release for Season Three of the Sparked Podcast she said: 'Unlike traditional technology projects, Sparked places community participation at its core.' The six-part season covers global interoperability reform, national collaboration between states and territories, Indigenous data sovereignty, women's digital health, consumer empowerment and the role of standards in enabling safe and responsible AI. The episodes were not listened to for this record. At GDHF 2026 she spoke in the day-one policy dialogue; her remarks there, as the maintainer reported them, are in gdhf-2026-policy-dialogue.

CSIRO and licensing. CSIRO calls itself Australia's national science agency. Its copyright notice says that, unless otherwise stated, material on its site may be downloaded or printed as a single copy for your own information, research or study, and other use needs consent. CSIRO's Science Image collection of more than 12,000 images and videos is under a Creative Commons Attribution licence. The licences of AUCDI and the AU Core implementation guide were not checked. Which CSIRO content Kate Ebrill meant when she mentioned Creative Commons at GDHF was not established.

Editorial reading, not a source claim. Sparked is a working answer to the question in fhir-openehr-shared-vocabulary. It does not build a dictionary between the two standards. Instead, a national clinical data set sits between them: it starts from openEHR archetypes, is governed by clinicians, and is expressed as FHIR profiles for exchange. Shared meaning lives in AUCDI's data groups, and changes flow back to openEHR. Other countries could copy the pattern, but it rests on a standing community, which CSIRO puts at more than 30,000 volunteer hours.

Editorial reading, not a source claim. Kate Ebrill's GDHF call for a health record that travels with a person meets Sparked's own work. The AU Patient Summary implementation guide, which the glossary says is based on IPS and AU Core, is the outbound half. The return half, bringing care received elsewhere back into the record, was not found on the pages read.

Editorial reading, not a source claim. None of the Sparked pages read mention accessibility for disabled people. The only mention of disability is in the department's name.

## Claims

### openEHR archetypes are the starting point for most AUCDI data groups, and Sparked submits new clinical requirements to openEHR as change requests.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### AUCDI specifies what clinical data is necessary; the AU Core FHIR implementation guide represents the core AUCDI data groups as FHIR artefacts for exchange.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### CSIRO reports that more than 1,500 Sparked members have contributed over 30,000 volunteer hours.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### CSIRO's website material is not openly licensed by default; its Science Image collection is under a Creative Commons Attribution licence.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Sparked](<https://sparked.csiro.au/>)
  - A community accelerating national FHIR standards. Its Clinical Design Group develops the Australian data sets (AUCDI and AU eRequesting); its Technical Projects maintain the AU Core and AU eRequesting implementation guides. Current focus: the AU Core Release 3 ballot and AUCDI Release 3.
  - Revision: Checked 2026-12-04
- [Australian Clinical Data for Interoperability (AUCDI)](<https://sparked.csiro.au/index.php/products-resources/aucdi/>)
  - AUCDI is a set of reusable, standardised information models, intentionally agnostic of use case, vendor and exchange approach, that provides the clinical data requirements for FHIR AU Core. Release 1 was published in June 2024; Release 3 is current.
  - Revision: Checked 2026-12-04
- [AUCDI and openEHR](<https://sparked.csiro.au/index.php/products-resources/aucdi/aucdi-openehr/>)
  - openEHR archetypes are one of the inputs to AUCDI and the starting point for most of its data groups; new clinical requirements are submitted to openEHR as change requests to the archetypes.
  - Revision: Checked 2026-12-04
- [AUCDI, FHIR and AU Core](<https://sparked.csiro.au/index.php/products-resources/aucdi/aucdi-fhir-and-au-core/>)
  - AUCDI specifies what data is necessary but not how it is exchanged, which is FHIR's role. The AU Core FHIR implementation guide represents the core AUCDI data groups as FHIR artefacts, under HL7 Australia's FHIR management framework.
  - Revision: Checked 2026-12-04
- [Sparked: Acronyms & Glossary (XLSX)](<https://sparked.csiro.au/wp-content/uploads/2026/11/Sparked_Glossary-2-1.xlsx>)
  - About 100 abbreviations and terms used across the programme. Defines openEHR archetypes and openEHR International beside AU Base FHIR profiles, SNOMED CT-AU, LOINC, value sets and AUCDI data groups, and says AU Patient Summary is based on IPS and AU Core. A reference list, not a crosswalk.
  - Revision: File dated 2026-11; read 2026-12-04
- [Kate Ebrill 'FHIR's up Talking HealthTech podcast](<https://aehrc.csiro.au/kate-ebrill-fhirs-up-talking-healthtech-podcast/>)
  - AEHRC post of 29 July 2024: Ebrill, then Sparked National Community Lead and Interoperability Lead, on Sparked as a community-driven collaboration of CSIRO, the health department, the Australian Digital Health Agency and HL7 Australia, and on incremental change.
  - Revision: Published 2024-07-29; read 2026-12-04
- [New Sparked podcast season spotlights the people shaping Australia's digital health future](<https://www.csiro.au/en/news/all/news/2026/june/new-sparked-podcast-season-spotlights-the-people-shaping-australias-digital-health-future>)
  - CSIRO release of 23 June 2026: Season Three, six parts; more than 1,500 members and over 30,000 volunteer hours; partners named; topics include Indigenous data sovereignty and standards for safe and responsible AI.
  - Revision: Published 2026-06-23; read 2026-12-04
- [CSIRO](<https://www.csiro.au/en/>)
  - Commonwealth Scientific and Industrial Research Organisation, which describes itself as Australia's national science agency.
  - Revision: Checked 2026-12-04
- [Copyright - CSIRO](<https://www.csiro.au/en/about/Policies/Legal/Copyright>)
  - Site material is CSIRO and third-party copyright: a single copy for your own information, research or study unless otherwise stated, other use with consent. The Science Image collection of 12,000+ images and videos is under a Creative Commons Attribution licence.
  - Revision: Checked 2026-12-04

## Related records

- [gdhf-2026-policy-dialogue](<https://mgifford.github.io/oln/records/gdhf-2026-policy-dialogue/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [openehr-indigenous-data-sovereignty-question](<https://mgifford.github.io/oln/records/openehr-indigenous-data-sovereignty-question/>)

## Next steps

Listen to Season Three of the Sparked Podcast, starting with the episodes on Indigenous data sovereignty and standards for AI, and record only from the maintainer's notes. Check the licences of AUCDI Release 3 and the AU Core and AU Patient Summary implementation guides. Read the AUCDI development approach and count how many data groups come from openEHR archetypes. Ask Kate Ebrill which CSIRO content she meant as Creative Commons at GDHF. Check whether Sparked's requirements or co-design process covers accessibility for disabled people.

## Cite this record

Mike Gifford. "Sparked (CSIRO): Australia's FHIR accelerator, built on openEHR archetypes." Mike Gifford \| Open Learning Network, 2026-12-04. https://mgifford.github.io/oln/records/sparked-csiro/

Stable identifier: `sparked-csiro`
