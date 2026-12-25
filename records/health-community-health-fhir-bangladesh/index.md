# Community health work on FHIR in Bangladesh

- Record: `health-community-health-fhir-bangladesh`
- Type: project
- Review: human-reviewed
- Verification: partially-verified
- Learning views: domain, research
- Captured: 2026-12-02
- Updated: 2026-12-02
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record and checked the case study and repository metadata
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-community-health-fhir-bangladesh/>

## Summary

BRAC's national community health worker programme upgraded its mHealth platform to a FHIR-compliant stack, using Ona's OpenSRP FHIR app built on the Android FHIR SDK, with mPower working alongside Open Health Stack and Ona on performance. The published account documents scale and engineering work, not the AI chatbot described on a 2026 GDHF poster.

## Notes

Google's Open Health Stack case study describes the BRAC mHealth system in Bangladesh as one of the largest community health worker deployments in the world: 4,500 community health workers and 1,500 other providers serving more than 90 million beneficiaries across 64 districts, with over 540 million service data points. Those figures are the case study's own.

The engineering story is the useful part. BRAC's Health, Nutrition and Population Program upgraded the platform to be FHIR-compliant. mPower worked with the Open Health Stack and Ona teams to improve the Android FHIR SDK that Ona's OpenSRP FHIR app is built on, and the case study reports average performance gains of about 35 times for household and service data, 3.5 times for patients and 8 times for pagination. The case study does not publish its benchmark method, so the numbers are a partner account, not an independent measurement. The Open Health Stack DPGA application separately lists mPower among technical partners adopting OHS components, which is consistent with the case study and says nothing about the chatbot.

On openness, the public mPower GitHub organisation contains fourteen repositories, most of them forks of OpenMRS or FHIR Core projects. The FHIR Core / OpenSRP 2 fork declares Apache-2.0; several other repositories have no recognised licence. No repository corresponding to the chatbot described on the GDHF poster was identified. The poster reports a local approved-answer bank, an AI fallback, expert review and explicitly simulated cost and utilisation results; none of that appears in the public sources checked, and it is not recorded here as a finding. The poster lead itself stays in gdhf-2026-poster-leads, marked unverified.

## Claims

### BRAC's mHealth system, as described in the Open Health Stack case study, is used by 4,500 community health workers and 1,500 other providers serving over 90 million beneficiaries in 64 districts.

- Claim review: unreviewed by none recorded, not dated
- Supports — [professional-assessment](<https://developers.google.com/open-health-stack/stories/mpower>): The case study states 4,500 community health workers and 1,500 other providers serving over 90 million beneficiaries across 64 districts.
  - Limitation: A partner case study published by the SDK provider; not independently audited and not peer-reviewed.

### Ona's OpenSRP FHIR app is built on the Android FHIR SDK, and mPower worked with the Open Health Stack and Ona teams to improve it for BRAC's programme.

- Claim review: unreviewed by none recorded, not dated
- Supports — [professional-assessment](<https://developers.google.com/open-health-stack/stories/mpower>): Ona's OpenSRP FHIR app is described as built on the Android FHIR SDK, with mPower working with the Open Health Stack and Ona teams on enhancements for BRAC's programme.
  - Limitation: A description of the stack by a participant; the code was not traced end to end.

### The case study reports performance improvements of roughly 35 times for household and service data, 3.5 times for patients and 8 times for pagination.

- Claim review: unreviewed by none recorded, not dated
- Supports — [professional-assessment](<https://developers.google.com/open-health-stack/stories/mpower>): The case study reports average improvements of about 35 times for households and services, 3.5 times for patients and 8 times for pagination after SDK changes.
  - Limitation: No baseline, dataset, device set or measurement method is published, so the figures cannot be reproduced.

### mPower's public repositories are mostly forks of other projects, including an Apache-2.0 FHIR Core / OpenSRP 2 fork, and none corresponds to the chatbot on its GDHF poster.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://github.com/Mpower-social>): The public organisation has fourteen repositories, mostly forks, including an Apache-2.0 FHIR Core / OpenSRP 2 fork, and no repository matching the poster's chatbot.
  - Limitation: Repository metadata is a snapshot; a private or renamed repository could exist, and forked code does not establish what the organisation deploys.

## Sources and positions

- [https://developers.google.com/open-health-stack/stories/mpower](<https://developers.google.com/open-health-stack/stories/mpower>)
  - Case study: BRAC mHealth scale, the FHIR upgrade, mPower's work with Open Health Stack and Ona, and the reported performance improvements.
  - Revision: Checked 2026-12-02
- [https://github.com/Mpower-social](<https://github.com/Mpower-social>)
  - Public organisation repositories: fourteen repositories, mostly forks, with licence metadata per repository.
  - Revision: Checked 2026-12-02
- [https://github.com/Mpower-social/fhircore-smart-health-bd](<https://github.com/Mpower-social/fhircore-smart-health-bd>)
  - Fork of FHIR Core / OpenSRP 2, declaring Apache-2.0.
  - Revision: Checked 2026-12-02
- [https://app.digitalpublicgoods.net/a/12111](<https://app.digitalpublicgoods.net/a/12111>)
  - DPGA application for Open Health Stack; lists mPower in Bangladesh among technical partners adopting its components.
  - Revision: Checked 2026-12-02

## Related records

- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [gdhf-2026-poster-leads](<https://mgifford.github.io/oln/records/gdhf-2026-poster-leads/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [health-community-care](<https://mgifford.github.io/oln/records/health-community-care/>)
- [health-bangladesh-core-fhir](<https://mgifford.github.io/oln/records/health-bangladesh-core-fhir/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [gdhf-2026-open-source-status](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>)

## Next steps

Trace the BRAC deployment to a current public description, check whether the FHIR app is still in production, and treat the poster's chatbot claims as unverified until a paper, code or evaluation exists.

## Cite this record

Mike Gifford. "Community health work on FHIR in Bangladesh." Mike Gifford \| Open Learning Network, 2026-12-02. https://mgifford.github.io/oln/records/health-community-health-fhir-bangladesh/

Stable identifier: `health-community-health-fhir-bangladesh`
