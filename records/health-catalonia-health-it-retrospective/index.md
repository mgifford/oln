# A 25-Year Retrospective of Health IT Infrastructure Building: The Example of the Catalonia Region

- Record: `health-catalonia-health-it-retrospective`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-10
- Updated: 2026-12-12
- Licence: CC-BY-4.0
- AI assistance: Claude Code (Claude): read the PubMed record and the PMC full text at the maintainer's request, starting from the Open Care Commons research catalogue, and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-catalonia-health-it-retrospective/>

## Summary

A 2024 Viewpoint in the Journal of Medical Internet Research, written by people from the Catalan Health Service, the Catalan Department of Health and Catalan hospitals and research groups, on 25 years of health IT in Catalonia: a region of about 8 million people with universal coverage, one public insurer and many different providers. Because no single clinical system was feasible, Catalonia built shared layers instead: a unique patient identifier, a shared EHR that pools data from 30 local systems and normalises it to HL7 CDA, SNOMED CT and LOINC, a FHIR-based master patient index, federated platforms, a personal health portal and system-wide electronic prescription of patient-reported outcome measures. The authors recommend international standards to avoid vendor lock-in, and say the approach depends on a strong primary care network and a unified model of care.

## Notes

The architecture. Spain introduced the individual health card, with a unique patient identifier, in 2003. Catalonia's shared EHR, established in 2008 under a 2000 Catalan law on patient information and clinical documentation, pools information from 30 electronic medical record systems into a central repository. Local systems record data in different ways; on transfer to the shared record the data are normalised to HL7 CDA, SNOMED CT and LOINC, and the unique identifier links them to a person. Providers consume the record through push-and-pull web services, or through a web viewer if they cannot integrate it. Since 2020 Catalonia has been moving to a master patient index built on FHIR that covers anyone treated in the region, including visitors. The paper also describes a care process management platform, federated platforms, the personal health portal, electronic prescription, remote consultations, claims registries and population health assessment.

Patient-reported outcomes. In November 2022 an ePROM prescription module was added to clinicians' workstations across the system, first piloted with four questionnaires in 11 primary care centres, then scaled to all primary care and later to hospitals, and integrated with the personal health portal and the shared EHR viewer. By 29 February 2024, 6,259 professionals had prescribed 142,979 ePROMs from a set of 29, and patients had completed 112,424, an average response rate of 78.7%.

The authors' advice. For systems starting out they list a unified care model and political commitment, a phased approach starting from identifiers and basic EHRs, user-centred design, data privacy and security from the outset, international standards for data persistence and exchange to avoid vendor lock-in, change management and continuous evaluation. They also say the fragmentation of data in proprietary systems caused inefficiency and duplicated effort, and that the applicability of most of their solutions depends on a robust primary care network and a unified health care model.

Reading notes. This is a Viewpoint by the system's own people, not an independent evaluation, and it reports use, not clinical outcomes. The article's text describes the shared EHR in terms of HL7 CDA, SNOMED CT and LOINC and the patient index in terms of FHIR; this reading found openEHR only among the cited references, not in the description of the architecture. The lead author, Jordi Piera-Jiménez, was later appointed chief executive of openEHR International and is described as a core architect of WHO's DPI-H work; that is context for the reader, not a criticism of the paper. This node's reading is that Catalonia is an example of integrating many vendors' systems through shared identifiers, a normalised shared record and common terminology, rather than replacing them with one system.

## Claims

### Catalonia's shared EHR pools information from 30 electronic medical record systems into a central repository and normalises it to HL7 CDA, SNOMED CT and LOINC on transfer, linked by a unique patient identifier.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### By 29 February 2024, 6,259 Catalan health professionals had prescribed 142,979 electronic patient-reported outcome measures, of which patients completed 112,424, an average response rate of 78.7%.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [A 25-Year Retrospective of Health IT Infrastructure Building: The Example of the Catalonia Region](<https://doi.org/10.2196/58933>)
  - Piera-Jiménez J, Carot-Sans G, Ramiro-Pareta M and 24 co-authors from the Catalan Health Service, the Catalan Department of Health, the Catalan Institute of Health and Catalan hospitals, universities and research groups; Journal of Medical Internet Research 2024;26:e58933, published 18 November 2024. A Viewpoint describing Catalonia's health IT architecture and use over 25 years, with lessons for other systems. The authors declare no conflicts. Open access under CC BY 4.0.
  - Revision: PMID 39556831, PMC11612585; checked 2026-12-10
- [NEWS: Our new CEO: Dr Jordi Piera-Jiménez](<https://openehr.org/news-our-new-ceo-dr-jordi-piera-jimenez/>)
  - openEHR International's announcement of 1 April 2026 appointing the lead author as its CEO and describing him as a core architect of WHO's Digital Public Infrastructure for Health initiative. The organisation's own statement; cited for the author's later role, not for the paper's content.
  - Revision: Cited as recorded in the node's DPI-H record; openehr.org refused requests from this environment on 2026-12-10, so it was not re-read

## Related records

- [openehr](<https://mgifford.github.io/oln/records/openehr/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)
- [health-ehr-interoperability-frictions](<https://mgifford.github.io/oln/records/health-ehr-interoperability-frictions/>)

## Next steps

Find the conference abstracts behind Open Care Commons' openEHR and ePROM figures, or ask the Catalan Health Service directly, before linking Catalonia's ePROMs to openEHR. Read the multimedia appendix for the list of 29 ePROMs.

## Cite this record

Mike Gifford. "A 25-Year Retrospective of Health IT Infrastructure Building: The Example of the Catalonia Region." Mike Gifford \| Open Learning Network, 2026-12-12. https://mgifford.github.io/oln/records/health-catalonia-health-it-retrospective/

Stable identifier: `health-catalonia-health-it-retrospective`
