# KoboToolbox for qualitative health data: AI-assisted transcription, translation and analysis

- Record: `kobotoolbox-qualitative-ai-workflows`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-04
- Updated: 2026-12-16
- AI assistance: Claude Code (Claude): read Kobo's help pages, the kpi source, the GDHF agenda and the maintainer's photographs of the slides, and drafted the record. The drafting model is made by Anthropic, which also makes Claude Sonnet 4.5, the backup model named in Kobo's code. It did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/kobotoolbox-qualitative-ai-workflows/>

## Summary

KoboToolbox, the open-source data collection tool run by the nonprofit Kobo, can transcribe, translate and code open-ended audio and text responses. Kobo demonstrated this at a GDHF 2026 workshop, using Ebola rapid assessments in the Democratic Republic of the Congo as its example. Google Cloud does the transcription and translation. Kobo's help page says the AI analysis runs an open model, gpt-oss-120b, on Kobo's own servers, and that data is never shared with an outside AI company. The released code instead calls that model through Amazon Bedrock and falls back to Anthropic's Claude Sonnet 4.5 if it fails. Results produced by AI are labelled, and a person can mark each one as checked. Kobo says its public servers are not designed for health data covered by HIPAA.

## Notes

Why this record. The maintainer attended this workshop on the forum's last day, where Kobo demonstrated collecting qualitative health data with KoboToolbox. This record describes the workshop from its published description and the tool from Kobo's documentation and source code. Six photographs the maintainer took of the slides add what was shown. The record does not report what was said, and the photographs are not attached because they show identifiable people.

The workshop. Session s114, 'Designing inclusive AI-assisted qualitative data workflows with KoboToolbox', ran on 4 December 2026 from 9:40 to 10:40, in person, in the track 'Workforce Capacity and Leadership for the Digital Future'. The agenda lists Salomé Garnier (Research & Data Specialist) and Joshua Beretta (Humanitarian Project Coordinator), both of Kobo. Its description says open-ended responses capture experiences that numbers miss, but are slow to collect and analyse at scale, especially in multilingual settings and emergencies. Participants built a short form with audio questions, collected responses on mobile devices and worked through AI-assisted analysis.

What the slides showed. This is Kobo's account, read from the maintainer's photographs and not checked. Kobo introduced KoboToolbox as 'Making data collection accessible to everyone, everywhere'. It gave these figures: more than 1.8 billion form submissions so far, more than 30 million surveys collected a month, more than 35,000 nonprofit organisations using KoboToolbox, 220+ countries and territories, and 95% of users accessing KoboToolbox for free. It described its team as developers, researchers and data experts who support form design, dashboards and training. A slide headed 'The opportunity' said that NLP and LLMs can help process and analyse qualitative data more efficiently. The worked example was Ebola rapid assessments in the Democratic Republic of the Congo. Qualitative audio responses were collected in low-connectivity areas, and open-ended responses captured community experiences, perceptions and concerns. AI-assisted transcription, translation and analysis helped teams process incoming data quickly, 'with expert human review'. The findings helped response teams understand community priorities, identify barriers and adapt interventions. The slides gave no date, partner or scale for the assessments. The exercise, 'Today's challenge: Build your own qualitative workflow', had five steps: build a data collection form, collect audio responses, transcribe them, translate them and summarise them. The third step's label is partly outside the photograph and begins 'Transcri'.

Elsewhere at the forum. In the same time slot, session s113 ran a data governance workshop for sensitive reproductive health programmes, drawing on Centre ODAS / Ipas Francophone Africa, for teams that collect data through KoboToolbox, spreadsheets and partner forms. The 2 December demonstrations (s22) included '7440 - Kobo AI Interviewer: Chat-based data collection for outbreak response'. A lightning talk the same day (s16) described immunisation microplanning by CHAI Indonesia in 12 districts across Java: field teams used KoBoToolbox on standard smartphones to map facilities, and QGIS to find communities far from services.

What KoboToolbox is. Kobo, an international nonprofit, hosts and maintains KoboToolbox and offers it free to nonprofits under its Community Plan, with paid plans for large organisations. Its server application, kpi, is AGPL-3.0. Forms are filled in web forms or in KoboCollect, a free, open-source app that Kobo says is best suited to enumerators using Android phones or tablets, especially offline.

