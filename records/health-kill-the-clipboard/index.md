# Kill the Clipboard: patient-controlled QR sharing of health summaries in the US

- Record: `health-kill-the-clipboard`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): Read the CMS pages, the SHL and SHC specifications, the CMS reader repository and the peer-reviewed case report, and drafted the record; did not verify or approve it
- AI assistance: Claude Code (Claude): read the HL7 implementation guide's home page and publication history at the maintainer's request, starting from the Open Care Commons Kill the Clipboard note, and added it as a source; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-kill-the-clipboard/>

## Summary

Kill the Clipboard is a voluntary CMS-led initiative, announced on 30 July 2025, that asks patients to retrieve their health records from CMS Aligned Networks or personal health record apps and share them with providers through a QR code or a Smart Health Card/Link carrying FHIR data. The QR code is a SMART Health Link: an encrypted pointer to a manifest and a decryption key, not the medical record itself, with optional expiry, passcode and revocation. A peer-reviewed case report describes four implementations (Washington State, New Brunswick and Nova Scotia, the Hajj pilgrimage through WHO's GDHCN, and the CommonHealth app) and reports preliminary benefits alongside unresolved problems of reconciliation, terminology, provenance, security and smartphone access.

## Notes

What the campaign is. CMS announced the Health Tech Ecosystem and its Interoperability Framework at a White House event on 30 July 2025. The press release says more than 60 companies pledged, including 21 networks, 11 health systems or providers and seven EHRs; the framework reached general availability in July 2026. Kill the Clipboard is one of the early pledge categories. The pledge asks participants to let patients retrieve their records from CMS Aligned Networks or personal health record apps and share them with providers through QR codes or Smart Health Cards/Links using FHIR bundles, and, where possible, to return the visit record to the patient in the same format. The goal is to replace repeated paper intake forms and the information gaps they create.

What the QR code actually is. CMS's provider guide is explicit that the QR code is not an ordinary barcode and does not contain the medical record. It is a SMART Health Link (SHL), an encrypted pointer to a manifest of files on the patient's app server, with the decryption key carried in the link. The SHL protocol specifies a manifest URL with at least 256 bits of entropy, a 43-character base64url key, optional expiry, a passcode flag and other flags; the payload is base64url-encoded JSON prefixed with \`shlink:/\`. A photograph of the code therefore does not by itself contain the chart, though the code can still be used by anyone who obtains it unless a passcode or expiry is set. The CMS guide describes the patient as proving identity with a high-assurance credential (IAL2/AAL2) when setting up the app, and as sharing their own records under the HIPAA right of access (45 CFR 164.524).

What data moves. The CMS guide says the reader receives structured FHIR R4 (US Core) covering USCDI v3: demographics, medications, allergies, conditions, immunizations, vital signs, lab results, care team and insurance card, with unstructured documents as FHIR DocumentReference attachments. The peer-reviewed case report describes the International Patient Summary (IPS) as the summary container: a 16-section document whose mandatory sections are allergies, medications and problems. SNOMED CT is recommended for encoding but not required, and national vocabularies such as CVX for immunizations are mapped only partially. The visit record is meant to return to the patient in FHIR through the same channel.

How a provider reads it. CMS describes two paths: an EHR with built-in SHL reading, or an independent reader. The independent reader can be a hosted service or the CMS open-source reader, published under the MIT licence on the CMSgov GitHub organisation; it runs as a static browser scanner, with an optional CORS proxy and a sidecar for routing. The reader outputs FHIR R4 (US Core), which CMS presents as reducing dependence on a particular EHR vendor.

The evidence from four implementations. The case report, published in Applied Clinical Informatics in July 2026, describes Washington State's WA Verify and Washington Health Summary (WA Verify since 2021, 52 languages, nearly two million uses; WAHS from 2023 using FHIR IPS and SHLs), Canada's Pan-Canadian Patient Summary and New Brunswick's MyHealthNB (2024) followed by Nova Scotia (2025), the Hajj pilgrimage through WHO's Global Digital Health Certification Network (GDHCN) from 2024 (more than 200,000 pilgrims, 80-plus member states, a more constrained Verified Health Link accessible only to trusted providers), and the CommonHealth app, which gathers FHIR data from many US sources and packages it as an IPS and SHL on the phone. The report says the same technical pattern can start as a viewable summary for manual intake and later become a programmatic import.

What the evidence does not show. The authors are careful: evidence of clinical benefit is preliminary and partly anecdotal. The New Brunswick survey compared 107 users with 778 non-users and reports better emergency preparedness, less care duplication, lower emergency-department use and higher engagement, but it is a small cross-sectional sample subject to response and selection bias. The report also lists unresolved problems: clinicians still have to reconfirm and reconcile the data; organisations generate summaries with different terminologies and content; some IPS sections go beyond intake; SHL passcodes, expiry and revocation are optional and not required of an SHL server, so access can be anonymous; provenance of patient- versus provider-authored content is available in FHIR but not commonly adopted; and QR sharing assumes a smartphone and QR literacy, which excludes some people, so printed codes and link sharing matter.

A tension to keep visible. CMS's guide describes the arriving history as 'verified' and says the QR is the proof of identity. The case report says the data still require reconfirmation and reconciliation with verified institutional records, and that provenance is not commonly adopted. Those are not the same claim. A procurement or clinical team should ask what exactly was verified, by whom, at what assurance level, and what the receiving clinician is expected to re-check.

Accessibility and equity. A QR code is a visual, camera-mediated interface. The CMS guide and the case report both point to alternatives: printed QR codes, a copied link, image sharing, and staff assistance. Washington's 52-language access is a positive example, not a general guarantee. A QR workflow should be tested with disabled people, older people, people without smartphones and people on low bandwidth, and it should not be the only way to complete intake. This is an OLN reading, not a CMS claim.

The HL7 standard. SMART Health Cards and Links are now also an HL7 FHIR Implementation Guide: version 1.0.0, STU 1, trial use at maturity level 4, sponsored by the FHIR Infrastructure work group and published on 22 July 2025, with Josh Mandel as editor. It brings the Health Cards specification and the Health Links protocol into one guide, based on FHIR R4 and usable with R4B, and lists uses beyond intake, such as an insurance member ID at check-in, a school checking a child's immunisations, a ticket to lab results when they are ready, and time-limited or ongoing access for a provider. A conformance claim should name this guide and its version rather than the earlier specification sites, which this record cites for the details of the protocol.

Relationship to OLN's health records. This is a US policy and implementation story about patient-mediated exchange, not a new clinical standard. It depends on FHIR R4, the IPS and the SHL specification. It complements OLN's records on health interoperability, the health standards map, Open Health Stack, cross-border data sharing and the WHO/ITU DPI-H architecture. It does not establish that any particular product is conformant, accessible or secure, and it is not an endorsement of the pledgees.

Cautions. No vendor is named here and no product is evaluated. The CMS pages are US government pages; the case report is CC BY; the SMART Health Cards and Links specifications are CC BY 4.0; the CMS reader is MIT. The record describes the model and the published evidence, not a procurement recommendation.

## Claims

### CMS announced the Health Tech Ecosystem and its Interoperability Framework on 30 July 2025, with Kill the Clipboard as an early pledge category.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The pledge asks patients to retrieve records from CMS Aligned Networks or personal health record apps and share them via QR codes or Smart Health Cards/Links using FHIR bundles, with visit records returned in the same format where possible.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The QR code is a SMART Health Link, an encrypted pointer to a manifest with a decryption key, not the medical record itself; expiry, passcode and revocation are optional.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The CMS guide describes a FHIR R4 US Core payload covering USCDI v3, while the case report describes the International Patient Summary as a 16-section container with mandatory allergies, medications and problems.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Providers can read the code through an EHR with built-in SHL support or an independent reader, including CMS's MIT-licensed open-source reader.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The case report describes implementations in Washington State, New Brunswick and Nova Scotia, the Hajj pilgrimage through WHO's GDHCN, and the CommonHealth app.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The case report calls clinical benefit preliminary and partly anecdotal; the New Brunswick survey compared 107 users with 778 non-users and is subject to response and selection bias.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### SHL passcodes, expiry and revocation are optional and not required of an SHL server, so access can be anonymous; provenance of patient- versus provider-authored content is available in FHIR but not commonly adopted.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [White House, Tech Leaders Commit to Create Patient-Centric Healthcare Ecosystem](<https://www.cms.gov/newsroom/press-releases/white-house-tech-leaders-commit-create-patient-centric-healthcare-ecosystem>)
  - CMS press release dated 30 July 2025: more than 60 companies pledged, including 21 networks, 11 health systems or providers and seven EHRs; describes Kill the Clipboard as an early use case and the Interoperability Framework as voluntary criteria.
  - Revision: Published 2025-07-30; checked 2026-12-04
- [Kill the Clipboard](<https://www.cms.gov/health-tech-ecosystem/early-adopters/kill-the-clipboard>)
  - The pledge: patients retrieve records from CMS Aligned Networks or personal health record apps and share them with providers via QR codes or Smart Health Cards/Links using FHIR bundles, with visit records returned in the same format where possible.
  - Revision: Checked 2026-12-04
- [Provider Kill the Clipboard Guide](<https://www.cms.gov/initiatives/health-technology-ecosystem/overview/health-tech-ecosystem-categories/provider-kill-clipboard-guide>)
  - The QR code is a SMART Health Link, not the data; describes the IAL2/AAL2 identity, HIPAA right of access, FHIR R4 US Core/USCDI v3 payload, EHR and independent reader paths, and the MIT-licensed open-source reader.
  - Revision: Checked 2026-12-04
- [Interoperability Framework](<https://www.cms.gov/initiatives/health-technology-ecosystem/overview/interoperability-framework>)
  - Describes the voluntary CMS Interoperability Framework and CMS Aligned Networks, the first cohort of early adopters and general availability in July 2026.
  - Revision: Checked 2026-12-04
- [Kill the Clipboard QR code reader](<https://github.com/CMSgov/kill-the-clipboard-qr-code-reader>)
  - CMS's open-source SHL reader: MIT licence, created 2026-03-06, last push 2026-10-04; browser scanner, optional CORS proxy and sidecar.
  - Revision: main branch; checked 2026-12-04
- [SHL Protocol Specification](<https://docs.smarthealthit.org/smart-health-links/spec>)
  - Defines the SMART Health Link: manifest URL with at least 256 bits of entropy, 43-character key, optional expiry and passcode flags, an encrypted manifest and a \`shlink:/\` payload.
  - Revision: Checked 2026-12-04
- [SMART Health Cards Framework](<https://spec.smarthealth.cards/>)
  - Version 1.4.0, stable; describes signed health cards, QR encoding and the relationship to SMART Health Links; licensed CC BY 4.0.
  - Revision: Framework 1.4.0; checked 2026-12-04
- [From Pandemic Response to Kill the Clipboard: Patient-Controlled Sharing of Health Data Using International Patient Summary (IPS) and QR codes](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13354518/>)
  - Peer-reviewed case report in Applied Clinical Informatics 2026;17(3):559-567, CC BY; describes four implementations and reports preliminary benefits, the New Brunswick survey and the workflow, content, security and access limitations.
  - Revision: Published 2026-07-10; DOI 10.1055/a-2902-8515; checked 2026-12-04
- [SMART Health Cards and Links IG v1.0.0](<https://hl7.org/fhir/uv/smart-health-cards-and-links/>)
  - The HL7 FHIR Implementation Guide for SMART Health Cards and Links, version 1.0.0 (STU 1), trial use, maturity level 4, sponsored by the HL7 FHIR Infrastructure work group; editor Josh Mandel. Combines the Health Cards specification and the Health Links protocol, based on FHIR R4. The guide is copyright 2024 onward HL7 International and Boston Children's Hospital; no licence for the guide itself was found on the home page.
  - Revision: Version 1.0.0, published 2025-07-22; checked 2026-12-10

## Related records

- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [health-cross-border-data-sharing](<https://mgifford.github.io/oln/records/health-cross-border-data-sharing/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [health-clinical-systems](<https://mgifford.github.io/oln/records/health-clinical-systems/>)

## Next steps

Test one real QR intake flow with disabled and older users, a printed code, a copied link and a phone with a small screen. Ask CMS or a pledgee what 'verified' means in practice: which identity assurance level, which data provenance, and what the receiving clinician must re-check. Obtain a security review of a deployed SHL reader and a sample of real FHIR payloads. Compare the IPS content with what a typical intake form actually asks.

## Cite this record

Mike Gifford. "Kill the Clipboard: patient-controlled QR sharing of health summaries in the US." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/health-kill-the-clipboard/

Stable identifier: `health-kill-the-clipboard`
