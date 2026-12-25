# What a GovStack compliance claim establishes: two models, self-assessment and unresolved migration

- Record: `govstack-compliance-evaluation`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited compliance, submission, testing and specification pages, drafted the record and the procurement questions; did not verify or approve it
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 compliance-evidence corrections; did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>

## Summary

GovStack's public compliance pages describe two different models. The marketplace pages define three categories (deployment, requirements and API) with Level 1 at more than 50% requirement coverage and Level 2 at more than 90%, while the 2.x specification pages require 100% of REQUIRED cross-functional and building-block requirements for a GovMarket listing and report RECOMMENDED coverage as a percentage. The testing site calls its form a self-assessment, and submission review checks completeness and plausibility rather than re-testing. The catalogue still displays Level 1 and Level 2, and no public page read explains how the two models map. The public list contains 54 assessment rows across 32 product groups, but two of those groups are the test entries "Test Entry" and "Test Software", leaving 30 named software products. The testing webapp defines -1 as SpecificationComplianceLevel.NA, displayed as N/A and used as the default when no level is selected; the data cannot distinguish not applicable from not assessed. Rows, product groups and unique products are therefore three different counts.

## Notes

The earlier public model. The 'How is Compliance Measured?' page evaluates three categories. Deployment compliance covers packaging, deployment and operation, with Level 1 meaning deployable but requiring considerable integration effort and Level 2 meaning deployable with minimal integration if the recommended infrastructure is followed. Requirement specification compliance covers functional and cross-cutting requirements from building-block specifications, with Level 1 at more than 50% of required features and requirements and Level 2 at more than 90%. API compliance is marked experimental, with Level 1 at at least one required API implemented and Level 2 at all required APIs implemented. A software solution reaches Level 1 by meeting minimum thresholds in at least one category and Level 2 by meeting nearly all thresholds.

The later model. The 2.x specification-use page says that to appear on GovMarket a software solution must comply with 100% of REQUIRED requirements in the cross-functional requirements and 100% of REQUIRED requirements in the building-block specification. RECOMMENDED requirements are used to show a percentage for additional confidence, not to decide the conformance verdict. The requirements model reinforces this: failing a single REQUIRED requirement disqualifies a product, a RECOMMENDED requirement is optional, a DRAFT requirement has no failing test, and a DEPRECATED requirement is retired but keeps its number. ARCH-ADR-7 restates the 100% rule and explains that core-plus-extension modules keep it meaningful for what a solution actually claims.

How a submission works. The submission page describes three phases. Awareness and relevance: understand the process and identify the building blocks the software may map to. Self-assessment and submission: submit container documentation or deployment metadata, API test-harness reports or results, and a fit-gap analysis against required features and cross-cutting requirements; this creates a Jira ticket. Review and listing: the GovStack team verifies the completeness and plausibility of the submission, and if accepted the software is listed with its compliance level and a link to the full report on testing.govstack.global. To qualify for listing, the software must achieve at least Level 1 in the requirement or API categories, so deployment compliance alone is not enough.

The testing site. It presents itself as a self-assessment form: the software requirements compliance form lets providers assess their products against functional requirements and cross-functional requirements. Its report list has columns for software version, building-block specification, building-block version, status, submission date, deployment compliance, requirement specification compliance and API compliance. Those columns show that the intended claim is scoped to a software version and a specification version, even when the model used to compute the level is the older one.

The public compliance list, fetched on 2026-12-04, returns 54 assessment rows in 32 product groups. Two groups are the apparent test entries 'Test Entry' and 'Test Software', so the raw groups are not 32 actual software products: 30 named products remain after those entries are excluded. Several products have more than one row because they were assessed against more than one building block or version; rows, groups and unique products are different counts. Most rows use 23Q4 (35) or 23Q4.1 (11), and each row records the building-block specification and version it assessed. Every deployment row is Level 1. Requirement rows are 25 at -1, 19 at Level 2 and 10 at Level 1. API rows are 52 at -1 and 2 at Level 1. The testing webapp source defines -1 as SpecificationComplianceLevel.NA, displayed as N/A, and uses it as the default when no level is selected. It is not a failed assessment, but the data does not distinguish a category judged not applicable from one simply not assessed. The list is the fullest public compliance data found, but it is not a requirement-level report and does not resolve the model conflict.

