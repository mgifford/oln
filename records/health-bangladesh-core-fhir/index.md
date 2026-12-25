# Bangladesh Core FHIR Implementation Guide

- Record: `health-bangladesh-core-fhir`
- Type: resource
- Review: human-reviewed
- Verification: partially-verified
- Learning views: domain
- Captured: 2026-12-02
- Updated: 2026-12-02
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the implementation guide's home page
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-bangladesh-core-fhir/>

## Summary

Bangladesh's Directorate General of Health Services publishes a national Core FHIR implementation guide, version 0.5.0, with national profiles, value sets, terminology bindings and an ICD-11 section. It is marked informative at maturity level 1 and based on FHIR R4, so it is a starting point for exchange, not a mature or mandatory standard.

## Notes

The guide is published by the Directorate General of Health Services (DGHS) under the Ministry of Health and Family Welfare, and describes itself as part of the Bangladesh Digital Health Blueprint. It aims to define how health information is exchanged safely between hospitals, clinics and national programmes, and mentions future cross-border exchange as a goal.

Its status matters. Version 0.5.0 is below 1.0, the guide is marked Informative rather than normative, and its maturity level is 1. It provides national FHIR profiles, value sets and terminology bindings, an ICD-11 implementation section, and a live sandbox at sandbox.fhir.dghs.gov.bd that implements the profiles for testing and integration only. A national implementation guide being public does not show that national systems implement it, and it does not show how terminology is governed in practice.

The guide also embeds an implementation assistant powered by a large language model. The guide itself says the assistant can make mistakes and that answers must be confirmed against the guide. That is a sensible disclosure, and it is worth recording as an example of an LLM placed next to a specification rather than in the clinical workflow.

The Global Digital Health Forum 2026 poster on a central national data repository is a separate lead, recorded unverified in gdhf-2026-poster-leads. Nothing in this guide establishes that the repository described there uses it.

## Claims

### The Bangladesh Core FHIR Implementation Guide is version 0.5.0, published by DGHS, marked Informative at maturity level 1 and based on FHIR 4.0.1.

- Claim review: unreviewed by none recorded, not dated
- Supports — [standard](<https://fhir.dghs.gov.bd/core/>): The guide's home page states version 0.5.0, Informative standards status, maturity level 1, and a FHIR 4.0.1 basis, published by DGHS under the Ministry of Health and Family Welfare.
  - Limitation: A publication page for the guide; it does not show adoption or conformance by any system.

### The guide publishes national FHIR profiles, value sets and terminology bindings for exchange across Bangladesh, with an ICD-11 implementation section, as part of the Bangladesh Digital Health Blueprint.

- Claim review: unreviewed by none recorded, not dated
- Supports — [standard](<https://fhir.dghs.gov.bd/core/>): The guide presents itself as part of the Bangladesh Digital Health Blueprint, defining national FHIR profiles, value sets and terminology bindings, with an ICD-11 implementation section.
  - Limitation: Scope as stated by the publisher; the profiles and bindings themselves were not reviewed.

### A public sandbox implements the BD Core profiles and terminology bindings for testing and integration.

- Claim review: unreviewed by none recorded, not dated
- Supports — [standard](<https://fhir.dghs.gov.bd/core/>): A public sandbox at sandbox.fhir.dghs.gov.bd is described as supporting FHIR R4 and implementing the BD Core profiles and terminology bindings for testing only.
  - Limitation: The sandbox was not queried; the claim is the guide's description of it.

### The guide includes a language-model implementation assistant that the guide itself says can make mistakes.

- Claim review: unreviewed by none recorded, not dated
- Supports — [standard](<https://fhir.dghs.gov.bd/core/>): The guide includes a large-language-model implementation assistant and states that it can make mistakes and must be checked against the guide.
  - Limitation: The assistant was not tested; its accuracy and data handling are unknown.

## Sources and positions

- [https://fhir.dghs.gov.bd/core/](<https://fhir.dghs.gov.bd/core/>)
  - The implementation guide's home page: version 0.5.0, Informative status, maturity level 1, FHIR R4 (4.0.1) basis, DGHS publication, scope, ICD-11 section, sandbox and LLM assistant.
  - Revision: Generated 2026-10-15; checked 2026-12-02

## Related records

- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [gdhf-2026-poster-leads](<https://mgifford.github.io/oln/records/gdhf-2026-poster-leads/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-public-implementations](<https://mgifford.github.io/oln/records/health-public-implementations/>)
- [health-digital-ehrs](<https://mgifford.github.io/oln/records/health-digital-ehrs/>)

## Next steps

Review the profile and terminology-binding list, query the sandbox, and find the guide's licence, maintenance owner and release cadence before relying on a version.

## Cite this record

Mike Gifford. "Bangladesh Core FHIR Implementation Guide." Mike Gifford \| Open Learning Network, 2026-12-02. https://mgifford.github.io/oln/records/health-bangladesh-core-fhir/

Stable identifier: `health-bangladesh-core-fhir`
