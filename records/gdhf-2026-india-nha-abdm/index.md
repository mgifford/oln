# GDHF 2026: India's National Health Authority on ABDM, health AI and governed data access

- Record: `gdhf-2026-india-nha-abdm`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-02
- Updated: 2026-12-04
- AI assistance: Claude Code (Claude): read the slides from the maintainer's photographs, searched for and read the forum and government pages cited, and drafted the record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/gdhf-2026-india-nha-abdm/>

## Summary

A main-stage talk at the Global Digital Health Forum 2026, with National Health Authority slides, set out ABDM at national scale and five related initiatives: the SAHI strategy and BODH platform for health AI, a Secure Data Environment for researchers, a voice scribe for outpatient notes, and Aarogya Setu 2.0. Government sources from mid-2026 confirm SAHI, BODH, Aarogya Setu 2.0 and the claims hackathon, and give lower ABDM totals than the slides; the research environment and voice scribe have no public documentation yet.

## Notes

Recorded on 2 December 2026, the forum's first day, from photographs supplied by the maintainer. Five slides were readable; the wording below is a reading of photographs, not a quotation from a published deck. The slides carry the logo of India's National Health Authority (NHA), and the organisers' on-screen caption named the presenter as Dr Piyush Singla, Ministry of Health and Family Welfare, India. The talk was given on the main stage with a three-person panel seated; the panellists are not identified in the photographs and are not recorded here. The session title is not visible, the full agenda is behind registration, and the forum's public speakers page does not list the presenter, so the session cannot yet be cited.

ABDM at scale. The first slide describes the Ayushman Bharat Digital Mission (ABDM) as the world's largest consent-based digital health ecosystem, built on open standards and APIs (FHIR, ICD-11, SNOMED CT, LOINC), privacy and security by design (explicit, informed, purpose-specific consent for data exchange), a federated architecture in which data stays at source, and inclusive design (offline modes, multiple languages, assisted onboarding). It reports 989 million ABHA health IDs created, 1.31 billion digital health records linked, 624,000 verified health facilities, 1.44 million verified healthcare professionals and 293,000 active facilities using ABDM-integrated software. The government's July 2026 backgrounder gives over 93 crore (930 million) ABHA accounts and over 104 crore (1.04 billion) linked records, and says there is no central government server holding the records and that new apps must pass a sandbox and a security audit before connecting. The slide's higher totals five months later are plausible growth but were not checked, and the facility and professional counts were not checked against the ABDM dashboard.

SAHI and BODH. The second slide says both were launched at the India AI Impact Summit in February 2026: SAHI, the Strategy for AI in Healthcare for India, which the slide calls the first comprehensive national AI-in-health strategy from the Global South, with five pillars (governance, regulation and trust; health data and digital infrastructure; workforce, institutional capacity and change management; research, innovation and evidence generation; ecosystem enablement and global leadership), and BODH, the Benchmarking Open Data Platform for Health AI, described as an open platform for validating and benchmarking health AI models for researchers, developers, regulators and innovators, privacy-first, federated by design and open access. The government backgrounder confirms the launch and describes BODH as a secure, federated ecosystem where developers train models on-site without access to raw patient data and receive only model weights. Two things follow. The 'open' in BODH is open access to a service, not open data: by the government's own account the data is not released. And the slide frames BODH as benchmarking while the backgrounder describes training; they may be two functions of one platform, and neither source settles it. The SAHI strategy document itself was not read, so the five pillars are the slide's.

NHA Secure Data Environment. The third slide describes governed access to national health data for research, analytics and AI without the data leaving the NHA: code comes to the data in secure sandboxes and nothing is downloaded; the data is de-identified and coded, with PM-JAY insurance claims (over 13 crore admissions) held as FHIR with SNOMED CT; the NHA reviews every result before release and logs all access. The components named are an airlocked compute service with a choice of compute tier, paid for according to use; per-user CPU and GPU sandboxes with provision for model training; a gated gateway to hosted language models with rate limits, token budgets and full logging; and secure applications for research access, national competitions with automated leaderboards, and model benchmarking. Editorial reading, not a source claim: this is the pattern usually called a trusted research environment. No public description of the Secure Data Environment was found. The slides do not say what legal basis or consent covers research use of PM-JAY claims data, and charging for compute bears on who can use it.

The same slide cites the AB PM-JAY Auto-Adjudication Hackathon as a use: over 500 participants, about 400 GPU sandboxes and zero data egress. IndiaAI's call confirms the hackathon, its three problem statements (clinical document classification and treatment-guideline compliance, radiological image checks against claimed conditions, and document forgery detection), data shared with participants on 14 April 2026 and a finale at IISc Bengaluru on 8 and 9 May 2026. The call does not describe the sandbox arrangement, so the GPU, egress and participant figures were not checked; press coverage gives other participant counts, which were not reconciled.

