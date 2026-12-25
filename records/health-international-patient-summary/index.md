# The International Patient Summary: a minimal cross-border record and the standards behind it

- Record: `health-international-patient-summary`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-12
- AI assistance: DeepSeek Harness (deepseek-flash): Read the four requested sources, the HL7 IG, the FHIR R4 specification and the QR case report, and drafted the record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-international-patient-summary/>

## Summary

The International Patient Summary (IPS) is a minimal, non-exhaustive set of clinical data for unplanned care across borders, defined in ISO 27269 and EN 17269:2019 and implemented through HL7 FHIR and CDA specifications. It has a small mandatory core (patient attributes, allergies and intolerances, medication summary, problems and provenance, with cross-border data conditional) and a wider set of sections. Canada, the EU and other jurisdictions use it, but the evidence of benefit is largely indirect and conformance to the standard does not by itself produce technical interoperability.

## Notes

What the IPS is. The IPS is an electronic health record extract containing essential healthcare information about a person. It is designed for unplanned, cross-border care, but it is also used in planned care and inside national and local systems. It is deliberately minimal and non-exhaustive, specialty-agnostic and condition-independent: a small, reusable core rather than a full record. ISO 27269 defines the data set; EN 17269:2019 is the European standard; HL7 publishes FHIR and CDA representations.

The standards stack. The work is coordinated through the Joint Initiative Council, with CEN/TC 251, HL7 International, IHE International, ISO/TC 215 and SNOMED International. The CEN standard gives the abstract data set and its conformance rules. HL7 gives the FHIR Implementation Guide and CDA templates. IHE gives exchange profiles. National and regional implementation guides adapt the content and the plumbing. This division matters: the IPS standard defines what a summary contains, not how a particular exchange is secured or operated.

What is mandatory. The final draft of EN 17269:2019 (FprEN 17269:2019, published on the EU health site for formal vote) says a conformant IPS Document has six mandatory data blocks: patient attributes, allergies and intolerances, medication summary, problems, provenance, and, for cross-border use, cross-border data. The case report counts sixteen sections in the FHIR IPS, including immunisations, results, procedures, vital signs, plan of care and social history. The peer-reviewed case report on QR sharing describes the mandatory sections as allergies, medications and problems, which is a narrower reading than the CEN conformance clause. A reader should check which specification and which conformance profile a claim is made against.

Terminology. SNOMED CT is recommended for encoding clinical content, not required. National vocabularies such as CVX for immunisations are mapped to SNOMED only partially. This is one reason two conformant summaries can carry the same clinical fact in different codes.

The four sources requested, with their status. The HL7 FHIR IPS Implementation Guide at build.fhir.org is the continuous build for version 2.0.1 (STU 2), maturity level 3; the page says it is not an authorized publication and changes regularly, so a conformance claim should cite a published version, not the build. The international-patient-summary.net site is the global coordination and implementation hub, not a standard; it hosts the Joint Initiative Council, implementation registry, tools and jurisdictional guides. The EU PDF is FprEN 17269:2019, a final draft European Standard at formal-vote stage, with the data-set definitions and conformance rules; the published standard is EN 17269:2019. The Canadian white paper is a CHIEF Executive Forum report (October 2021) funded by Canada Health Infoway; it is an industry white paper, not a peer-reviewed evaluation, and it says there have been almost no formal evaluations of IPS usage and benefits.

What the Canadian paper adds. It sets out the expected value (care across provinces and borders, fewer repeated tests and prescriptions, better decisions, fewer readmissions) and the obstacles (clinician time and compensation, education, funding, lengthy harmonisation, no common evaluation method). Its benefit evidence is largely indirect: it draws on health information exchange studies and on England's NHS summary care record evaluation rather than on IPS-specific trials. That is useful context, but it is not proof that IPS changes outcomes.

Adoption. Canada has a Pan-Canadian Patient Summary based on the FHIR IPS, with New Brunswick and Nova Scotia sharing summaries with patients; the EU's patient-summary work fed the standard; Brazil, Australia and other jurisdictions have selected IPS as a basis for summary exchange. The WHO Global Digital Health Certification Network uses an IPS with QR codes for the Hajj pilgrimage. The IPS website maintains an implementation registry. These are adoption signals, not evidence that every implementation is conformant or clinically effective.

Limits. The CEN standard says compliance with it does not imply automatic technical interoperability; that requires the associated technical specifications and implementation guides. Two implementations can be conformant and still differ in terminology, section content, provenance and patient matching. Workflow matters: a clinician still has to reconcile the summary with local records. The evidence base is thin, and the benefits claimed in white papers are largely extrapolated from health information exchange.

