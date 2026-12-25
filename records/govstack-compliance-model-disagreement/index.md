# GovStack's compliance thresholds conflict between the marketplace pages and the 2.x specifications

- Record: `govstack-compliance-model-disagreement`
- Type: disagreement
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read both compliance models, the catalogue and the ADR, and drafted the disagreement without reconciling it; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 distinction between self-assessment, certification and procurement acceptance; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-compliance-model-disagreement/>

## Summary

The public 'How is Compliance Measured?' page defines Level 1 at more than 50% of required requirements and Level 2 at more than 90%, with API coverage from at least one to all required APIs. The 2.x specification-use page says a GovMarket listing requires 100% of REQUIRED cross-functional and building-block requirements, with RECOMMENDED coverage reported separately. The software catalogue still filters by Level 1 and Level 2. No page read states which model applies to which specification version or how the levels map to the 100% rule. A listed level is a provider self-assessment reviewed for completeness and plausibility; the pages read do not show independent re-testing, certification or procurement acceptance testing. OLN resolves the handling, not GovStack's internal mapping: because no public statement maps the models, readers must not equate a Level 1 or Level 2 label with the 2.x 100% rule. Use the requirement-level report for the specification version being procured. This is recorded as an accepted divergence.

## Notes

Position A: the threshold model. The 'How is Compliance Measured?' page evaluates deployment, requirement specification and API services. Requirement specification compliance is Level 1 at more than 50% of required features and requirements and Level 2 at more than 90%. API compliance is marked experimental, with Level 1 at at least one required API and Level 2 at all required APIs. Deployment compliance is about integration effort. A solution reaches Level 1 by meeting minimum thresholds in at least one category and Level 2 by meeting nearly all thresholds. The submission page is consistent with this model: a solution must reach at least Level 1 in the requirement or API categories to be listed.

Position B: the REQUIRED baseline. The 2.x specification-use page says a solution must comply with 100% of REQUIRED requirements in the cross-functional requirements and 100% of REQUIRED requirements in the building-block specification to appear on GovMarket. RECOMMENDED requirements are used only to show a percentage for additional confidence. The requirements model says a single failed REQUIRED requirement disqualifies a product. ARCH-ADR-7 restates the 100% rule and explains that core and extension modules keep it meaningful for what a solution actually claims.

The evidence that the conflict is live. The software catalogue still offers Level 1 and Level 2 as compliance filters and labels listings with those levels. The testing site's report list still has columns for deployment, requirement specification and API compliance. No page read says that the catalogue has migrated to the 100% rule, that the 100% rule applies only to new assessments, or that the Level 1 and Level 2 labels have been redefined.

Why this is not a simple version difference. It could be a migration in progress: the 2.x model applies to 2.x specifications while older building-block specifications and older assessments still use the threshold model. That would be a contextual difference, not a contradiction. But the pages do not state the scope, and the catalogue does not show which model produced each level. A buyer cannot tell whether a Level 2 listing means more than 90% coverage or 100% of REQUIRED requirements.

What is unresolved. Which specification versions use each model; whether the marketplace assessments have migrated; how a Level 1 or Level 2 maps to the 100% rule; whether a solution can be listed under the old model while a 2.x specification applies to it; whether a failed REQUIRED requirement is visible in a Level 2 listing; and who decides equivalence.

Self-assessment is not independent verification. The submission page describes a provider self-assessment, with GovStack checking completeness and plausibility. It does not describe a laboratory re-test, a certification body or a procurement acceptance test. A level can therefore be useful evidence for a buyer, but it does not replace due diligence, independent testing or a contractual acceptance process.

What a procurement team should do. Pin the specification version in the requirement. Ask for the requirement-level report, not only the level. Ask which model and which date produced it. Ask whether any REQUIRED requirement failed. Treat the Level label as a legacy summary unless GovStack confirms otherwise. Do not assume that a Level 2 listing satisfies the 2.x 100% rule.

OLN handling decision. The record cannot resolve what GovStack has not published. OLN therefore accepts the divergence for readers: the 2.x REQUIRED model governs a claim made against a 2.x specification; a Level 1 or Level 2 label is a legacy summary whose relationship to the 100% rule is unknown; a buyer must request the requirement-level report for the exact specification version. This is not a claim that GovStack has migrated or that the models are equivalent.

Why this record does not reconcile the positions. Reconciling them would require a decision by GovStack about which model is authoritative for which version, and a published mapping. Choosing one here would hide the ambiguity that a buyer needs to see. The record therefore keeps both positions and marks the reconciliation open.

## Claims

### The marketplace compliance page sets Level 1 at more than 50% and Level 2 at more than 90% of required features and requirements, with API compliance marked experimental.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The 2.x specification-use page requires 100% of REQUIRED cross-functional and building-block requirements for a GovMarket listing.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The software catalogue still filters and labels listings by Level 1 and Level 2.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### No page read states which model applies to which specification version or how Level 1 and Level 2 map to the 100% REQUIRED rule.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The GovStack submission process is a provider self-assessment reviewed for completeness and plausibility; the sources read do not show independent re-testing, certification or procurement acceptance testing.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [How is Compliance Measured?](<https://govstack.global/software/how-is-compliance-measured/>)
  - The threshold model: three categories, Level 1 above 50% and Level 2 above 90% of required features and requirements, API compliance experimental.
  - Revision: Checked 2026-12-04
- [5.5 Specification Use](<https://specs.govstack.global/architecture/5-specification-framework/5.5-specification-use>)
  - The REQUIRED baseline: a GovMarket listing requires 100% of REQUIRED cross-functional and building-block requirements, with RECOMMENDED coverage shown separately.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Building Block Software](<https://govstack.global/software/>)
  - The catalogue still offers Level 1 and Level 2 as compliance filters and labels listings with those levels.
  - Revision: Checked 2026-12-04
- [ARCH-ADR-7: Core and extensions](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/ADR/ARCH-ADR-7.md>)
  - Restates the 100% REQUIRED rule for GovMarket and explains core and extension modules as the unit a solution claims.
  - Revision: development branch; checked 2026-12-04

## Related records

- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [govstack-requirements-traceability-question](<https://mgifford.github.io/oln/records/govstack-requirements-traceability-question/>)
- [govstack-compliance-evidence-question](<https://mgifford.github.io/oln/records/govstack-compliance-evidence-question/>)

## Next steps

Ask GovStack which model governs each specification version, whether any listing has been re-assessed under 2.x, and how a Level 1 or Level 2 maps to the REQUIRED baseline. Publish the answer as a resolved reconciliation or an accepted divergence.

## Cite this record

Mike Gifford. "GovStack's compliance thresholds conflict between the marketplace pages and the 2.x specifications." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-compliance-model-disagreement/

Stable identifier: `govstack-compliance-model-disagreement`
