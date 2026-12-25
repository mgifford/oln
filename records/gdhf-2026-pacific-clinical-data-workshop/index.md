# Pacific Clinical Data for Interoperability (Pacific CDI): a GDHF 2026 workshop

- Record: `gdhf-2026-pacific-clinical-data-workshop`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-12
- AI assistance: Claude Code (Claude): read the agenda data, three Sparked pages and the maintainer's photographs, searched for the initiative, and drafted the record, including the three proposed relations and the editorial reading. It did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/gdhf-2026-pacific-clinical-data-workshop/>

## Summary

A GDHF 2026 workshop, facilitated by CSIRO and the Pacific Community (SPC), presented the Pacific Clinical Data for Interoperability (CDI), a regionally owned effort to agree the clinical data Pacific Island countries and territories record and share. The slides placed the CDI between openEHR, which models what a clinical concept can contain, and HL7 FHIR, which moves data between systems: openEHR informs the CDI, and the CDI gives FHIR its clinical requirements. They described it as adapting the foundations of Australia's AUCDI with Pacific clinicians, as the requirements for a Pacific patient summary, and put governance, ownership and clinician leadership before technical specification. For each element they start from, clinicians make and record one of five decisions: confirm, constrain, extend, defer or remove. No public description of the Pacific CDI was found; AUCDI's published releases were checked.

## Notes

Why this record. The maintainer attended session s128 on the forum's last day and photographed fifteen of its slides in twenty-three photographs: three slides more than once, and one photograph shows only a presenter. Several show the presenters, and none is attached. The slides' footer reads 'Pacific CDI workshop'. This record draws on the published agenda, Sparked's published AUCDI pages and, paraphrased, the slides. It does not report what was said.

The session. Session s128, 'Pacific Common Data Set for Interoperability: A Hands-On Workshop for Clinical Data Modeling', was an in-person interactive workshop on 4 December 2026 from 14:00 to 15:00, tagged Interoperability and Digital Public Infrastructure. Its description says interoperability depends on agreeing which clinical information should be exchanged, not just on adopting technical standards. It draws on the Pacific Common Clinical Data for Interoperability initiative, a regionally owned effort to agree a shared clinical dataset across Pacific Island countries and territories. Facilitated by CSIRO and SPC, it puts participants through the decisions Pacific clinicians, informaticians and policymakers faced in identifying, prioritising and agreeing core clinical data across countries with different systems and levels of digital maturity. The listed speakers come from CSIRO, SPC, Atomica Informatics and Fiji's Ministry of Health and Medical Services.

The aims and the problem the slides set out. This and the next three paragraphs are the presenters' account, read from photographs and paraphrased. The workshop set three aims: that participants could explain why governance and community come before technical implementation, use a structured approach to scope and prioritise clinical data groups for a regional or national interoperability initiative, and name at least two lessons from the Pacific that transfer to their own country or region. Health information rarely travels with the patient. Clinicians move it between settings with paper referrals and verbal handovers, so patients are re-assessed and re-tested at each contact. Open standards and shared clinical data models are well understood; the hard part is getting there with stretched workforces, uneven digital infrastructure and data-sharing governance that is only beginning to take shape. A CDI exists so that information recorded in one place can be read, trusted and used wherever the patient goes next: the next clinic in the same country, a larger hospital on another island, or a specialist team overseas before the patient travels. The slides contrasted a usual path, designed in high-income settings and adapted downward, in which technical specification starts early, governance comes later, clinicians are consulted at the end and adoption struggles, with a Pacific path in which governance and ownership are prerequisites, use cases are agreed before data models, clinicians lead from the first decision, and the work is built for low-resource settings from the start.

How the pieces fit, in the slides. Interoperability works in four layers, and most of the hard work is in the first two: organisational (who agrees, owns and may share: policy, governance, custodianship and agreements between countries), semantic (what the data means: openEHR clinical models, the CDI, and terminologies such as SNOMED CT, LOINC and ICD), syntactic (FHIR resources, profiles and implementation guides) and technical (APIs, networks, health information exchanges, digital signatures and trust frameworks). Three standards do three jobs. openEHR models what a clinical concept can contain, in archetypes peer reviewed by an international clinical community. The CDI is the clinical agreement: the minimum a region agrees to record and share, chosen from those models, clinically driven, technology agnostic and endorsable by a ministry. FHIR moves the data, through profiles and implementation guides that implement the CDI's requirements and give vendors testable conformance. In the slides' summary, openEHR informs the CDI, the CDI gives FHIR its clinical requirements, and clinicians own what is recorded while technical teams own how. One agreement can then serve FHIR, openEHR-based systems, forms and reporting, and outlive any one vendor or policy choice, with every FHIR profile element traceable to an agreed clinical requirement. The end-to-end pattern runs from a clinical requirement agreed with clinicians, to openEHR archetypes, to the CDI's data groups, elements and value sets, to FHIR profiles, to conformance testing, for example at connectathons. In Australia, AUCDI, informed by openEHR and refined by Australian clinicians, sets the requirements for AU Core and the AU Patient Summary. The Pacific CDI adapts the same foundations with Pacific clinicians, as the requirements for a Pacific IPS.

