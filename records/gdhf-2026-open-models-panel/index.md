# GDHF 2026: 'From Black Box to Open Weights: Empowering Global Health Innovation with Open Models'

- Record: `gdhf-2026-open-models-panel`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-03
- Updated: 2026-12-05
- AI assistance: Claude Code (Claude): read the agenda data, the MedGemma page, its terms, the Hugging Face model page and the Open Source AI Definition, transcribed the photographed slide, and drafted this record; the maintainer supplied the photograph
- AI assistance: Claude Code (Claude): re-read Google's MedGemma page after MedGemma 2 appeared and staged this revision; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/gdhf-2026-open-models-panel/>

## Summary

A spotlight panel sponsored by Google Health on 3 December 2026 about open models in global health. Richa Tiwari (Google) moderated. The panellists were Sunny Virmani (Google), Dr Paisan Ruamviboonsuk (Rajavithi), Dr Rachel Sibande (Gates Foundation), Neeraja Reddy Karna (Intelehealth) and Benjamin Mulyungi (Jacaranda Health). The session description names Google's MedGemma and calls open models 'the foundation for sovereign AI'. MedGemma's weights are published under Google's Health AI Developer Foundations terms. Those terms restrict use and require the restrictions to pass to anyone who receives the model or a derivative; only the accompanying code is Apache 2.0. Only the title slide was photographed, so what was said is not recorded.

## Notes

Recorded on 3 December 2026 from a photograph of the stage slide. It shows the title, '3 Dec 2026, 12:25 (GMT+7)', the Google Health mark and the six speakers, matching the forum's agenda data.

Who was on the panel, from their agenda biographies:
\- Dr Richa Tiwari (moderator) is a Program Manager at Google Research, working on partnerships and the impact of health AI models and digital health solutions across Asia-Pacific and Africa.
\- Sunny Virmani is a Group Product Manager at Google leading the Health AI Product team. His team's research covered machine learning for diabetic retinopathy screening.
\- Dr Paisan Ruamviboonsuk is an ophthalmologist and retina specialist in Bangkok. He is Vice-President of the Asia-Pacific Academy of Ophthalmology and an International Trustee of the American Academy of Ophthalmology.
\- Dr Rachel Sibande is Senior Program Officer for Artificial Intelligence at the Gates Foundation, where she leads the Africa AI Scaling Hubs initiative across health, agriculture, education and financial services.
\- Neeraja Reddy Karna is Vice President of Technology at Intelehealth, working on responsible AI and multilingual clinical intelligence.
\- Benjamin Mulyungi is Head of Technology at Jacaranda Health. He is an HL7 FHIR specialist who has built systems including OpenSRP 2.0 and scaled the PROMPTS and PULSE programmes.

Connections in this node. Jacaranda Health says it open-sourced the model behind PROMPTS as UlizaLlama, published without a declared licence (health-prompts-ulizallama). Intelehealth's apps are MPL-2.0 by GitHub's detection, but no repository was found for its Ayu 2.0 decision support (gdhf-2026-exhibit-leads, gdhf-2026-open-source-repositories). The description builds on Open Health Stack, which Google has transferred to the Linux Foundation (health-open-health-stack). Both Virmani's and Ruamviboonsuk's biographies point to retinal screening; whether the panel discussed a joint deployment is not recorded.

Editorial reading, not a source claim. 'Open weights' and 'open source' are different claims, and this session's title moves from one to the other. MedGemma's weights can be downloaded, adapted and hosted locally, as the description says. But they come under terms that restrict use, and anyone who redistributes them must carry those restrictions forward. The Open Source AI Definition requires freedom to use the weights for any purpose without asking permission, so MedGemma does not meet it. Neither does a model with no declared licence. The code around the models is Apache 2.0, which is open source. For a ministry or procurer, the question to ask is which licence covers the weights and what it forbids, not whether the model is 'open'.

Editorial reading, not a source claim. 'Sovereign AI' in the description means control by whoever hosts the model: a government, a hospital or a company. That differs from the Raxa Foundation's personal data sovereignty, where data stays on the individual's device (people-led-ai-in-health). It also differs from Indigenous data sovereignty, which rests authority with the Nation or community. The terms also try to keep Google from being treated as a medical-device manufacturer, so regulatory responsibility falls on whoever deploys the model. Smaller models hosted locally, such as the 4B variants, may cost less energy and work offline. The description presents local hosting as an option, not as a sustainability choice. It does not mention accessibility.

## Claims

### The GDHF 2026 agenda lists the spotlight session 'From Black Box to Open Weights: Empowering Global Health Innovation with Open Models' on 3 December 2026. The speakers are Richa Tiwari, Sunny Virmani, Paisan Ruamviboonsuk, Rachel Sibande, Neeraja Reddy Karna and Benjamin Mulyungi.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.gdhf.digital/js/agenda-2026.js>): The agenda data lists the session, its time and its six speakers.
  - Limitation: The agenda as planned; the maintainer's photograph of the stage slide shows the same six names and affiliations.

