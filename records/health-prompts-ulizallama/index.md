# PROMPTS and UlizaLlama: maternal health messaging in Kenya

- Record: `health-prompts-ulizallama`
- Type: project
- Review: human-reviewed
- Verification: partially-verified
- Learning views: domain, research, ai
- Captured: 2026-12-02
- Updated: 2026-12-02
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record and checked the project pages and model metadata
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-prompts-ulizallama/>

## Summary

PROMPTS is Jacaranda Health's two-way SMS service for pregnant and postpartum women, with an AI-assisted helpdesk that triages questions and triggers referral. Jacaranda says it open-sourced the language model behind the service as UlizaLlama, which is published on Hugging Face without a declared licence; the service itself is not shown to be open source.

## Notes

PROMPTS works over SMS, so it reaches basic phones without data charges, and combines stage-specific messages, appointment reminders, an AI-assisted question triage, a human nurse helpdesk and client feedback. The project reports that mothers can also use voice and messaging channels, and that the content can be customised for languages including Amharic and Twi.

The 2024 PROMPTS report gives 2.9 million users, more than 900 partner facilities, 22 Kenyan counties and deployment in four countries: Kenya, Ghana, Eswatini and Nigeria. It also reports outcome figures such as 81% of pregnant users attending four antenatal visits and 90% of flagged high-risk mothers getting hospital care. Those are the project's own figures from its own report; no independent evaluation was checked, and the report does not publish a comparison group.

On openness, the report says Jacaranda has open-sourced the LLM that powers PROMPTS. The model, UlizaLlama, is published in the Jacaranda organisation on Hugging Face as a 7-billion-parameter Swahili and English model. Its model card and repository metadata as retrieved on 2 December 2026 declare no licence, so the terms for reuse are unclear. The open-sourced artefact is the model, not the PROMPTS service or its data.

The GDHF 2026 poster for this work is photographed and unverified. It is described as naming Ona Insights and Tanzania among partners and countries; the 2024 report names neither, listing Ghana and Eswatini instead. That difference is unresolved and may reflect a newer deployment. Nothing here establishes a partnership with Ona, and the poster is not treated as evidence for one.

## Claims

### PROMPTS delivers stage-specific pregnancy and postpartum messages over two-way SMS, with an AI-assisted helpdesk and referral when a risk is identified.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://jacarandahealth.org/prompts/>): The project page describes a two-way SMS service with an AI-enabled helpdesk that triages questions and triggers a referral when a risk is identified.
  - Limitation: The project's own description; the service was not observed or evaluated.

### Jacaranda's 2024 report states 2.9 million PROMPTS users, more than 900 partner facilities, 22 Kenyan counties and deployment in Kenya, Ghana, Eswatini and Nigeria.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://jacarandahealth.org/ypoagriw/2024/08/PROMPTS_Jacaranda-Health.pdf>): The 2024 report states 2.9 million users, 900+ partner facilities, 22 Kenyan counties, and deployment in Kenya, Ghana, Eswatini and Nigeria.
  - Limitation: Self-reported project figures with no independent audit, comparison group or method note for the outcome percentages.

### Jacaranda states that it open-sourced the language model behind PROMPTS, published as UlizaLlama.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://jacarandahealth.org/ypoagriw/2024/08/PROMPTS_Jacaranda-Health.pdf>): The report states that Jacaranda has open-sourced the LLM that powers PROMPTS so other innovators can adapt it.
  - Limitation: The statement covers the model, not the service, its data or its workflows.

### UlizaLlama is published on Hugging Face without a declared licence, so reuse terms are unclear.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://huggingface.co/Jacaranda/UlizaLlama>): The model is published in the Jacaranda organisation on Hugging Face, and its card and repository metadata as retrieved declare no licence.
  - Limitation: Absence of licence metadata is not a legal finding, and a licence could be added later; model cards change.

## Sources and positions

- [https://jacarandahealth.org/prompts/](<https://jacarandahealth.org/prompts/>)
  - Project page: two-way SMS, AI-enabled helpdesk triage, referral, stage-specific messages, and a reported 2.4 million mothers enrolled.
  - Revision: Checked 2026-12-02
- [https://jacarandahealth.org/ypoagriw/2024/08/PROMPTS\_Jacaranda-Health.pdf](<https://jacarandahealth.org/ypoagriw/2024/08/PROMPTS_Jacaranda-Health.pdf>)
  - 2024 PROMPTS report: service design, impact claims, 2.9 million users, four named countries, and the statement that the LLM behind PROMPTS was open-sourced.
  - Revision: 2024 report; checked 2026-12-02
- [https://huggingface.co/Jacaranda/UlizaLlama](<https://huggingface.co/Jacaranda/UlizaLlama>)
  - Model page for the published Swahili and English language model, with the model card and files. No licence is declared in the metadata retrieved.
  - Revision: Last modified 2023-11-22; checked 2026-12-02

## Related records

- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [gdhf-2026-poster-leads](<https://mgifford.github.io/oln/records/gdhf-2026-poster-leads/>)
- [health-community-care](<https://mgifford.github.io/oln/records/health-community-care/>)
- [gov-oss-licensing](<https://mgifford.github.io/oln/records/gov-oss-licensing/>)
- [gdhf-2026-open-source-status](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>)

## Next steps

Find the model's licence or the project's terms of use, check whether UlizaLlama is still maintained, and obtain an independent evaluation of the service before repeating any outcome figure.

## Cite this record

Mike Gifford. "PROMPTS and UlizaLlama: maternal health messaging in Kenya." Mike Gifford \| Open Learning Network, 2026-12-02. https://mgifford.github.io/oln/records/health-prompts-ulizallama/

Stable identifier: `health-prompts-ulizallama`
