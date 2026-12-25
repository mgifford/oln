# MedGemma 2 and the alternatives: how open are health AI models?

- Record: `open-health-models`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-04
- Updated: 2026-12-04
- AI assistance: Claude Code (Claude): checked Google's MedGemma page and Hugging Face metadata at the maintainer's request and drafted the record; did not run, evaluate, verify or approve anything
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/open-health-models/>

## Summary

Google calls MedGemma 2 its 'most capable open model for health AI developers'. It is built on Gemma 4, which is Apache 2.0, but MedGemma 2 itself is gated under Google's Health AI Developer Foundations terms, so it is open weights, not open source. Non-Google health models declared Apache 2.0 or MIT on Hugging Face include BioMistral-7B, Baichuan-M2-32B, II-Medical-8B, HuatuoGPT-o1-72B and Microsoft's MediPhi-Instruct. Meditron, Med42, OpenBioLLM, Aloe and JSL-MedLlama carry Llama or non-commercial licences. Licences were checked; quality and safety were not.

## Notes

Why this record. At GDHF 2026, MedGemma was presented as a new and 'most capable' open source health model (the maintainer's report). Google's own page, read on 4 December 2026, calls MedGemma 2 'our most capable open model for health AI developers'. It says 'open model', not 'open source', and the difference matters. This record checks MedGemma 2's terms and looks for alternatives not made by Google.

MedGemma 2. Google's page says MedGemma 2 is built on Gemma 4, adds native medical tool calling and grounding, and accepts medical images, clinical text including FHIR records, and clinical audio. It comes in two sizes: a 26B mixture-of-experts model for servers and a smaller E4B model for workstations and devices, with a 4-bit build for on-device use. On Hugging Face both are gated: to download them you share your username and email and accept the Health AI Developer Foundations terms. The model card says post-training used de-identified and licensed medical data, including proprietary datasets. The terms restrict use and pass the restrictions on to anyone who receives the model or a derivative (see gdhf-2026-open-models-panel).

The base is more open than the medical model. The Gemma 4 instruction-tuned models that MedGemma 2 starts from are listed on Hugging Face under Apache 2.0, with no gate. Google's medical post-training is what adds the restrictions.

Alternatives not made by Google, by declared licence. Declared Apache 2.0 or MIT on Hugging Face: BioMistral-7B (2024); Baichuan-M2-32B (2025, on Apache-licensed Qwen2.5-32B); II-Medical-8B (2025); HuatuoGPT-o1-72B, which lists its reasoning datasets; and Microsoft's MediPhi-Instruct (2025, MIT, on Phi-3.5-mini, listing its training datasets). With restrictive licences: Meditron-70B (Llama 2, gated), Llama3-Med42-70B and Llama3-OpenBioLLM-70B (Llama 3), Qwen2.5-Aloe-Beta-72B (non-commercial) and JSL-MedLlama-3-8B (non-commercial, no derivatives). Jacaranda Health's UlizaLlama is published without a declared licence (see health-prompts-ulizallama).

Editorial reading, not a source claim. Calling MedGemma 2 open source is wrong on Google's own terms. It is open weights under restrictive terms, and it does not meet the Open Source AI Definition. The strongest flag is the contrast with its base: Gemma 4 is Apache 2.0, so anyone who needs an open source starting point can use Gemma 4 directly. What they lose is Google's medical post-training, some of which used proprietary data that would not be shareable in any case.

Editorial reading, not a source claim. A permissive licence on the weights is necessary but not sufficient. The Open Source AI Definition also asks for information about the training data and the code to train. Of the alternatives, HuatuoGPT-o1, MediPhi and Meditron list datasets on their cards; none was checked against the definition. Licence labels on Hugging Face are self-declared, and a fine-tune inherits its base model's terms: HuatuoGPT-o1-72B is declared Apache 2.0 but is built on a model under the Qwen licence. Microsoft is not Google, but MediPhi is still a big-technology model.

Editorial reading, not a source claim. Licence is only the first filter. Before a ministry or NGO chooses a model, it would want: the licence chain back to the base model, documented training data, evaluation on local languages and local clinical practice, safety testing, and whether the model runs offline on the hardware it has. None of the models here was evaluated for quality or safety, and size and age vary widely. Most alternatives are from 2024 and 2025 and are not multimodal.

## Claims

### Google calls MedGemma 2, built on Gemma 4, its 'most capable open model for health AI developers'.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### MedGemma 2 is gated on Hugging Face and licensed under Google's Health AI Developer Foundations terms, not an open source licence.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The Gemma 4 models that MedGemma 2 is built from are published under Apache 2.0 and are not gated.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Several non-Google health language models are declared Apache 2.0 or MIT on Hugging Face, including BioMistral-7B, Baichuan-M2-32B, II-Medical-8B, HuatuoGPT-o1-72B and Microsoft's MediPhi-Instruct.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Other widely cited health models carry restrictive licences: Meditron-70B (Llama 2), Llama3-Med42-70B and Llama3-OpenBioLLM-70B (Llama 3), Qwen2.5-Aloe-Beta-72B (CC BY-NC 4.0) and JSL-MedLlama-3-8B (CC BY-NC-ND 4.0).

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### HuatuoGPT-o1-72B is declared Apache 2.0, but its base model, Qwen2.5-72B-Instruct, is under the Qwen licence.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [MedGemma \| Health AI Developer Foundations](<https://developers.google.com/health-ai-developer-foundations/medgemma>)
  - Calls MedGemma 2 'our most capable open model for health AI developers': built on Gemma 4, with native medical tool calling and grounding, multimodal input (including FHIR records and clinical audio) and text output, in a 26B mixture-of-experts size for servers and an E4B size for workstations and devices. Use is under the Health AI Developer Foundations terms.
  - Revision: Checked 2026-12-04
- [google/medgemma-2-E4B-it (Hugging Face)](<https://huggingface.co/google/medgemma-2-E4B-it>)
  - Gated: you must agree to share your Hugging Face username and email to access it. Licence: Health AI Developer Foundations terms of use. Post-trained from Gemma 4 on de-identified and licensed medical data, including proprietary datasets.
  - Revision: Checked 2026-12-04
- [google/medgemma-2-26b-a4b-it (Hugging Face)](<https://huggingface.co/google/medgemma-2-26b-a4b-it>)
  - Gated; licence tagged health-ai-developer-foundations.
  - Revision: Checked 2026-12-04
- [google/gemma-4-E4B-it (Hugging Face)](<https://huggingface.co/google/gemma-4-E4B-it>)
  - Gemma 4 E4B instruction-tuned model: licence Apache 2.0, not gated.
  - Revision: Checked 2026-12-04
- [google/gemma-4-26b-a4b-it (Hugging Face)](<https://huggingface.co/google/gemma-4-26b-a4b-it>)
  - Gemma 4 26B A4B instruction-tuned model: licence Apache 2.0, not gated.
  - Revision: Checked 2026-12-04
- [The Open Source AI Definition](<https://opensource.org/ai/open-source-ai-definition>)
  - An open source AI system must grant the freedoms to use it for any purpose without asking permission, and to study, modify and share it, with data information, code and parameters available.
  - Revision: Cited from gdhf-2026-open-models-panel
- [BioMistral/BioMistral-7B (Hugging Face)](<https://huggingface.co/BioMistral/BioMistral-7B>)
  - Declared Apache 2.0; ungated; published February 2024.
  - Revision: Hugging Face metadata checked 2026-12-04
- [baichuan-inc/Baichuan-M2-32B (Hugging Face)](<https://huggingface.co/baichuan-inc/Baichuan-M2-32B>)
  - Declared Apache 2.0; ungated; base model Qwen2.5-32B, itself Apache 2.0; published August 2025.
  - Revision: Hugging Face metadata checked 2026-12-04
- [Intelligent-Internet/II-Medical-8B (Hugging Face)](<https://huggingface.co/Intelligent-Internet/II-Medical-8B>)
  - Declared Apache 2.0; ungated; published May 2025.
  - Revision: Hugging Face metadata checked 2026-12-04
- [FreedomIntelligence/HuatuoGPT-o1-72B (Hugging Face)](<https://huggingface.co/FreedomIntelligence/HuatuoGPT-o1-72B>)
  - Declared Apache 2.0; ungated; lists its medical reasoning datasets; base model Qwen2.5-72B-Instruct.
  - Revision: Hugging Face metadata checked 2026-12-04
- [microsoft/MediPhi-Instruct (Hugging Face)](<https://huggingface.co/microsoft/MediPhi-Instruct>)
  - Declared MIT; ungated; base model Phi-3.5-mini-instruct; lists training datasets including PubMed and clinical guidelines; published July 2025.
  - Revision: Hugging Face metadata checked 2026-12-04
- [epfl-llm/meditron-70b (Hugging Face)](<https://huggingface.co/epfl-llm/meditron-70b>)
  - Llama 2 licence; gated; base model Llama-2-70b; lists datasets including clinical guidelines.
  - Revision: Hugging Face metadata checked 2026-12-04
- [m42-health/Llama3-Med42-70B (Hugging Face)](<https://huggingface.co/m42-health/Llama3-Med42-70B>)
  - Llama 3 licence.
  - Revision: Hugging Face metadata checked 2026-12-04
- [aaditya/Llama3-OpenBioLLM-70B (Hugging Face)](<https://huggingface.co/aaditya/Llama3-OpenBioLLM-70B>)
  - Llama 3 licence; base model Meta-Llama-3-70B-Instruct.
  - Revision: Hugging Face metadata checked 2026-12-04
- [HPAI-BSC/Qwen2.5-Aloe-Beta-72B (Hugging Face)](<https://huggingface.co/HPAI-BSC/Qwen2.5-Aloe-Beta-72B>)
  - CC BY-NC 4.0: no commercial use.
  - Revision: Hugging Face metadata checked 2026-12-04
- [johnsnowlabs/JSL-MedLlama-3-8B-v2.0 (Hugging Face)](<https://huggingface.co/johnsnowlabs/JSL-MedLlama-3-8B-v2.0>)
  - CC BY-NC-ND 4.0: no commercial use and no derivatives.
  - Revision: Hugging Face metadata checked 2026-12-04
- [Qwen/Qwen2.5-72B-Instruct (Hugging Face)](<https://huggingface.co/Qwen/Qwen2.5-72B-Instruct>)
  - Licence: Qwen licence ('other'), not Apache 2.0.
  - Revision: Hugging Face metadata checked 2026-12-04

## Related records

- [gdhf-2026-open-models-panel](<https://mgifford.github.io/oln/records/gdhf-2026-open-models-panel/>)
- [health-prompts-ulizallama](<https://mgifford.github.io/oln/records/health-prompts-ulizallama/>)
- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [people-led-ai-in-health](<https://mgifford.github.io/oln/records/people-led-ai-in-health/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [gdhf-2026-ohs-foundation-session](<https://mgifford.github.io/oln/records/gdhf-2026-ohs-foundation-session/>)

## Next steps

Find where at GDHF MedGemma was described as open source, and by whom. Read the Gemma 4 licence and any Gemma use policy directly, not only the Hugging Face metadata. Check each permissive alternative's card against the Open Source AI Definition: data information, training code, weights. Look for published evaluations of these models in Asian and African languages. Ask the AI Commons evaluation working group whether it will test open models, including these.

## Cite this record

Mike Gifford. "MedGemma 2 and the alternatives: how open are health AI models." Mike Gifford \| Open Learning Network, 2026-12-04. https://mgifford.github.io/oln/records/open-health-models/

Stable identifier: `open-health-models`
