# Costs of Technological Frictions: Evidence from EHR (Non-)Interoperability

- Record: `health-ehr-interoperability-frictions`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-10
- Updated: 2026-12-16
- AI assistance: Claude Code (Claude): read the working paper at the maintainer's request, starting from the Open Care Commons research catalogue, and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/health-ehr-interoperability-frictions/>

## Summary

An April 2025 economics job market paper by Rebekah Dix, Kelsey Moran and Thi Mai Anh Nguyen, not peer reviewed, on what EHR non-interoperability costs patients who move between US hospitals. Using Medicare claims from 2005 to 2019 and hospital EHR vendor data, it finds that when two hospitals come to use the same vendor, charges and readmissions for patients shared between them fall by 4% and 11%, and the pair shares 8% more transfers and 9 to 10% more referrals. A demand model estimates that removing all interoperability frictions would move 7.5% of patients to different hospitals and raise joint hospital-patient welfare by 21%. In its simulations, a single-vendor market recovers more of that gain than raising only within-vendor interoperability, and a public minimum standard set at today's average recovers a third of it.

## Notes

Design. The authors combine the American Hospital Association IT Survey and HIMSS data on hospital EHR vendors with CMS Medicare claims from 2005 to 2019. From 2005 to 2019 an average of 8.4% of hospitals switched EHR vendor each year; by 2019 Epic held nearly half of hospital beds and Cerner a quarter. They use vendor switches as an event study: interoperability between a pair of hospitals changes when one of them changes vendor. They separate a direct effect, better information exchange for shared patients, from an allocative effect, patients being sent to different hospitals because exchange is easier with them.

Findings. Moving to the same vendor lowered charges (4%) and readmissions (11%) for transferred and referred patients and increased shared transfers (8%) and referrals (9 to 10%), with the largest effects for pairs that already shared patients and for switches to Epic. Patient outcomes improved when a sending hospital switched to the vendor used by higher-quality hospitals in its market and worsened in the opposite case. The authors estimate within-vendor interoperability as better than across-vendor interoperability for all vendors but not complete for most; Epic is the only vendor whose within-vendor level approaches complete, and across-vendor levels are low.

Counterfactuals. Removing all frictions would redirect 7.5% of patients and raise welfare by 21%, which the authors equate to a 57 km reduction in travel distance. Perfecting only within-vendor interoperability achieves 34% of that gain. A scenario in which every hospital uses Epic achieves 61%, but the authors warn that such a monopoly may have consequences, such as higher prices, that their model does not capture. A public minimum interoperability standard set at the current average level achieves 34%, and higher minimums achieve more. They present public standards and initiatives such as TEFCA as a way to capture some of the gains without reducing competition.

Reading notes. This is a single working paper whose front page links to a later version, which was not located, and it has not been through peer review. It covers US Medicare patients who are transferred or referred, not all care, and measures interoperability indirectly through patient flows and vendor choice rather than by testing exchange. It does not evaluate FHIR, openEHR or any open standard. It is a real challenge to the assumption that multi-vendor, standards-based exchange performs as well as a dominant vendor's internal network, and an argument, from the same authors, that enforced minimum standards are the policy response to that gap. Both halves should be cited together.

## Claims

### In US Medicare data from 2005 to 2019, when two hospitals switched to the same EHR vendor, charges and readmissions for patients transferred or referred between them fell by 4% and 11%, and the pair shared 8% more transfers and 9 to 10% more referrals.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### In the paper's simulations, a single-vendor market recovers 61% of the welfare gain from removing all interoperability frictions, while a public minimum interoperability standard set at the current average recovers 34%; the authors caution that a monopoly may have costs their model omits.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Costs of Technological Frictions: Evidence from EHR (Non-)Interoperability](<https://cowles.yale.edu/sites/default/files/2025-05/moran_jmp.pdf>)
  - Dix R (MIT), Moran K (MIT) and Nguyen TMA (NYU), job market paper dated 3 April 2025, not peer reviewed. An event study of hospital EHR vendor switches using US Medicare claims, 2005 to 2019, and a hospital demand model. It finds direct and allocative effects of interoperability, estimates large welfare losses from frictions, and argues that public minimum interoperability standards could capture part of the gain without the competitive harms of a single-vendor market. Supported by NSF and NIA fellowships and grants named in the paper.
  - Revision: Version dated 2025-04-03, PDF path dated 2025-05; checked 2026-12-10

## Related records

- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [health-catalonia-health-it-retrospective](<https://mgifford.github.io/oln/records/health-catalonia-health-it-retrospective/>)
- [health-us-federal-ehr](<https://mgifford.github.io/oln/records/health-us-federal-ehr/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [procurement-open-practice](<https://mgifford.github.io/oln/records/procurement-open-practice/>)

## Next steps

Find the latest version of the paper and check whether it has been published, then compare it with systematic reviews of health information exchange outcomes. Ask whether any standards-based, multi-vendor network has been measured against a single vendor's internal exchange on the same outcomes.

## Cite this record

Mike Gifford. "Costs of Technological Frictions: Evidence from EHR (Non-)Interoperability." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/health-ehr-interoperability-frictions/

Stable identifier: `health-ehr-interoperability-frictions`
