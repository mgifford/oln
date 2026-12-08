# GovStack publication manifest — 2026-12-08

This manifest records the review disposition for all 31 GovStack records after the maintainer's
five editorial decisions. It is a review aid, not an approval. **No record was approved,
published, verified or marked as verified by this review.** All 31 remain `pending`.

The `Checked` column means the public sources named in the record's `verification_note` were
read on 2026-12-04 as part of the earlier review. On 2026-12-08 the compliance counts were
recomputed from the saved JSON and the accessibility, health, marketplace and licensing
wording was revised from those same sources. No source was independently re-fetched for this
manifest, and no claim below should be read as a fresh verification.

## Publication candidates

These are suitable for the maintainer's final approval after the existing source, licence,
privacy and editorial checks. The corrections listed in the revise table do not apply to them.

| Record | Checked | Not independently checked | Corrections and uncertainties | Proposed verification | Reviewer note |
|---|---|---|---|---|---|
| `govstack-marketplace` (resource) | Catalogue, submission, service-company, experience-assessment and procurement pages; FAQ | Individual listings, full compliance reports, supplier performance | Four-object distinction and the list of what a listing does not establish added. Uncertain: whether listings show software and specification versions; which compliance model applies | `unverified` | Publish as discovery, not endorsement or procurement advice |
| `govstack-dpi-architecture` (resource) | Architecture, building-block and interoperability pages | Every building-block specification; a national implementation example | Stale branch note removed. Uncertain: the horizontal-capability list in detail | `unverified` | Publish as an OLN reading of the published architecture |
| `govstack-institutional-readiness` (resource) | GovLearn, enablement package and maturity references | Learning outcomes, attendance or institutional adoption | None substantive | `unverified` | Publish; do not imply the five-day package is validated |
| `govstack-lifecycle` (resource) | Lifecycle, adoption and feedback pages | Country adoption evidence; whether feedback has changed a specification | Stale branch note removed. Uncertain: the eleven stages are an OLN interpretation | `unverified` | Publish as an interpretation, not a GovStack process description |
| `govstack-mcp-server-test` (experiment) | Dated MCP probe on 2026-12-04: initialisation, four tools, search and ask | Rerun; the feedback tool was not called | Dated-observation scope added | `partially-verified` | Publish the observation with its date and method; not a guarantee of future behaviour |
| `govstack-open-source-stewardship` (resource) | Repository inventory, licence detections, DPG and community-health sources | A vendor sample; actual upstream contribution practice | Stale branch note removed. Uncertain: missing GitHub licence detection is not proof of no licence | `unverified` | Publish as a four-test framing, not a supplier judgement |
| `govstack-procurement` (resource) | Procurement, playbook and SRS guidance | Actual contracts, award decisions or acceptance tests | None substantive | `unverified` | Publish as guidance, not evidence that a procurement used it |
| `govstack-adapter-conformance-question` (question) | Framing and cited sources on 2026-12-04 | The answer; no adapter test | None; `question_status: open` retained | `unverified` | Publish as an open question; no owner identified |
| `govstack-compliance-evidence-question` (question) | Framing and cited compliance/submission sources | The answer; no full report reproduced | None; open status retained | `unverified` | Publish as an open question; no owner identified |
| `govstack-dpg-readiness-transfer-question` (question) | Framing and DPG/GovStack sources | The answer; no transfer test | None; open status retained | `unverified` | Publish as an open question; no owner identified |
| `govstack-interchangeability-question` (question) | Framing and cited specifications | The answer; no two-implementation test | None; open status retained | `unverified` | Publish as an open question; no owner identified |
| `govstack-requirements-traceability-question` (question) | Framing and requirement-model sources | The answer; no end-to-end trace test | None; open status retained | `unverified` | Publish as an open question; no owner identified |
| `govstack-shared-testing-infrastructure-question` (question) | Framing and testing/procurement sources | The answer; no cost or governance experiment | None; open status retained | `unverified` | Publish as an open question; no owner identified |
| `govstack-standards-feedback-question` (question) | Framing and specification/governance sources | The answer; no implementation-feedback case | None; open status retained | `unverified` | Publish as an open question; no owner identified |
| `govstack-total-cost-question` (question) | Framing and procurement/funding sources | The answer; no cost model | None; open status retained | `unverified` | Publish as an open question; no owner identified |
| `govstack-upstream-contribution-question` (question) | Framing and open-source/procurement sources | The answer; no supplier evaluation | None; open status retained | `unverified` | Publish as an open question; no owner identified |

## Revise before publication