What a claim establishes. At most, a GovStack compliance claim establishes that a named software version was assessed against a named version of a named building-block specification, in one or more of the three categories, under a stated model, on a stated date, and that the submission passed a completeness and plausibility review. It may also establish that the software implements a set of required APIs and satisfies a proportion of the requirements, depending on which model was used.

What a claim does not establish. It does not establish that the software is secure in operation, accessible to disabled users, usable, well maintained, independently audited, free of defects, suitable for a particular country's legal context, or supported by a capable supplier. It does not establish institutional readiness, service quality or value for money. It does not establish that the software is open source or a digital public good. It does not, on the pages read, establish that the assessment was independently reproduced.

Ten questions a procurement team should ask. First, which building-block specification and which version, including the cross-functional requirement version, were assessed? Second, which modules or extensions did the solution claim, if the core-and-extension model applies? Third, which compliance model produced the level or percentage, and when? Fourth, which categories were assessed and which were excluded? Fifth, was the assessment self-assessed, reviewed for plausibility, or independently observed, and by whom? Sixth, was the software native or adapter-mediated? Seventh, what deployment profile and infrastructure assumptions were used? Eighth, what software version, commit or release was assessed, and has it changed since? Ninth, what requirement-level evidence exists: test reports, logs, fit-gap analysis, deployment documentation? Tenth, what was not assessed at all?

Absence of evidence is not evidence of failure. A blank RECOMMENDED requirement may mean no evidence was supplied, the requirement was judged inapplicable, or the assessor did not test it. A missing API result may mean the API category was out of scope. A procurement team should ask rather than infer. Conversely, a failed REQUIRED requirement is evidence of non-conformance under the 2.x model only if the same specification version and model apply.

Do not collapse the dimensions into one score. The old Level 2 could be reached with requirements above 90% under a threshold model; the new model would treat any failed REQUIRED requirement as non-conformance. A single label cannot express both. The safer practice is to read the requirement-level results, the category results, the model and the version, and to keep accessibility, security operations, supplier capability and service outcomes as separate judgements.

Why this matters. A compliance claim is often the first technical evidence a procurement team sees. It should be treated as a structured assertion with a scope and a method, not as a certificate. The unresolved mapping between the two models is recorded separately in govstack-compliance-model-disagreement.

## Claims

### The earlier public compliance model sets Level 1 at more than 50% and Level 2 at more than 90% of required features and requirements, with API compliance marked experimental.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The 2.x specification model requires 100% of REQUIRED cross-functional and building-block requirements for a GovMarket listing and reports RECOMMENDED coverage separately.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack's testing site presents the requirements compliance form as a self-assessment, and submission review checks completeness and plausibility rather than re-testing.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The software catalogue still filters by Level 1 and Level 2, the labels of the earlier model.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The testing report list has columns for software version and building-block specification version, indicating that a claim is intended to be version-scoped.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### GovStack allows an adapter to satisfy the specification contract if it complies with the cross-functional requirements, and treats the adapter as a transitional measure.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The public GovStack compliance list returned 54 assessment rows across 32 product groups on 2026-12-04; two groups are test entries, leaving 30 named software products. Most rows use 23Q4 or 23Q4.1; every deployment row is Level 1; 25 requirement rows and 52 API rows carry the undocumented code -1, presumed unassessed; two API rows are Level 1.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The 32 product groups in the 2026-12-04 compliance list include the apparent test entries 'Test Entry' and 'Test Software'; excluding them leaves 30 named software products.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The testing webapp defines the compliance level -1 as SpecificationComplianceLevel.NA, displayed as N/A and used as the default when no level is selected; the data cannot distinguish not applicable from not assessed, and -1 is not a failure.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [How is Compliance Measured?](<https://govstack.global/software/how-is-compliance-measured/>)
  - Defines three compliance categories and two levels: deployment, requirements (above 50% for Level 1, above 90% for Level 2) and API (experimental; at least one required API for Level 1, all for Level 2).
  - Revision: Checked 2026-12-04
