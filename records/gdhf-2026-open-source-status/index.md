# What is actually open, and registered as a digital public good, in the GDHF 2026 poster projects?

- Record: `gdhf-2026-open-source-status`
- Type: question
- Review: human-reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-02
- Updated: 2026-12-02
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the question from the research pack and the sources checked
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>

## Summary

For each project presented at the Global Digital Health Forum 2026, ask which components are published, under which licence, whether a matching Digital Public Goods Alliance entry exists with a URL and date, and whether the reported evaluation was simulation, retrospective analysis or field use. Using FHIR, or depending on an open component, does not make a whole service open source.

## Notes

The poster leads mix four different claims: that code exists, that it is openly licensed, that a project is registered as a digital public good, and that data is shared between systems. They are not the same, and none of them follows from another.

The partial evidence collected so far shows why the question has to be asked per project. Open Health Stack and OpenSRP each have Digital Public Goods Alliance registry entries; that does not extend to projects built on them. Both entries we checked have expired reviews and pending refreshers: Open Health Stack was reviewed in January 2025 and expired in January 2026, OpenSRP was reviewed in February 2024 and expired in February 2025. Even a registration has to be dated. Jacaranda's UlizaLlama model is published on Hugging Face without a declared licence. mPower's public repositories are mostly forks, one of them Apache-2.0, and none matches its poster's chatbot. Bangladesh's Core FHIR implementation guide is public, but it is informative and at maturity level 1.

The question also covers data. Operational data sharing between systems is not a right to reuse the information, and publishing a specification is not publishing the software that implements it. The answer for each project should name the repository, the licence file, the registry entry and the data-sharing terms separately.

This record is a question, not a finding. It stays open until at least one project has been checked at the artefact level.

## Sources and positions

- [https://www.digitalpublicgoods.net/r/open-health-stack](<https://www.digitalpublicgoods.net/r/open-health-stack>)
  - Registry entry for Open Health Stack, checked 2026-12-02. A listing for the suite, not for projects built on it.
  - Revision: Checked 2026-12-02
- [https://app.digitalpublicgoods.net/a/12111](<https://app.digitalpublicgoods.net/a/12111>)
  - The detailed OHS application record: DPG status, review date, expiry and the refresher application, which show that a registration has a lifecycle.
  - Revision: Checked 2026-12-02
- [https://app.digitalpublicgoods.net/a/11241](<https://app.digitalpublicgoods.net/a/11241>)
  - The detailed OpenSRP application record: DPG status, review date, expiry and refresher application.
  - Revision: Checked 2026-12-02
- [https://www.digitalpublicgoods.net/r/opensrp](<https://www.digitalpublicgoods.net/r/opensrp>)
  - Registry entry for OpenSRP, checked 2026-12-02. A listing for the platform, not for the deployments or apps built on it.
  - Revision: Checked 2026-12-02
- [https://huggingface.co/Jacaranda/UlizaLlama](<https://huggingface.co/Jacaranda/UlizaLlama>)
  - A published model with no declared licence, illustrating why a per-artefact licence check is needed.
  - Revision: Checked 2026-12-02
- [https://docs.ohs.foundation/fhir-foundations/](<https://docs.ohs.foundation/fhir-foundations/>)
  - An example of a component-level description that distinguishes libraries, SDKs and back-end services, which is the level at which openness can be checked.
  - Revision: Updated 2026-11-27; checked 2026-12-02

## Related records

- [gdhf-2026-poster-leads](<https://mgifford.github.io/oln/records/gdhf-2026-poster-leads/>)
- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [health-prompts-ulizallama](<https://mgifford.github.io/oln/records/health-prompts-ulizallama/>)
- [health-community-health-fhir-bangladesh](<https://mgifford.github.io/oln/records/health-community-health-fhir-bangladesh/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [gov-oss-licensing](<https://mgifford.github.io/oln/records/gov-oss-licensing/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)

## Next steps

Answer one project at a time: record the repository URL, the licence file, the registry entry with date, and a data-sharing statement; mark the answer verified only when the artefact itself was read.

## Cite this record

Mike Gifford. "What is actually open, and registered as a digital public good, in the GDHF 2026 poster projects." Mike Gifford \| Open Learning Network, 2026-12-02. https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/

Stable identifier: `gdhf-2026-open-source-status`