Collecting qualitative data. Forms can collect text, images, video and audio, and can record background audio for a whole interview while the form is open. Kobo says audio questions suit open-ended interviews where tone and exact wording matter, and reduce the need for enumerators to summarise on the spot. Its guidance asks for informed consent before recording: what is recorded, why, how it will be used, who can access it and how long it is kept. It also asks teams to consider whether full recordings are needed at all. Web forms show respondents a notice when background audio is recording. Automatic transcription may fail on recordings over 50 minutes in some languages, so Kobo suggests several shorter audio questions.

Transcription and translation. Automatic speech recognition and machine translation are provided by Google Cloud, which Kobo's pages call 'Google Cloud Compute'. Transcription covers 112 languages with 142 regional variants, and translation covers 129. Manual transcription and translation can be labelled with any of about 7,000 living languages from the ISO 639-3 list. Kobo says audio and text go to the external service only while being processed, are not stored there afterwards, and are not used to improve the service. Kobo asks users to review automatic transcripts and translations before using them, and transcripts can be approved one at a time or in bulk. In kpi's settings, transcription and translation use a Google Cloud project and credentials, and a region setting for data residency defaults to 'global'.

AI-assisted analysis. Teams write analysis questions such as a summary, a theme or a count. Each question becomes a column in the dataset. Hints can carry a codebook or instructions for coders, and also act as prompts for the AI. 'Generate with AI' fills an answer, which is marked AI-generated. A person can tick Verified. Exports include a Verified column and a column showing whether each answer was manual or AI-generated. Tags must be added by hand. Audio must be transcribed before AI analysis.

Which model analyses the data. Kobo's help page says it hosts an open-source model, gpt-oss-120b, 'within our own server environment rather than sending data to a commercial AI provider'. It says data is 'never shared with an external third-party AI company', and that transcripts are not used to train the model. It says the feature was tested against human coders and more than 40 commercial and open-weight models. In kpi release 2.026.43b, the analysis code calls gpt-oss-120b through Amazon Bedrock. A comment in the code says it hardcodes 'OSS to be primary and Claude to be backup'. The backup is Anthropic's Claude Sonnet 4.5, also through Bedrock, and it is used when the primary returns an invalid response or times out. The backup's model identifier begins 'us.'. On the main branch, image questions are analysed with Google's Gemma 4 31B through Bedrock, and the release does not yet include this. Hugging Face lists gpt-oss-120b under an apache-2.0 licence tag.

Limits on the free plan. On the free Community Plan, automatic transcription is limited to 10 minutes a month and automatic translation to 6,000 characters a month. AI analysis is limited to 25 requests. Paid plans allow 1,000 to 30,000 analysis requests, and add-ons start at $15 for 2,000 more. File storage is 1 GB, and if an account stays over its limit for 90 days, Kobo deletes media starting with the oldest. Manual transcription, translation and analysis have no limit.

Hosting, health data and protection. Kobo says its public servers are not designed to meet HIPAA, and organisations should not put protected health information on them when HIPAA applies. A private deployment can be considered, but it is not automatically compliant. The Global server stores data in the United States and the EU server in Ireland and Germany, both on AWS. Accounts cannot move between them. Private servers can be hosted in 28 supported countries or on an organisation's own infrastructure. Organisations in the EU can sign a data processing agreement. Kobo says staff do not access project data unless authorised, for example for support. Data is encrypted in transit and at rest, and two-factor authentication is available. Projects can use form encryption, which makes submissions unreadable to KoboToolbox. Kobo says that with encryption, 'anything that requires access to the data like the map view or data export won’t work within KoboToolbox'. Deleted submissions are removed at once, and deleted projects and attachments within 30 days.

Editorial reading, not a source claim. A recorded health interview that is transcribed and analysed automatically passes through three processors: Kobo's storage on AWS, Google Cloud for transcription, and Amazon Bedrock for analysis. Kobo describes each step as transient and not used for training. A programme's data protection review should list all three, not only Kobo. Kobo's help page reads as if analysis stays on Kobo's own servers, but the released code uses a managed AWS service and names a backup model from a commercial AI company. The two may fit together: Bedrock is part of AWS, which already hosts KoboToolbox. This is a question for Kobo, not a finding of error. It matters most for EU-server accounts, given that the backup's identifier begins 'us.'.

Editorial reading, not a source claim. Form encryption and the AI features appear not to work together. Kobo says encrypted submissions are readable only with the private key, and that features needing the data do not work. The help pages do not say this about transcription and analysis, but those features read the audio on the server. Sensitive health interviews may therefore face a choice between the strongest protection and machine help. Confirm with Kobo before relying on this reading.