### MedGemma's models are distributed under the Health AI Developer Foundations terms of use. These restrict uses and require redistributors to pass the restrictions on; only the accompanying source code is licensed under Apache 2.0.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://developers.google.com/health-ai-developer-foundations/terms>): The terms set out the Apache 2.0 grant for code, the use restrictions and the conditions on redistribution.
  - Limitation: Last modified 15 November 2024; the Prohibited Use Policy it incorporates was not read.
- Supports — [primary-documentation](<https://developers.google.com/health-ai-developer-foundations/medgemma>): The MedGemma page ties all use to the Health AI Developer Foundations terms.
- Supports — [primary-documentation](<https://huggingface.co/google/medgemma-4b-it>): Hugging Face gates the 4B instruction-tuned model behind agreement to the same terms.
  - Limitation: Only one MedGemma variant's page was checked.

### The Open Source AI Definition 1.0 requires that an AI system, including its weights and parameters, can be used for any purpose without asking permission.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://opensource.org/ai/open-source-ai-definition>): The definition states the four freedoms and applies them to weights and parameters.

## Sources and positions

- [GDHF 2026 agenda data (loaded by the public speakers page)](<https://www.gdhf.digital/js/agenda-2026.js>)
  - Session s213, 3 December 2026, 12:25 to 13:25, a sponsored spotlight session, livestreamed. The description: open models 'provide weights and can be adapted, fine-tuned, owned, and hosted locally if desired'. The panel will 'explore how open models, such as Google's MedGemma, have enabled and accelerated innovation in community and public health settings and served as the foundation for sovereign AI', building on 'Google's longstanding efforts in the open source space' (Open Health Stack). The speakers' biographies are summarised in this record's notes.
  - Revision: read 2026-12-03
- [MedGemma \| Health AI Developer Foundations](<https://developers.google.com/health-ai-developer-foundations/medgemma>)
  - On 2026-12-04 the page leads with MedGemma 2, 'our most capable open model for health AI developers', built on Gemma 4 in 26B and E4B sizes; MedGemma 1 and 1.5 are named as earlier versions. Use remains under the Health AI Developer Foundations terms. (Earlier reading: Calls MedGemma 'Google's collection of open models for medical text and image comprehension, built on Gemma 3'. It lists MedGemma 1.5 (4B multimodal) and MedGemma 1 (4B multimodal, 27B text-only and 27B multimodal). Developers may pursue any use case 'as long as it adheres to the Health AI Developer Foundations terms of use'. MedGemma 'requires validation for specific use cases'.)
  - Revision: Re-checked 2026-12-04
- [Health AI Developer Foundations Terms of Use](<https://developers.google.com/health-ai-developer-foundations/terms>)
  - Covers HAI-DEF's models, trained weights and parameters. The 'recipe source code, model inference code, model training code, utility code, and other source code deliverables' are licensed under Apache 2.0. The models are not. Use is restricted by a Prohibited Use Policy and must not include 'any use that could cause a Health Regulatory Authority to deem Google to be a "manufacturer" of a medical device'. Anyone who redistributes the models or derivatives, including as a hosted service, must make those restrictions enforceable on recipients, give them a copy of the terms and, when applicable, seek health regulatory authorisation.
  - Revision: last modified 2024-11-15; read 2026-12-03
- [google/medgemma-4b-it on Hugging Face](<https://huggingface.co/google/medgemma-4b-it>)
  - The model is gated. To download it you must log in and agree to the Health AI Developer Foundations terms, and the licence is tagged 'other'.
  - Revision: read 2026-12-03
- [The Open Source AI Definition 1.0](<https://opensource.org/ai/open-source-ai-definition>)
  - The Open Source Initiative's definition. An open source AI system must grant the freedoms to use it 'for any purpose and without having to ask for permission', and to study, modify and share it. The requirements apply equally to 'weights and parameters', which must be available under OSI-approved terms. Detailed information about the training data is also required.
  - Revision: read 2026-12-03

## Related records

- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [health-prompts-ulizallama](<https://mgifford.github.io/oln/records/health-prompts-ulizallama/>)
- [gdhf-2026-exhibit-leads](<https://mgifford.github.io/oln/records/gdhf-2026-exhibit-leads/>)
- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)
- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [people-led-ai-in-health](<https://mgifford.github.io/oln/records/people-led-ai-in-health/>)
- [gov-oss-licensing](<https://mgifford.github.io/oln/records/gov-oss-licensing/>)
- [open-health-models](<https://mgifford.github.io/oln/records/open-health-models/>)

## Next steps

Find a recording or summary of the panel. Read the Health AI Developer Foundations Prohibited Use Policy. Ask Jacaranda Health and Intelehealth which open models they use and under what terms. Ask whether 'sovereign AI' here means national hosting, national control of the weights, or both. Ask whether any of these deployments has been tested with screen reader users or with health workers who have low vision, given the panel's links to eye care. MedGemma 2 and non-Google alternatives are compared in open-health-models.

## Cite this record

Mike Gifford. "GDHF 2026: 'From Black Box to Open Weights: Empowering Global Health Innovation with Open Models'." Mike Gifford \| Open Learning Network, 2026-12-05. https://mgifford.github.io/oln/records/gdhf-2026-open-models-panel/

Stable identifier: `gdhf-2026-open-models-panel`