Relationship to Kill the Clipboard. The IPS is the payload; a SMART Health Link is the encrypted pointer; a QR code is one way to present the link. Kill the Clipboard is a US adoption campaign that uses IPS and FHIR; it is not the IPS standard. See health-kill-the-clipboard for the QR mechanics and the four implementations.

What this record does not claim. It does not claim that IPS is mandatory in any jurisdiction, that a particular product is conformant, or that IPS adoption improves outcomes. It does not reproduce the standards; it points to them and records their status.

## Claims

### The IPS is a minimal, non-exhaustive set of clinical data designed for unplanned cross-border care and also used in planned and local care.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The IPS is defined in ISO 27269 and EN 17269:2019; HL7 publishes FHIR and CDA representations, and the work is coordinated through the Joint Initiative Council.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### FprEN 17269:2019 makes six data blocks mandatory, including patient attributes, allergies, medication summary, problems, provenance and conditional cross-border data; the HL7 IG describes a wider set of sections.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The HL7 FHIR IPS IG at build.fhir.org is the continuous build for version 2.0.1 (STU 2), not an authorized publication.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Canada, the EU and other jurisdictions use IPS-based summaries; the WHO GDHCN uses an IPS with QR codes for the Hajj pilgrimage.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The Canadian white paper says there have been almost no formal evaluations of IPS usage and benefits, so its benefit claims draw on health information exchange and NHS summary care record evidence.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Conformance to the IPS standard does not by itself produce technical interoperability; terminology, section content, provenance and workflow still vary between implementations.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [International Patient Summary Implementation Guide 2.0.1 (STU 2, continuous build)](<https://build.fhir.org/ig/HL7/fhir-ips/en/>)
  - The HL7 FHIR IG: version 2.0.1, STU 2, maturity level 3, based on ISO 27269; the page says it is the continuous build, not an authorized publication, and changes regularly.
  - Revision: 2.0.1 - STU 2; checked 2026-12-04
- [The International Patient Summary: key health data, worldwide](<https://international-patient-summary.net/>)
  - The global coordination and implementation hub: describes the IPS as a minimal, non-exhaustive set of basic clinical data; names the Joint Initiative Council and CEN/TC 251, HL7, IHE, ISO/TC 215 and SNOMED International; hosts implementation guidance and a registry.
  - Revision: Checked 2026-12-04
- [FprEN 17269:2019: Health informatics - The International Patient Summary](<https://health.ec.europa.eu/system/files/2019-07/ev_20190611_co123_en_0.pdf>)
  - CEN/TC 251 final draft European Standard at formal-vote stage; defines the abstract IPS data set, conformance rules and the six mandatory data blocks, and says conformance does not imply automatic technical interoperability.
  - Revision: FprEN 17269:2019 final draft; checked 2026-12-04
- [The Value of the International Patient Summary in Canada](<https://digitalhealthcanada.com/wp-content/uploads/2022/06/Value-of-the-IPS-in-Canada-v11-03-2021.pdf>)
  - CHIEF Executive Forum white paper, October 2021, funded by Canada Health Infoway: expected value, international adoption, obstacles, lessons and indirect benefit evidence; says there have been almost no formal evaluations of IPS usage and benefits.
  - Revision: October 2021; checked 2026-12-04
- [From Pandemic Response to Kill the Clipboard: Patient-Controlled Sharing of Health Data Using International Patient Summary (IPS) and QR codes](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13354518/>)
  - Peer-reviewed case report, CC BY, describing four IPS/QR implementations and the content, terminology, security and access limitations; describes the IPS as a 16-section container with mandatory allergies, medications and problems.
  - Revision: Published 2026-07-10; DOI 10.1055/a-2902-8515; checked 2026-12-04
- [HL7 FHIR R4](<https://hl7.org/fhir/R4/>)
  - The FHIR 4.0.1 specification that the HL7 IPS IG profiles for the FHIR representation.
  - Revision: FHIR 4.0.1; checked 2026-12-04

## Related records

- [health-kill-the-clipboard](<https://mgifford.github.io/oln/records/health-kill-the-clipboard/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [health-clinical-systems](<https://mgifford.github.io/oln/records/health-clinical-systems/>)

## Next steps

Obtain the published EN 17269:2019 and a published HL7 IG release, and compare their mandatory sections with the build and the final draft. Test one IPS sample against the HL7 IG validator. Compare the IPS sections with a real intake form and with the FHIR US Core payload used by Kill the Clipboard. Record which jurisdictions mandate or recommend IPS and under what legal basis.

## Cite this record

Mike Gifford. "The International Patient Summary: a minimal cross-border record and the standards behind it." Mike Gifford \| Open Learning Network, 2026-12-12. https://mgifford.github.io/oln/records/health-international-patient-summary/

Stable identifier: `health-international-patient-summary`
