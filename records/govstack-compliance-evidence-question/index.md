# Can a GovStack compliance report be reproduced by a third party and used as contractual acceptance evidence?

- Record: `govstack-compliance-evidence-question`
- Type: question
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: DeepSeek Harness (deepseek-flash): Read the cited public sources, drafted the question record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-compliance-evidence-question/>

## Summary

A compliance report is useful as contractual acceptance evidence only if a third party can reproduce the result. GovStack's public process is a self-assessment reviewed for completeness and plausibility, with an API test harness and a report link, but no published fixtures, environment description or test logs were found. This question asks what would make a report reproducible and what would remain a judgement.

## Notes

What exists. The submission page describes deployment documentation, API test-harness reports and a requirement fit-gap analysis, followed by a completeness and plausibility review. The testing site describes a self-assessment and lists reports with software and specification versions. The specification template asks for deterministic tests with fixtures, sample data and environment assumptions.

What is missing. A public report that a third party can re-run; the harness version and configuration; the test data; the expected results; the logs; the identity and independence of the reviewer; and a statement of what was out of scope. Without these, a report is a claim about a test, not a reproducible result.

Why it matters. A contract needs an acceptance test that both parties can run and a remedy if it fails. If the buyer cannot reproduce the vendor's evidence, acceptance becomes a negotiation about trust rather than a test of the requirement.

What evidence would answer it. One complete report with a re-runnable harness, a clean environment and matching results; a documented reviewer independence model; and a contract example that used the report as an acceptance criterion. Until then, the honest position is that a report is structured evidence of a self-assessment, not a reproducible certification.

## Sources and positions

- [How to Submit Software](<https://govstack.global/how-to-submit-software/>)
  - Describes the self-assessment evidence, the Jira ticket and the completeness and plausibility review.
  - Revision: Checked 2026-12-04
- [GovStack Testing](<https://testing.govstack.global/>)
  - Presents the compliance form as a self-assessment and lists report columns but no published fixtures or logs.
  - Revision: Checked 2026-12-04
- [5.4 Specification Template: Testing](<https://specs.govstack.global/architecture/5-specification-framework/5.4-specification-template>)
  - Asks for deterministic tests, fixtures, sample data and environment assumptions.
  - Revision: Architecture 2.2.0; checked 2026-12-04
- [How is Compliance Measured?](<https://govstack.global/software/how-is-compliance-measured/>)
  - Defines the compliance categories and levels that a report would report against.
  - Revision: Checked 2026-12-04

## Related records

- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-sandbox-simulation](<https://mgifford.github.io/oln/records/govstack-sandbox-simulation/>)
- [govstack-shared-testing-infrastructure-question](<https://mgifford.github.io/oln/records/govstack-shared-testing-infrastructure-question/>)
- [govstack-procurement](<https://mgifford.github.io/oln/records/govstack-procurement/>)
- [govstack-compliance-model-disagreement](<https://mgifford.github.io/oln/records/govstack-compliance-model-disagreement/>)

## Next steps

Request one full report and try to reproduce it in a clean environment. Ask GovStack for the harness version, test data and reviewer independence rules. Compare with the reproducibility practices in oln-automated-checks-experiment.

## Cite this record

Mike Gifford. "Can a GovStack compliance report be reproduced by a third party and used as contractual acceptance evidence." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-compliance-evidence-question/

Stable identifier: `govstack-compliance-evidence-question`