- [How to Submit Software](<https://govstack.global/how-to-submit-software/>)
  - Describes the three-phase submission, the self-assessment evidence, the Jira ticket, the completeness and plausibility review, and the Level 1 entry requirement in the requirement or API categories.
  - Revision: Checked 2026-12-04
- [GovStack Testing: Software Requirements Compliance](<https://testing.govstack.global/>)
  - Presents the compliance form as a self-assessment and lists reports with columns for software version, building-block specification and version, status, submission date and the three compliance categories.
  - Revision: Checked 2026-12-04
- [5.5 Specification Use](<https://specs.govstack.global/architecture/5-specification-framework/5.5-specification-use>)
  - Says a GovMarket listing requires 100% of REQUIRED cross-functional requirements and 100% of REQUIRED building-block requirements, with RECOMMENDED coverage shown additionally.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [5.3 Requirements Model](<https://specs.govstack.global/architecture/5-specification-framework/5.3-requirements-model>)
  - Says a single failed REQUIRED requirement disqualifies a product, RECOMMENDED is optional, DRAFT has no failing test, and DEPRECATED keeps its identifier.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [6.4 Quality](<https://specs.govstack.global/architecture/6-cross-functional-requirements/6.4-quality>)
  - Classifies WCAG 2.1 AA as RECOMMENDED, IMMUTABLE and OBSERVABLE, so it is not part of the REQUIRED baseline.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [Building Block Software](<https://govstack.global/software/>)
  - The catalogue filters by building block and by Level 1 or Level 2 and links each listing to a full report.
  - Revision: Checked 2026-12-04
- [ARCH-ADR-7: Core and extensions](<https://raw.githubusercontent.com/GovStackWorkingGroup/specification-framework/development/ADR/ARCH-ADR-7.md>)
  - Restates that GovMarket lists a solution only if it meets 100% of REQUIRED requirements and argues that core-plus-extension modules keep that rule meaningful for claimed parts.
  - Revision: development branch; checked 2026-12-04
- [GovStack testing: public compliance list](<https://api.testing.govstack.global/compliance/list>)
  - The public compliance list API returned 32 product groups and 54 assessment rows on 2026-12-04: 35 rows at 23Q4, 11 at 23Q4.1, 3 at 1.1, 2 at 1.2.0, 2 at Development and 1 at 24Q3; all 54 deployment rows are level 1; requirement rows are 25 at -1, 19 at level 2 and 10 at level 1; API rows are 52 at -1 and 2 at level 1. Status codes are unexplained.
  - Revision: Fetched 2026-12-04

## Related records

- [govstack-compliance-model-disagreement](<https://mgifford.github.io/oln/records/govstack-compliance-model-disagreement/>)
- [govstack-marketplace](<https://mgifford.github.io/oln/records/govstack-marketplace/>)
- [govstack-specification-framework](<https://mgifford.github.io/oln/records/govstack-specification-framework/>)
- [govstack-sandbox-simulation](<https://mgifford.github.io/oln/records/govstack-sandbox-simulation/>)
- [govstack-evaluation-framework](<https://mgifford.github.io/oln/records/govstack-evaluation-framework/>)
- [govstack-compliance-evidence-question](<https://mgifford.github.io/oln/records/govstack-compliance-evidence-question/>)
- [govstack-adapter-conformance-question](<https://mgifford.github.io/oln/records/govstack-adapter-conformance-question/>)
- [open-scans](<https://mgifford.github.io/oln/records/open-scans/>)
- [oln-automated-checks-experiment](<https://mgifford.github.io/oln/records/oln-automated-checks-experiment/>)

## Next steps

Obtain one full report and check whether its requirement-level results, test environment and software version are reproducible. Ask GovStack which model applies to each specification version, whether any listing has been re-assessed under the 2.x rule, and what -1 means. Read the API test harness documentation. Cross-link the \`govstack-building-blocks\` map, which records provider self-assessments against 23Q4, and keep the compliance-model conflict as this record's unique contribution.

## Cite this record

Mike Gifford. "What a GovStack compliance claim establishes: two models, self-assessment and unresolved migration." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-compliance-evaluation/

Stable identifier: `govstack-compliance-evaluation`