How the Pacific got here, in the slides. Co-design workshops and standards masterclasses with Fiji's Ministry of Health and Medical Services, SPC and the Pacific Health Information Network (PHIN) in 2024 and 2025. In March 2025, PHIN's annual meeting recommended a regional Centre of Excellence, shared adoption of standards and a training plan. In April 2026, more than 90 participants from 15 Pacific Island countries and territories co-designed the initial concept at a bootcamp in Nadi. In October 2026, at a bootcamp in Sydney, clinicians from the four PHIT countries took the lead as a 'Pioneer Group'. The regional consensus is shared Pacific foundations that each country adapts, rather than each building alone. Six lessons were drawn from AUCDI: start with the core (Sparked began with the patient summary and grew release by release); clinicians decide first, and technical groups follow; co-design with clinical, technical, government, industry and consumer participants together; release, then improve, with published releases and an open backlog; test with real systems, through test kits, connectathons and reference implementations; and adapt rather than adopt, since every element is a Pacific decision. A last slide summarised AUCDI Release 3, for the core, patient summary, chronic condition management and eRequesting use cases, in nine areas: key clinical data, vital signs, health behaviours, social determinants of health, women's health, care planning, interventions, functional and developmental status, and patient context, which includes a sex and gender summary.

What the presenters took from it, in the slides. Three lessons from the Pacific so far. Governance is not a downstream problem: where it is missing or contested, even technically sound standards struggle to be adopted. Co-design is quality assurance: standards built without the clinicians who use them miss local terms, patterns of practice and the data that matters at the point of care. Sequence matters: agreeing priority use cases comes first, and agreement on data elements, which is harder, depends on it. A slide presented as the principle behind clinically led design argued that data that means nothing to the clinician who records it cannot be safe for the clinician who receives it. The hands-on method does not start from a blank page. Beginning from AUCDI and the IPS, Pacific clinicians make one explicit decision for each data element and record the reason: confirm (adopt it as it stands, for example allergy substance and reaction), constrain (narrow its scope or values, for example medicines limited to national essential medicines lists), extend (add a Pacific element, for example suki and brus as types of tobacco), defer (important, but later, for example genomic results) or remove (not applicable, for example administrative items used only in Australia). The slide marks these examples as illustrative; the Pacific working group makes the real decisions. The closing slide addressed three audiences. Country teams should sequence the work, establishing governance and agreeing use cases before specifying data models. Development partners and donors should fund ownership, not only systems, because community ownership and political support decide success rather than being soft factors. Standards bodies and regional networks can reuse a co-designed, community-led process that works in a low-resource regional setting. It offered the workshop's use-case mapping and data prioritisation activities for reuse, but its link was a placeholder, so no link or licence is recorded here.

Names. The agenda's title says 'Common Data Set for Interoperability' and its description 'Common Clinical Data for Interoperability'. The slides expand CDI as 'Clinical Data for Interoperability', the same phrase as in Australia's AUCDI, and this record follows the slides. They do not expand IPS; the forum's agenda uses it for the International Patient Summary, including in s252, a Discovery Stage session on 3 December preparing an IPS connectathon in which labs from Pacific Island countries were to take part. PHIN is expanded in a speaker biography in the agenda.

What the public sources confirm, and what they do not. Sparked's pages confirm the AUCDI side: Release 1 was published in June 2024, matching the slide's 'published releases since June 2024', and the final Release 3 on 29 June 2026. Release 3's summary of changes lists five new data groups, among them functional ability, whose model covers ability and difficulty, reasons for difficulty, assessment conditions and assistive devices, and it includes a sex and gender summary. A web search on 4 December 2026 found no public page for the Pacific CDI from SPC or CSIRO, so its data groups, its governance, its licence and the endorsements the slides describe are not confirmed here. The PHIN meeting and the Nadi and Sydney bootcamps were not checked.