NHA Voice Scribe. The fourth slide frames a problem (the doctor types while the patient talks, attention moves to the keyboard, and the record ends up thin) and a six-step flow inside an existing hospital or EMR system: start the consultation, launch voice-to-text, record and transcribe the conversation, generate a structured clinical draft, have the doctor review, edit and approve it, and return the record to the HMIS or EMR linked to the patient's health record. Claimed benefits are less documentation effort, faster and more structured records, and better continuity of care. No public source was found. The slide does not say which languages are supported, how accuracy is measured across accents and speech patterns, where audio is processed or kept, or how patients consent to being recorded.

Aarogya Setu 2.0. The fifth slide presents the former COVID-19 contact-tracing app as the national health app: tracking blood sugar, blood pressure and other indicators; medication and test reminders and personal goals; reporting symptoms and side-effects; scanning documents with AI extraction; AI-driven trend insights from uploaded and ABDM-linked records; finding the nearest facility; and real-time blood availability. The government backgrounder matches: launched on 29 June 2026 by the health minister as a citizen-facing ABDM app, with OCR-backed reports, AI-driven insights combining uploaded and ABDM-linked records, and blood availability through e-RaktKosh. The app's accessibility was not assessed.

Across the talk the closing line was that citizens control their own records while researchers get governed access to de-identified data, both built on consent and trust. The public sources support the federated, consent-based design of record sharing within ABDM; they do not yet document the research environment or the voice scribe, which is where the consent question is hardest. None of the slides mentions open-source code; the openness claimed is of standards, APIs and access.

## Claims

### By the government's July 2026 count, ABDM had over 93 crore ABHA accounts and over 104 crore linked health records.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### ABDM health records stay with the facility that created them and are shared within the network only with the patient's consent; there is no central government records server.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### SAHI and BODH were launched at the India AI Impact Summit in February 2026, and the government describes BODH as a federated platform where models are trained on-site without access to raw patient data.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Aarogya Setu 2.0, launched on 29 June 2026, is the citizen-facing ABDM app, with OCR-backed record digitisation, AI-driven trend insights and real-time blood availability.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The AB PM-JAY Auto-Adjudication Hackathon set three claims-processing problems, shared data with participants on 14 April 2026 and held its finale on 8 and 9 May 2026 at IISc Bengaluru.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Global Digital Health Forum 2026: programme overview](<https://www.gdhf.digital/programme>)
  - Programme overview: day one has an opening plenary, plenary sessions and an open ministerial plenary; the full agenda, with session titles and speakers, is behind registration. It does not list this talk.
  - Revision: Checked 2026-12-02
- [Global Digital Health Forum 2026: speakers](<https://www.gdhf.digital/speakers-2026>)
  - Public speakers list as of the check. It includes a Ministry of Health and Family Welfare speaker but not the presenter named in the on-screen caption.
  - Revision: Checked 2026-12-02
- [PIB Research: Ayushman Bharat Digital Mission, India's Digital Health Backbone](<https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/jul/doc202676912801.pdf>)
  - Government backgrounder dated 6 July 2026: over 104 crore health records linked to over 93 crore ABHA accounts, no central server for records, consent-based sharing, sandbox and security audit for new apps, Aarogya Setu 2.0 launched 29 June 2026 and its features, and SAHI and BODH launched at the India AI Impact Summit in February 2026.
  - Revision: Dated 2026-07-06; checked 2026-12-02
- [IndiaAI: PMJAY Auto Adjudication Hackathon](<https://indiaai.gov.in/article/pmjay-auto-adjudication-hackathon>)
  - Call for the AB PM-JAY Auto-Adjudication Hackathon, published 13 April 2026: the claims-adjudication problem, three problem statements, data shared with participants on 14 April, a finale on 8 and 9 May 2026 at IISc Bengaluru, and prizes. It does not describe how data was hosted.
  - Revision: Published 2026-04-13; checked 2026-12-02

## Related records

- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [gdhf-2026-poster-leads](<https://mgifford.github.io/oln/records/gdhf-2026-poster-leads/>)
- [gdhf-2026-open-source-status](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)

## Next steps

Cite the session from the agenda or a published deck when available, and ask before publishing any photograph. Read the SAHI strategy document and BODH's own documentation, and check the December figures against the ABDM dashboard named in the backgrounder. Look for public documentation, an evaluation and a consent model for the Secure Data Environment and the voice scribe. Check Aarogya Setu 2.0 for accessibility.

## Cite this record

Mike Gifford. "GDHF 2026: India's National Health Authority on ABDM, health AI and governed data access." Mike Gifford \| Open Learning Network, 2026-12-04. https://mgifford.github.io/oln/records/gdhf-2026-india-nha-abdm/

Stable identifier: `gdhf-2026-india-nha-abdm`