| Record | Checked | Not independently checked | Corrections and uncertainties | Proposed verification | Reviewer note |
|---|---|---|---|---|---|
| `govstack` (project) | Public surfaces, repository inventory, agent surfaces | GovSpecs 2.0 strategy PDF; full sandbox | Licensing policy/detection/permission distinction added. Uncertain: licence of each draft artefact | `unverified` | Hold until the licensing wording is reviewed |
| `govstack-building-blocks` (resource) | Fourteen version-history pages, transition metadata, compliance list | Every provider; current version of each specification | Two test entries in the shared list noted; they are not products. Uncertain: seven version-label disagreements | `unverified` | Hold until the version labels are checked again |
| `govstack-specification-framework` (resource) | 2.x requirement model, classifiers, versioning pages | Full versioning proposal; outcome of ARCH-ADR-5 | Obligation levels separated from DRAFT/DEPRECATED lifecycle; stale branch note removed. Uncertain: 2.0 proposals are not current rules | `unverified` | Hold; do not present a proposal as published |
| `govstack-specification-governance` (resource) | Strategy, registry, draft process/framework, metadata | Strategy PDF; whether any draft was published | No substantive text change; draft/published distinction already explicit. Uncertain: empty registry, inconsistent names | `unverified` | Hold until the draft addresses are rechecked |
| `govstack-compliance-evaluation` (resource) | Both compliance models, submission/testing pages, saved list JSON, catalogue, ADR | Full report; test harness; meaning of `-1` | Counts corrected: 54 rows, 32 groups, two test entries, 30 named products; `-1` documented as presumed unassessed; self-assessment limit added | `unverified` | Hold; counts are arithmetic, not independent verification |
| `govstack-compliance-model-disagreement` (disagreement) | Both models, catalogue, ADR, submission page | Any GovStack migration statement | Self-assessment/certification/procurement distinction added. Uncertain: which model governs each version | `unverified` | Hold; keep reconciliation open |
| `govstack-accessibility-requirement-disagreement` (disagreement) | 1.0.0 and 2.x requirements, playbook, procurement guidance, WCAG 2.2 | Building-block specifications; legal advice | Five dimensions separated; WCAG 2.2 builds on 2.1/2.0 and 4.1.1 removed; OLN WCAG 2.2 AA/ATAG/WSG recommendation labelled as OLN's. Uncertain: no single GovStack baseline | `unverified` | Hold; do not weaken the inconsistent-baseline finding |
| `govstack-health-infrastructure` (resource) | WHO/ITU DPI-H draft, GovStack footnote, OCC public draft | DPI-H Appendix D; a combined implementation | Evidence layers separated; OCC's openEHR/FHIR choice labelled as OCC's, not a WHO/ITU/GovStack mapping. Uncertain: boundaries overlap | `unverified` | Hold; retain proposed-mapping label |
| `govstack-ai-skills` (skill) | Skills repository at commit `b20e934` on 2026-12-04 | Installing or executing a skill; a licence | None substantive; the record already says OLN cites and does not copy | `unverified` | Hold for the licence question |
| `govstack-sandbox-simulation` (resource) | Sandbox/simulation pages and specification testing template | Running the client-side simulation; scenario fixtures | Retrieval limit added: unreadable is not proof of nonexistence | `unverified` | Hold until the simulation is run |
| `govstack-working-groups` (resource) | Technical Community page, ADR metadata/chapters, version history | Charters; ARCH-ADR-5 outcome; 2.2.0 release note | Stale branch note removed. Uncertain: voting and decision rights | `unverified` | Hold until charters are available |
| `govstack-accessibility-sustainability-question` (question) | GovStack quality/playbook/procurement sources; WCAG, ATAG and WSG | The answer; an accessibility evidence experiment | Framing aligned with WCAG 2.2 AA baseline, applicable AAA, ATAG and WSG; ATAG source added. Uncertain: environmental method | `unverified` | Publish as open after policy review |
| `govstack-health-relationships` (question) | GovStack data requirement, DPI-H draft, OCC decisions | The hypotheses; no interview or experiment | None substantive; proposals remain proposals. Uncertain: which links can become documented | `unverified` | Publish as preliminary/open, not as established mapping |
| `govstack-health-standards-division-question` (question) | GovStack, FHIR, openEHR/FHIR and DPI-H sources | The answer; no responsibility-matrix test | Stale branch note removed. Uncertain: the boundaries are not universally fixed | `unverified` | Publish as open; no owner identified |

## Reclassify

| Record | Checked | Not independently checked | Corrections and uncertainties | Proposed verification | Reviewer note |
|---|---|---|---|---|---|
| `govstack-evaluation-framework` (practice) | GovStack compliance, WHO/ITU DPI-H, DPG Standard/self-assessment, WCAG/ATAG/ARRM/ACT/WSG | Testing the eight objects on a real procurement; external critique | Type changed from `resource` to `practice`; title and summary now say independent OLN proposal; four evidence states and no-composite rule made explicit. Uncertain: unvalidated | `unverified` | Publish as an evolving OLN proposal, not a GovStack framework or standard |

## Check-only notes

- **All questions remain open.** No question was answered, closed or assigned an owner. Where no
  owner exists, the review note should say the question is open for collaboration.
- **No approvals.** The editorial direction resolves the five policy questions; it does not
  replace the maintainer's named approval decision.
- **Provenance.** The 2026-12-08 edits retain the original `captured_at` dates, add
  `updated_at: 2026-12-08`, and add an `assisted_by` entry for the model-assisted editorial
  changes.
- **Unresolved source gaps.** The compliance `-1` code, GovStack's migration between the two
  compliance models, the licences of individual draft repositories, and a combined
  GovStack/DPI-H implementation remain unconfirmed.