Editorial reading, not a source claim. The workshop described the boundary OLN's health records already keep: openEHR for clinical modelling and FHIR for exchange, as in the Open Care Commons decisions recorded in govstack-health-relationships. It adds the piece those records lack, a clinical agreement in the middle that a region owns and a ministry can endorse and procure against. That middle layer is also where the organisational layer's questions get answered, which is why the slides put governance first. Two details matter for who the data serves. AUCDI Release 3's functional ability group, with assistive devices and reasons for difficulty, is where disability becomes visible in clinical data, and its sex and gender summary sits apart from women's health, the distinction the gender record draws. Whether the Pacific CDI confirms, constrains, defers or removes each is, in the slides' own terms, a Pacific decision, and the first thing to ask. The five decisions are what would make the agreement reviewable. A published log of each element's decision and its reason would show other regions what was adapted and why, and is the evidence that could turn this record's proposed relations into documented ones. The closing slide offered its activities for reuse; reuse needs a stated licence as well as a link, and the slide gave neither. The 'usual path' slide is the presenters' framing of other programmes, not evidence about them.

## Claims

### At GDHF 2026, an interactive workshop facilitated by CSIRO and the Pacific Community took participants through the decisions Pacific clinicians, informaticians and policymakers faced in identifying, prioritising and agreeing core clinical data across countries with different systems and levels of digital maturity.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The workshop's description says interoperability depends on agreeing which clinical information should be exchanged, not just on adopting technical standards, and describes the Pacific Common Clinical Data for Interoperability initiative as a regionally owned effort to agree a shared clinical dataset across Pacific Island countries and territories.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### AUCDI Release 1 was published in June 2024 and focused on core data elements already present in most clinical systems. The final version of Release 3 was published on 29 June 2026.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### AUCDI Release 3 adds five data groups, among them functional ability, whose information model covers ability and difficulty, reasons for difficulty, assessment conditions and assistive devices. Release 3 also includes a sex and gender summary data group.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Global Digital Health Forum 2026: agenda data](<https://www.gdhf.digital/js/agenda-2026.js>)
  - Session s128, 4 December 2026, 14:00 to 15:00, 'Pacific Common Data Set for Interoperability: A Hands-On Workshop for Clinical Data Modeling', its description and its listed speakers' organisations.
  - Revision: Checked 2026-12-04
- [Australian Clinical Data for Interoperability (AUCDI) - Sparked](<https://sparked.csiro.au/index.php/products-resources/aucdi/>)
  - Sparked's AUCDI page: what AUCDI is, its iterative releases, and that Release 1, published in June 2024, concentrated on the 'core of the core' data elements.
  - Revision: Checked 2026-12-04
- [AUCDI Release 3 - Sparked](<https://sparked.csiro.au/index.php/products-resources/aucdi/aucdi-release-3/>)
  - The final version of AUCDI Release 3 was published on 29 June 2026. Its scope excludes patient administration, system information, workflow and billing, and consent and security; each data group is a standalone module.
  - Revision: Checked 2026-12-04
- [Australian Clinical Data for Interoperability Release 3: Summary of Changes (June 2026)](<https://sparked.csiro.au/wp-content/uploads/2026/06/AUCDI-R3-Summary-of-Changes-1.pdf>)
  - Five new data groups (functional ability, head circumference, health assessment, medical device, vaping summary), three groups taken from AU eRequesting R1, and per-group changes, including a functional ability model covering ability and difficulty, reasons for difficulty, assessment conditions and assistive devices.
  - Revision: Read 2026-12-04

## Related records

- [gdhf-2026-pacific-digital-health-academy](<https://mgifford.github.io/oln/records/gdhf-2026-pacific-digital-health-academy/>)
- [sparked-csiro](<https://mgifford.github.io/oln/records/sparked-csiro/>)
- [govstack-health-relationships](<https://mgifford.github.io/oln/records/govstack-health-relationships/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [gdhf-2026-gender-digital-health](<https://mgifford.github.io/oln/records/gdhf-2026-gender-digital-health/>)

## Next steps

Maintainer: add your notes from the workshop, especially the hands-on exercise. Ask SPC or CSIRO whether the Pacific CDI's data groups, governance arrangements and licence are published, which countries and territories have endorsed it, and whether it keeps AUCDI's functional ability and sex and gender summary groups. Ask the presenters for the link to the use-case mapping and data prioritisation activities the closing slide offered for reuse, and their licence, and whether the per-element decisions and their reasons are published. Ask how the Centre of Excellence and training plan PHIN recommended relate to the proposed Pacific Digital Health Academy, and whether the Pacific IPS will be tested at the IPS connectathon prepared in s252. When a Pacific CDI release is published, read it and change the three proposed relations to documented if it supports them.

## Cite this record

Mike Gifford. "Pacific Clinical Data for Interoperability (Pacific CDI): a GDHF 2026 workshop." Mike Gifford \| Open Learning Network, 2026-12-12. https://mgifford.github.io/oln/records/gdhf-2026-pacific-clinical-data-workshop/

Stable identifier: `gdhf-2026-pacific-clinical-data-workshop`
