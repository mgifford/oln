# Terminology licensing: open software does not open the content

- Record: `terminology-content-licensing`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-27
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `60c914aa8649.6413a23166fb`

Canonical page: <https://mgifford.github.io/oln/records/terminology-content-licensing/>

## Summary

Open-source terminology servers do not make their content open. OCL software is MPL-2.0, but OCL Online content follows each publisher's licence and paid services are proprietary. Snowstorm is Apache-2.0, but SNOMED CT content needs a member or non-member licence; the GPS is CC BY-ND 4.0. CIEL is CC BY 4.0; LOINC and UCUM have custom free-but-restrictive licences; ICD-11 is CC BY-ND 3.0 IGO; openEHR specifications are CC BY-ND 3.0 and archetypes CC BY-SA. NoDerivatives terms constrain translations, extensions and modified redistribution.

## Notes

The core lesson is a separation of layers:

1\. Server software: OCL MPL-2.0, Snowstorm Apache-2.0. These licences cover code, not content.
2\. Hosted service: OCL Online has plan terms, API authentication and proprietary paid features; Snowstorm has no hosted service from SNOMED International.
3\. Terminology content: SNOMED CT member/non-member licences, GPS CC BY-ND 4.0, CIEL CC BY 4.0, LOINC custom, ICD-11 CC BY-ND 3.0 IGO, UCUM custom no-derivatives.
4\. Clinical models: openEHR specifications CC BY-ND 3.0, archetypes CC BY-SA.

NoDerivatives is not the same as "no commercial use". It allows commercial use of the unmodified work but blocks adapted redistributions. That distinction matters for a country that wants to translate or extend a terminology. CC BY 4.0 (CIEL) allows adaptation with attribution; CC BY-ND (GPS, ICD, UCUM, openEHR specs) does not.

What is unresolved. The CIEL licence conflict (older OCL wiki non-commercial wording vs CC BY 4.0) is recorded in the CIEL record. The exact SNOMED member/non-member rules for national extensions and translations need a legal reading, not this summary.

## Claims

### An open-source terminology server licence does not grant rights to the terminology content it serves; OCL, Snowstorm, SNOMED CT, GPS, CIEL, LOINC, ICD-11, UCUM and openEHR each have separate terms.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Several important resources use NoDerivatives terms (GPS CC BY-ND 4.0, ICD-11 CC BY-ND 3.0 IGO, UCUM no derivatives, openEHR specifications CC BY-ND 3.0), which constrains translations, national extensions and modified redistribution.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Full SNOMED CT outside member countries requires an annual licence and fees; the GPS is free but lacks the semantic structure needed for many uses.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [The OCL Digital Public Good](<https://github.com/OpenConceptLab/.github/blob/main/DIGITAL-PUBLIC-GOOD.md>)
  - OCL code is MPL-2.0 with the OCL Healthcare Disclaimer; documentation is CC BY 4.0; OCL Online paid services are proprietary; content is licensed by its publishers.
  - Revision: read 2026-12-04
- [OCL Terms of Use](<https://openconceptlab.org/terms-of-use>)
  - OCL hosts content; publishers own it and their stated licences govern use; absent a licence, permission should not be assumed.
  - Revision: read 2026-12-04
- [Snowstorm LICENSE.md](<https://github.com/IHTSDO/snowstorm/blob/master/LICENSE.md>)
  - Snowstorm is Apache-2.0.
  - Revision: read 2026-12-04
- [Licensing \| SNOMED](<https://www.snomed.org/licensing>)
  - Full SNOMED CT in non-member territories needs an annual licence and statement of usage; fees are by World Bank income band.
  - Revision: read 2026-12-04
- [GPS \| SNOMED International](<https://www.snomed.org/gps>)
  - The GPS is CC BY-ND 4.0 and free worldwide, without membership or affiliate licence.
  - Revision: read 2026-12-04
- [CIEL terminology \| Digital Public Goods Alliance](<https://app.digitalpublicgoods.net/a/11053>)
  - CIEL is listed as CC BY 4.0; third-party lexical codes are excluded.
  - Revision: read 2026-12-04
- [LOINC License](<https://loinc.org/kb/license/>)
  - LOINC is free to use, copy and distribute for commercial or non-commercial purposes, with attribution and a prohibition on changing LOINC content or creating another vocabulary standard from it.
  - Revision: read 2026-12-04
- [ICD-11 License](<https://icd.who.int/docs/icd-api/license/>)
  - ICD-11 is licensed CC BY-ND 3.0 IGO.
  - Revision: moved; read 2026-12-26
- [UCUM Copyright Notice and License](<https://ucum.org/license>)
  - UCUM is free of charge but forbids derivatives, modification and use to create a different units standard; attribution is required.
  - Revision: read 2026-12-04
- [openEHR specifications](<https://specifications.openehr.org/>)
  - openEHR specifications are published under CC BY-ND 3.0; archetypes use CC BY-SA (per openEHR licensing policy).
  - Revision: read 2026-12-04
- [openEHR licensing changes policy (community consultation)](<https://discourse.openehr.org/t/community-consultation-openehr-licensing-changes-policy/11688/5>)
  - The openEHR Foundation says it uses CC BY-SA for archetypes and CC BY-ND for specifications and other technical documentation.
  - Revision: read 2026-12-04

## Related records

- [ocl-open-concept-lab](<https://mgifford.github.io/oln/records/ocl-open-concept-lab/>)
- [ocl-terminology-toolkit](<https://mgifford.github.io/oln/records/ocl-terminology-toolkit/>)
- [ocl-online-services](<https://mgifford.github.io/oln/records/ocl-online-services/>)
- [snomed-international](<https://mgifford.github.io/oln/records/snomed-international/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)
- [snomed-global-patient-set](<https://mgifford.github.io/oln/records/snomed-global-patient-set/>)
- [ciel](<https://mgifford.github.io/oln/records/ciel/>)
- [occ-terminology-architecture](<https://mgifford.github.io/oln/records/occ-terminology-architecture/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)

## Next steps

Ask SNOMED International and CIEL/OCL to confirm the current terms for national extensions and translations. Check whether the GPS can be used in a FHIR ValueSet without a separate SNOMED licence. Review OCC's content-licensing assumptions against this table.

## Cite this record

Mike Gifford. "Terminology licensing: open software does not open the content." Mike Gifford \| Open Learning Network, 2026-12-27. https://mgifford.github.io/oln/records/terminology-content-licensing/

Stable identifier: `terminology-content-licensing`