Editorial reading, not a source claim. On inclusion, audio questions let people answer by speaking. That helps respondents who cannot read or type, and keeps their own words rather than an enumerator's summary. Automatic transcription, however, covers 112 languages, against about 7,000 that can be labelled by hand. language-data-clear-global-common-voice shows open speech data concentrated in a few languages, so the languages that most need this work are the least likely to be transcribed automatically. Deaf respondents who sign are not served by an audio pipeline. Video questions can capture signing, but the help pages describe transcription, translation and AI analysis only for audio and text. CLEAR Global's survey questions ask about sign language and Braille. A programme could ask them first and offer each respondent a mode that works for them. The accessibility of KoboCollect and the web forms for respondents and enumerators who use assistive technology was not checked.

Editorial reading, not a source claim. The Verified flag and the manual-or-AI column record which codes a person checked and which a model produced. This is the same kind of provenance OLN asks for through assisted\_by. It would let a health programme report how much of its qualitative evidence was machine-coded and checked. Kobo's Ebola example described AI-assisted processing 'with expert human review', which is the step these fields record. If 95% of users have free access, as a slide said, most of them get 10 minutes of automatic transcription a month. At programme scale, the AI workflow is therefore either a paid feature or manual work.

Editorial reading, not a source claim. kpi is AGPL-3.0, and Kobo says organisations can run their own instance. In the code, though, automatic transcription and translation need a Google Cloud project, and AI analysis needs an Amazon Bedrock region. A self-hosted or sovereign deployment that wants these features therefore still depends on those providers unless it replaces them. This matters where data must stay in-country, and it connects to open-health-models on running models locally.

Disclosure. Anthropic makes the model that drafted this record. It also makes Claude Sonnet 4.5, the backup model named in Kobo's code. This record reports what the code says without comparing the models.

## Claims

### At GDHF 2026 on 4 December, Kobo's health data and responsible AI team ran a hands-on workshop in which participants built a short form with audio questions, collected responses on mobile devices and worked through AI-assisted analysis.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### KoboToolbox's automatic transcription (112 languages, 142 regional variants) and automatic translation (129 languages) are provided by Google Cloud. Kobo says audio and text are not stored by the service after processing or used to improve it.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Kobo's help page says AI-generated analysis uses gpt-oss-120b hosted within Kobo's own server environment, that data is never shared with an external third-party AI company, and that transcripts are not used to train the model.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### In kpi release 2.026.43b, AI-generated analysis calls gpt-oss-120b through Amazon Bedrock as the primary model. Anthropic's Claude Sonnet 4.5, also through Bedrock, is the backup when the primary returns an invalid response or times out.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### AI-generated analysis results are labelled as AI-generated and can be marked Verified. Exports include a Verified column and a column showing whether each result was manual or AI-generated.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On the free Community Plan, automatic transcription is limited to 10 minutes a month, automatic translation to 6,000 characters a month, AI-generated analysis to 25 requests, and file storage to 1 GB. Manual transcription, translation and analysis have no usage limit.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Kobo says its public servers are not designed to meet HIPAA and should not hold protected health information when HIPAA applies. The Global server stores data in the United States and the EU server in Ireland and Germany, both on AWS.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### kpi, KoboToolbox's server application, is licensed under the GNU Affero General Public License version 3.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Global Digital Health Forum 2026: agenda data](<https://www.gdhf.digital/js/agenda-2026.js>)
  - Session s114, 4 December 2026, 9:40 to 10:40, an in-person interactive workshop run by Kobo's health data and responsible AI team. Also s113 (a data governance workshop in the same slot), s22 (the 2 December demonstrations, including the Kobo AI Interviewer) and s16 (CHAI Indonesia's microplanning talk).
  - Revision: Checked 2026-12-04
- [About KoboToolbox](<https://support.kobotoolbox.org/about_kobotoolbox.html>)
  - Kobo's description of itself: a nonprofit that hosts and maintains KoboToolbox, free for nonprofits under the Community Plan, with paid plans for large organisations.
  - Revision: Last updated 8 September 2026; Checked 2026-12-04
- [Collecting data using KoboCollect](<https://support.kobotoolbox.org/data_collection_kobocollect.html>)
  - Kobo's description of the KoboCollect app: free, open source, and best suited to enumerators using Android phones or tablets, especially offline.
  - Revision: Checked 2026-12-04
- [Collecting qualitative data with KoboToolbox](<https://support.kobotoolbox.org/qualitative_data.html>)
  - Kobo's guidance on question types, background audio recording, informed consent for audio, and storage limits.
  - Revision: Last updated 24 November 2026; Checked 2026-12-04
- [Transcribing audio responses](<https://support.kobotoolbox.org/transcription.html>)
  - Kobo's account of automatic and manual transcription, including the provider, language coverage, retention, review and free-plan limits.
  - Revision: Last updated 24 November 2026; Checked 2026-12-04
- [Translating open-ended responses](<https://support.kobotoolbox.org/translation.html>)
  - Kobo's account of automatic and manual translation, including the provider, language coverage, retention, review and free-plan limits.
  - Revision: Last updated 24 November 2026; Checked 2026-12-04
- [Analyzing qualitative data](<https://support.kobotoolbox.org/qualitative_analysis.html>)
  - Kobo's account of manual and AI-generated analysis, including verification, export columns, plan limits, and its statement on which model is used and where it runs.
  - Revision: Last updated 24 November 2026; Checked 2026-12-04
- [Data security and protection in KoboToolbox](<https://support.kobotoolbox.org/is_my_data_safe.html>)
  - Kobo's description of its security measures, including AWS hosting, encryption, staff access, backups and form encryption.
  - Revision: Last updated 6 November 2026; Checked 2026-12-04
- [Compliance with HIPAA](<https://support.kobotoolbox.org/hipaa_compliance.html>)
  - Kobo's statement that its public servers are not designed for HIPAA, and its guidance on private deployments.
  - Revision: Last updated 28 July 2026; Checked 2026-12-04
- [Data storage](<https://support.kobotoolbox.org/data_storage.html>)
  - Kobo's description of where data is stored, how long deleted data is kept, storage limits and private servers.
  - Revision: Last updated 6 November 2026; Checked 2026-12-04
- [Compliance with GDPR](<https://support.kobotoolbox.org/gdpr.html>)
  - Kobo's description of the EU server, data processing agreements, the responsibilities of organisations that collect data, and self-hosting.
  - Revision: Last updated 28 August 2026; Checked 2026-12-04
- [Encrypting forms](<https://support.kobotoolbox.org/encrypting_forms.html>)
  - Kobo's explanation of form encryption and of which features stop working when it is on.
  - Revision: Last updated 22 July 2026; Checked 2026-12-04
- [kobotoolbox/kpi](<https://github.com/kobotoolbox/kpi>)
  - KoboToolbox's server application, including the transcription, translation and AI-analysis code. It was read at release tag 2.026.43b and on the main branch.
  - Revision: main at 65f6677, tag 2.026.43b at 7376639; Checked 2026-12-04
- [openai/gpt-oss-120b on Hugging Face](<https://huggingface.co/openai/gpt-oss-120b>)
  - The model card for the primary analysis model. Only its licence tag was read.
  - Revision: Checked 2026-12-04

## Related records

- [language-data-clear-global-common-voice](<https://mgifford.github.io/oln/records/language-data-clear-global-common-voice/>)
- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)
- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)
- [gdhf-2026-exhibit-leads](<https://mgifford.github.io/oln/records/gdhf-2026-exhibit-leads/>)
- [open-health-models](<https://mgifford.github.io/oln/records/open-health-models/>)
- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)

## Next steps

Maintainer: add anything said in the workshop that the slides do not show, from your own notes. Find a public account of Kobo's Ebola rapid assessments in the DRC, with date, partners and scale, before relying on the example. Ask Kobo which Bedrock and Google Cloud regions serve Global-server and EU-server accounts, and how often the Claude backup is used and whether a project can turn it off. Ask whether transcription and analysis work with encrypted forms, and whether the help page's account of where analysis runs is meant to include Bedrock and the backup. Read Kobo's Trust Center, data processing agreement and privacy policy. Test KoboCollect and the web forms with a screen reader and with keyboard only. Find Kobo's material on the Kobo AI Interviewer (demonstration 7440).

## Cite this record

Mike Gifford. "KoboToolbox for qualitative health data: AI-assisted transcription, translation and analysis." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/kobotoolbox-qualitative-ai-workflows/

Stable identifier: `kobotoolbox-qualitative-ai-workflows`
