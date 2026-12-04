# GovStack integration: implementation report

Date: 2026-12-04. Working tree: `/Users/mgifford/oln`, branch `feat/typed-surfaces`.
Status: **nothing approved, published, pushed, merged or deployed.** All 25 new records are
`pending`; the three existing-record changes are staged in `knowledge/updates/` and not applied.
Plan review: state sampled at 2026-12-04 13:06; state is unchanged from 12:23. The branch is 0 commits ahead and 67 behind `origin/main`; the
one validation error is a symptom of that gap, not a defect in the GovStack records.

## 1. What was done

- Read the OLN charter, principles, workflow, governance, record schema and graph/validation code.
- Read the existing OLN records that the brief names, and checked which identifiers still exist.
- Fetched and read the GovStack website, the specification documentation, the specification
  framework repository and decision records, the testing and marketplace pages, the
  implementation playbook, the WHO/ITU DPI-H draft, the DPG Standard and maturity material, and
  the W3C accessibility and sustainability standards cited in the brief.
- Created 25 records: 12 substantive resource records, 11 research questions, 2 disagreements.
- Staged 3 updates to approved records.
- Added two topics to `config/topics.json`.
- Ran the test suite, validation, build, doctor, preview and an isolated MCP/graph check.

### 1.1 State review at 12:23

| Item | State | Consequence |
|---|---|---|
| Branch | `feat/typed-surfaces`, 0 ahead / 67 behind `origin/main` | The branch predates substantial upstream knowledge work. |
| GovStack records | 25 untracked files, all pending | Unchanged since the first report; no review or approval happened. |
| Staged updates | 3 pending | Unchanged. |
| Validation | 1 error: untracked `knowledge/dpg-registry-health-lesson.json` references `dpg-registry-health` | That record is on `origin/main`, not on this branch. Merging main fixes the error. |
| Schema drift | `origin/main` adds the `needs_review` boolean and review-history field | The current records do not set it, so they remain valid. Reviewers should use `--needs-review` only if publishing before full review. |
| Topic drift | `origin/main` has no new topics | The two new topics are still the only taxonomy change and should merge without conflict. |
| New upstream records relevant to this cluster | `dpg-maturity-assessment`, `dpg-registry-health`, `fhir-openehr-shared-vocabulary`, `health-standards-map`, `gdhf-2026-ohs-foundation-session`, `gdhf-2026-open-models-panel`, `gdhf-2026-pacific-digital-health-academy`, `alvin-marcelo-capacity-building` | The post-merge link pass has concrete targets; see 12.2 Phase 1. |
| Upstream data | `docs/data/health-dpgs-2026-12-03.csv` and its provenance note | The DPG registry record rests on a working table; the DPG readiness question should point to it rather than re-derive counts. |

The practical implication: do not review the GovStack cluster in isolation on this branch. Merge
or rebase onto `origin/main` first, then run the link pass and the validation. The records were
written to survive that merge: they use existing ids, add no new dependencies, and cite no
private material.

### 1.2 Latest upstream review (14:49)

`origin/main` moved from `08c7682` to `cd3104f`: 67 commits ahead of this branch. The latest
code is healthy when checked out in an isolated worktree: **99 records (85 approved, 14
pending), 438 tests pass, validate reports 0 errors and 1 terminology warning**. This branch
still has 404 tests, 96 records and the one branch-gap error. Nothing was merged.

What changed upstream:

- **Typed relations (ADR 0020, commit `e31be75`).** A record may carry `relations`: eleven
  types (`implements`, `partially-implements`, `tested-against`, `deployed-in`, `depends-on`,
  `extends`, `governed-by`, `complements`, `overlaps`, `conflicts-with`, `aligns-with`), each
  with a status (`documented`, `proposed`, `hypothesis`), an optional subject, a version, an
  observation date, `drafted_by` and a note. A `documented` relation must name a claim in the
  same record whose evidence has stance `supports`. Proposed and hypothesis relations render
  under "not a finding". The graph turns each relation into an edge whose origin is its status.
- **Upstream inventories and MCP probes (ADR 0021).** `repo-inventory` writes
  `reports/repositories/<id>.json` (GovStack: 81 repositories, licences, filing kind, activity
  band); `mcp-probe` writes `reports/mcp/<host>.json` without calling a tool (GovStack's
  documentation server: four tools, no resources or prompts). `config/inventories.json` holds
  the filing rules. Both run on demand.
- **The GovStack mapping (commit `9616e76`).** Six pending records — `govstack`,
  `govstack-specification-governance`, `govstack-building-blocks`,
  `govstack-health-relationships`, `govstack-ai-skills`, `govstack-mcp-server-test` — plus
  `upstream-community-mapping-lesson`; `docs/audit/2026-12-04-govstack-backlog.md` and
  `...-lessons.md`; four GovStack repositories added to tracked sources; and
  `docs/data/health-dpgs-2026-12-03.csv` with its provenance note.
- **A `needs_review` field.** `approve --needs-review` publishes before the full review and
  labels the record; approving again without it clears the label. This does not change the
  existing records, but it is the honest route if a record is published early.

What it means for this cluster:

1. **Two strong overlaps.** `govstack-overview` overlaps the upstream `govstack` project
   record; `govstack-standards-governance` overlaps `govstack-specification-governance`. The
   upstream records are richer on sources, surfaces, repository inventory, MCP and the
   authority problem; the new records are richer on the lifecycle, procurement, evaluation and
   the compliance/accessibility conflicts. Two overviews and two governance records should not
   both be published without a decision.
2. **Untyped `related` is no longer enough.** The substantive links should become `relations`
   with a type, status, version and observation date. A record-to-record editorial link is
   `proposed` and `drafted_by: model`; a link an upstream source documents is `documented`
   with a claim whose evidence supports it.
3. **The branch gap is now a content problem, not only a validation error.** Merging main
   brings `dpg-registry-health`, `dpg-maturity-assessment`, `health-standards-map`,
   `fhir-openehr-shared-vocabulary`, `gdhf-2026-ohs-foundation-session` and the capacity
   records. The post-merge pass should link and, where necessary, merge rather than duplicate.

## 2. Records created

### Substantive records (12)

| Record | Type | What it establishes |
|---|---|---|
| `govstack-overview` | resource | The four offerings (GovSpecs, GovTest, GovLearn, GovMarket), the release state, and an OLN eleven-stage lifecycle that is explicitly labelled as interpretation. |
| `govstack-standards-governance` | resource | Working groups, participation roles, the draft framework, ADR-5/ADR-7, version history and what is not documented about decision rights. |
| `govstack-specification-framework` | resource | Requirement identifiers, level/observability/mutability classifiers, whole-specification versioning, testing mapping, and a comparison with FHIR, openEHR, WCAG, ACT, OpenACR and SMART. |
| `govstack-dpi-architecture` | resource | Building blocks as REST-API modules, the nine principles, interoperability layers, the limits of GovStack's DPI scope, and horizontal versus clinical capabilities. |
| `govstack-procurement` | resource | The five-step procurement sequence, the SRS annex, the eight criteria, software/service separation, what is missing (TCO, exit terms, acceptance procedure), and the product/service/commons distinction. |
| `govstack-compliance-evaluation` | resource | The two compliance models, self-assessment and plausibility review, what a claim establishes and does not, and ten questions a procurement team should ask. |
| `govstack-sandbox-simulation` | resource | The simulation's fictional scenario, the client-side application shells, the difference between demonstration and conformance evidence, and what a reproducible demonstration would need. |
| `govstack-institutional-readiness` | resource | GovLearn, the Enable Package, the playbook's external maturity models, the DPG self-assessment, and a proposed government capability set. |
| `govstack-marketplace` | resource | Software and service listings, the submission order, the service-company ladder, and what a listing is not. |
| `govstack-open-source-stewardship` | resource | Six separate tests (standards, licence, DPG, community, supplier, institution), the proposed supplier evidence set, anti-proxies and continuing-evidence mechanisms. |
| `govstack-health-infrastructure` | resource | WHO/ITU DPI-H's two layers, twelve components and seven goals; FHIR, openEHR, IHE and SMART roles; the single GovStack citation; three conformance questions. |
| `govstack-evaluation-framework` | resource | Eight evaluation dimensions, their objects, evidence, methods and limits; mandatory versus desirable evidence; three evidence states; no composite score. |

### Research questions (11, all `open`)

| Record | Question |
|---|---|
| `govstack-requirements-traceability-question` | Can a procurement requirement be traced to a versioned GovStack requirement identifier, and back? |
| `govstack-compliance-evidence-question` | Can a compliance report be reproduced by a third party and used as contractual acceptance evidence? |
| `govstack-interchangeability-question` | How independently interchangeable are two implementations of the same building block? |
| `govstack-adapter-conformance-question` | What evidence distinguishes an API-compatible adapter from a natively conforming implementation? |
| `govstack-upstream-contribution-question` | How should a government evaluate a supplier's ongoing upstream contribution? |
| `govstack-dpg-readiness-transfer-question` | Which DPG maturity indicators transfer to government institutional readiness? |
| `govstack-accessibility-sustainability-question` | How can accessibility and environmental sustainability become meaningful infrastructure requirements? |
| `govstack-health-standards-division-question` | How can FHIR, openEHR and GovStack be used together without duplicating responsibilities? |
| `govstack-shared-testing-infrastructure-question` | Can public procurement fund shared conformance testing infrastructure? |
| `govstack-standards-feedback-question` | How can implementation evidence feed back into specifications, and what happens to conformance when upstream changes? |
| `govstack-total-cost-question` | How should governments measure total cost of ownership, including upstream maintenance? |

The thirteen candidate questions in the brief were consolidated into eleven: upstream-change
conformance was folded into the feedback question, and substitution and data portability into
the interchangeability question. The conformance-evidence and shared-testing questions were kept
separate because they have different owners and funding models.

### Disagreements (2, `reconciliation.status = open`)

| Record | Difference |
|---|---|
| `govstack-compliance-model-disagreement` | Level 1/2 thresholds above 50%/90% on the marketplace page versus 100% of REQUIRED requirements in the 2.x specifications, while the catalogue still shows Level 1/2. |
| `govstack-accessibility-requirement-disagreement` | WCAG 2.1 AA as RECOMMENDED in the quality requirement versus WCAG 2.2 AA as "must" in the playbook, plus the absence of any accessibility requirement in 1.0.0. |

Both use `relationship: normative-disagreement` and leave reconciliation open. They do not
silently choose a winner.

## 3. Staged updates to approved records

Three updates are staged in `knowledge/updates/`, all `pending`:

| Record | Change | Why |
|---|---|---|
| `procurement-ditap` | add `govstack-procurement` | DITAP trains acquisition professionals; GovStack supplies the technical requirement artefacts. Complementary, not equivalent. |
| `oln-automated-checks-experiment` | add `govstack-compliance-evaluation`, `govstack-compliance-evidence-question` | Both concern the gap between automated evidence and a conformance verdict. |
| `wsg` | add `govstack-accessibility-sustainability-question`, `govstack-evaluation-framework` | The Web Sustainability Guidelines are guidance, not a requirement; the question and framework show the gap. |

Four further reciprocal links were considered (`gov-oss-procurement`,
`gov-oss-evaluation-questions`, `gov-oss-digital-public-goods`, `health-interoperability`) but
were **not** staged: each of those records already has an applied update file, and the supported
`stage` path keeps one update file per record, so staging would have overwritten the applied
provenance. The new records already cite all four, so the graph edges exist in one direction.
A reviewer can stage those four later if reciprocal links are wanted.

No approved record was edited. No staged update was applied.

## 4. Sources

- 25 new records cite **65 unique URLs** in **149 source references**.
- **61 URLs** were not previously cited in this checkout.
- **4 URLs** were already in the OLN source catalogue and were reused rather than duplicated:
  `https://specifications.openehr.org/`, `https://www.digitalpublicgoods.net/standard`,
  `https://www.w3.org/TR/WCAG22/`, `https://www.w3.org/TR/web-sustainability-guidelines/`.
- New primary GovStack sources include the homepage, offerings, compliance measurement, software
  submission, software catalogue, service companies and their experience-assessment page,
  GovLearn, Enable Package, Technical Community, simulation description, FAQ, principles,
  GovSpecs 2.0 strategy, the specifications introduction, architecture, building blocks,
  specification model, requirements model, template, specification use, quality and development
  cross-functional requirements, the 1.0.0 cross-cutting requirements, the interoperability
  architecture, the DPI chapter, the maturity-assessment chapter, the capacity-building chapter,
  the five-step procurement chapter and its three subpages, the Service Patterns page (version 0.3), and the playbook version history.
- New framework sources: the repository, metadata, requirements chapter, versioning proposal,
  ARCH-ADR-5, ARCH-ADR-7, and the specifications repository.
- New standards and health sources: the WHO/ITU DPI-H Draft V1.0 PDF (254 pages), FHIR R4 and
  its profiling page, openEHR and its archetype overview, OpenHIE, WHO SMART, WCAG 2.2, ATAG,
  ARRM, ACT and OpenACR.
- New DPG sources: the DPG Standard, the maturity self-assessment, the maturity-indicators
  repository (renamed from CoP-Maturity-Indicators) and the maturity-tool repository.

**Duplicate risk to reconcile.** The DPI-H draft, the DPG Standard and the DPG self-assessment
are already cited by records that exist on `origin/main` (`who-dpi-h-reference-architecture`,
`dpg-maturity-assessment`) but are not in this working tree. They appear as new URLs here. When
this branch is reconciled with `origin/main`, the new health and readiness records should link
to those existing records and the source positions should be compared rather than duplicated.

**Not re-captured.** Existing OLN records already cover DITAP, the WHO SMART Guidelines, Open
Health Stack, ABDM, openEHR's provenance model, and the open-source procurement, licensing, DPG
and governance material. This work relates to those records instead of re-summarising their
sources.

## 5. Taxonomy changes

Two topics were added to `config/topics.json`:

| Topic | Label | Generic | Why |
|---|---|---|---|
| `digital-public-infrastructure` | Digital public infrastructure | yes | 15 records in the preview use it. It distinguishes reusable public infrastructure, building blocks and interoperability from `digital-public-goods` (a recognition status) and from procurement or government generally. |
| `evaluation` | Evaluation | yes | 19 records in the preview use it. It covers conformance, institutional maturity, supplier assessment, project sustainability, evidence quality and service outcomes; `testing` alone is too narrow and is mostly accessibility tooling. |

Both are marked `generic: true` for the same reason `procurement`, `sustainability` and `testing`
are: they are broad navigational categories, and the graph's shared-feature rule should not use
them as the basis of a "related records" suggestion. Verified in the preview graph: neither topic
appears as a suggestion reason, and the suggestion list still uses sources and specific topics.
Stable pages were generated at `preview/topics/digital-public-infrastructure.html` and
`preview/topics/evaluation.html`; the public build also creates the pages, empty until records
are approved. No overlapping new category was created.

## 6. Relationships established

The 25 records add **174 `related` entries to 48 unique targets**: 23 existing OLN records and
all 25 new records. The main substantive links:

- **Procurement:** `procurement-ditap` ↔ `govstack-procurement` (training versus technical
  requirements); `gov-oss-procurement` → `govstack-procurement` and `govstack-marketplace`;
  `procurement-open-practice`, `procurement-posterity-global` and `gov-oss-evaluation-questions`
  → the procurement or evaluation records.
- **Digital public goods and infrastructure:** `gov-oss-digital-public-goods` →
  `govstack-dpi-architecture` and `govstack-open-source-stewardship`; `gov-oss-governance-funding`,
  `gov-oss-licensing` and `gov-oss-usability-sustainability-sovereignty` → the stewardship and
  upstream-contribution records.
- **Evaluation and testing:** `open-scans`, `vital-core`, `oln-automated-checks-experiment`,
  `guidepup` and `wai-users` → the evaluation framework or the compliance evidence question. These are specificity relations: an automated scan is one kind of evidence,
  not a conformance verdict.
- **Health:** `health-interoperability`, `health-open-health-stack`,
  `health-cross-border-data-sharing`, `health-procurement-accessibility-ai`,
  `openehr-data-sovereignty-fit`, `gdhf-2026-india-nha-abdm`, `health-clinical-systems` and
  `who-smart-guidelines` → `govstack-health-infrastructure` or the health-standards question.
- **Sustainability and accessibility:** `wsg`, `wai-users` and `health-procurement-accessibility-ai`
  → the accessibility/sustainability question and the two disagreement records.

**Limitation of the data model.** `relationship` is a single field on a record, not a property of
each `related` edge. Two records need different relation types for different neighbours (for
example, `govstack-compliance-evaluation` both extends and disagrees with other records). The
graph therefore emits `references` edges for all `related` entries, and the nature of each
difference is carried in the notes. Only the two disagreement records use `relationship`, with
`normative-disagreement`. No unrecognised edge type was introduced.

### 6.1 Reconciliation with the upstream GovStack records

The upstream branch already has six GovStack records. They do not use the same ids as this
cluster, so merging both would leave duplicate overviews and duplicate governance records unless
one is merged or retired. The matrix is the proposed reconciliation.

| New record | Closest upstream record | Overlap | Proposed action |
|---|---|---|---|
| `govstack-overview` | `govstack` (project) | Strong: both map the offerings and surfaces | Make `govstack` canonical; fold the lifecycle and feedback analysis into it, or keep this as a smaller `govstack-lifecycle` companion. Do not publish two overviews. |
| `govstack-standards-governance` | `govstack-specification-governance` | Strong: both cover GovSpecs 2.0, the framework, the registry and authority | Merge the working-group, ADR-5 and ADR-7 material into the upstream record; retire the duplicate. |
| `govstack-specification-framework` | `govstack-specification-governance`, `govstack-building-blocks` | Partial | Keep. The requirement model and the FHIR/openEHR/WCAG/ACT/OpenACR comparison are unique; add `complements` relations. |
| `govstack-dpi-architecture` | `govstack-building-blocks` | Partial | Keep. The nine principles, interoperability layers and DPI scope limits are unique; add `complements`. |
| `govstack-procurement` | none | None | Keep. |
| `govstack-compliance-evaluation` | `govstack`, `govstack-building-blocks` | Partial: self-assessment and the catalogue are upstream | Keep. The two-model conflict and the procurement checklist are unique; add `complements`. |
| `govstack-sandbox-simulation` | `govstack` (sandbox mention) | Partial | Keep. The reproducibility analysis is unique. |
| `govstack-institutional-readiness` | `alvin-marcelo-capacity-building`, `gdhf-2026-pacific-digital-health-academy` | Partial: capacity building | Keep; add `complements` to both. |
| `govstack-marketplace` | `govstack-building-blocks` | Partial: catalogue and self-assessments | Keep. The service-company ladder is unique; add `complements`. |
| `govstack-open-source-stewardship` | `govstack-ai-skills`, `govstack` (repository licences) | Partial: unlicensed repositories | Keep. The supplier evidence set is unique; add `complements`. |
| `govstack-health-infrastructure` | `govstack-health-relationships` | Strong on health relations | Keep as the DPI-H resource; merge any duplicated health relation claims; add `complements`. |
| `govstack-evaluation-framework` | none | None | Keep. |
| 11 questions | `govstack-health-relationships` (question) | One overlap: the health-standards division | Merge or cross-link the health question; keep the other ten. |
| 2 disagreements | none | None | Keep. |

### 6.2 Proposed typed relations for the post-merge pass

These use the ADR 0020 vocabulary. Record-to-record editorial links are `proposed` and
`drafted_by: model`; upstream links that a source documents are `documented` and name a claim
whose evidence supports them. The targets exist on `origin/main`, so the relations can only be
added after the merge.

| Holder | Type | Target | Status | Claim or note |
|---|---|---|---|---|
| `govstack-overview` | `overlaps` | `govstack` | proposed | Two overviews; reconcile. |
| `govstack-standards-governance` | `overlaps` | `govstack-specification-governance` | proposed | Two governance records; merge. |
| `govstack-specification-framework` | `complements` | `govstack-specification-governance` | proposed | Adds the requirement model. |
| `govstack-dpi-architecture` | `complements` | `govstack-building-blocks` | proposed | Architecture versus the block map. |
| `govstack-compliance-evaluation` | `complements` | `govstack-building-blocks` | proposed | Adds the two-model conflict. |
| `govstack-marketplace` | `complements` | `govstack-building-blocks` | proposed | Adds the service ladder and listing limits. |
| `govstack-health-infrastructure` | `complements` | `govstack-health-relationships` | proposed | DPI-H detail versus preliminary health links. |
| `govstack-health-infrastructure` | `complements` | `https://hl7.org/fhir/R4/` | documented | Claim `fhir-recommended`; FHIR covers exchange. |
| `govstack-health-infrastructure` | `complements` | `https://specifications.openehr.org/` | documented | Claim `clinical-standards`; openEHR covers clinical content. |
| `govstack-health-standards-division-question` | `overlaps` | `govstack-health-relationships` | proposed | Merge or cross-link the two inquiries. |
| `govstack-institutional-readiness` | `complements` | `alvin-marcelo-capacity-building` | proposed | Capacity as a sustained practice. |
| `govstack-institutional-readiness` | `complements` | `gdhf-2026-pacific-digital-health-academy` | proposed | Regional capacity-building example. |
| `govstack-open-source-stewardship` | `complements` | `govstack-ai-skills` | proposed | Both assess unlicensed upstream material. |
| `govstack-open-source-stewardship` | `complements` | `dpg-maturity-assessment` | proposed | Community maturity versus DPG recognition. |
| `govstack-dpg-readiness-transfer-question` | `complements` | `dpg-maturity-assessment` | proposed | Indicator transfer. |
| `govstack-dpg-readiness-transfer-question` | `complements` | `dpg-registry-health` | proposed | Registry as an evidence source. |
| `govstack-evaluation-framework` | `complements` | `dpg-maturity-assessment` | proposed | Product maturity is one dimension. |

## 7. Conflicting or inconsistent documentation

1. **Compliance model.** Level 1/2 thresholds versus the 100% REQUIRED baseline; the catalogue
   still shows Levels 1/2. Recorded in `govstack-compliance-model-disagreement`.
2. **Accessibility.** 1.0.0 had no accessibility requirement; 2.x has WCAG 2.1 AA as
   RECOMMENDED; the playbook says documents must meet WCAG 2.2 AA; procurement asks for
   accessibility evidence. Recorded in `govstack-accessibility-requirement-disagreement`.
3. **Architecture version.** The page displays 2.2.0 while the version-history table ends at
   2.1.0 (2026-03-13). The 2.2.0 date and changes are missing.
4. **Requirement identifier notation.** The published 5.2/5.3 pages use dash-form identifiers
   (`govstack-bb-wallet-fr#req-7`); the draft framework chapter uses a colon form
   (`govstack:spec:bb:example#req-7`). Neither page says which is canonical.
5. **Marketplace naming.** The FAQ refers to a "Catalog of Digital Solutions"; the offerings
   page presents GovMarket. The relationship between that catalogue, the DIAL Catalogue and
   GovMarket is not explained.
6. **Framework authority.** The 5.x documentation reads as normative, but the framework
   repository is metadata version 1.0-draft with no release date, its requirements chapter is
   draft, and its status model is a proposed ADR.
7. **"Reference" versus "mandatory".** The procurement page says GovSpecs are a reference to
   adapt rather than a standard; the architecture page says compliance is mandatory for projects
   applying GovStack principles. These can be reconciled by distinguishing the whole GovSpecs
   corpus from the architecture specification, but the pages do not do so explicitly.

The upstream GovStack records corroborate and extend this list. `govstack-building-blocks`
finds seven building blocks whose "latest" version labels disagree between the transition
metadata and the published version-history pages. `govstack-specification-governance` finds the
registry's decision folders empty and GovStack's own files disagreeing on the registry name, the
process repository's name and ARCH-ADR-7's status. Those are upstream findings, not duplicates of
this branch's 2.2.0/2.1.0 and ADR findings; the post-merge pass should link them and keep each
source's position.

These are recorded as disagreements or as explicit tensions in the relevant records. No
conflict was silently resolved.

## 8. Claims that need a person to check

- The scope and release note of architecture 2.2.0, and which release train label (26Q1.3)
  corresponds to which specification versions.
- Which compliance model applies to which building-block specification version, and whether any
  GovMarket listing has migrated to the 100% rule.
- Whether any listing is adapter-based and whether the report discloses it.
- Whether ARCH-ADR-5 has been decided since 2026-12-04, and the current status of the framework.
- Whether the WCAG requirement will become REQUIRED or move to WCAG 2.2, and whether any
  building-block specification already adds a stricter accessibility requirement.
- Whether a machine-readable requirement registry or identifier resolver exists.
- Whether any government implementation has integrated GovStack horizontal services with DPI-H.
- Whether a final WHO/ITU DPI-H version exists and whether it maps its components to GovStack.
- Whether the service-company experience ladder is current, and whether it has a quality rubric
  beyond time and a reference.
- The legal reading of the licensing split: specifications Apache-2.0, framework repository with
  no detected licence, website "all rights reserved".
- The provenance of the four-level compliance thresholds and the 100% rule: which one GovStack
  considers current.

## 9. Sources that could not be read or fully verified

- `sandbox.govstack.global` and `simulation.govstack.global` are single-page applications. Their
  shells were fetched but the applications were not executed; no claim is made about their
  internal scenarios or logic.
- The DPG self-assessment questions are behind a product-owner login. Only the landing page and
  the seven pillar names were read.
- The GovStack testing report list rendered no rows on the static fetch, and individual reports
  were not opened. The columns and the self-assessment description were read, not a completed
  report.
- The full GovSpecs 2.0 strategy PDF, the UX Switching and Handover Guide, the Security Guide,
  PAERA, individual building-block specifications, and the country adoption reports were not
  read.
- No government official, supplier or maintainer was interviewed. No request for information
  was issued.
- `https://testing.govstack.global/` returned a 308 to a Python client; following it with curl
  reached `/en/requirements`. This is a redirect, not a content gap.
- No link checker was run across all new URLs; each cited URL was fetched at least once during
  the research, except the pages listed above. The Markdown variant of the Service Patterns page
  returned Page Not Found; the HTML page (version 0.3) was read instead.

## 10. Validation and test results

| Check | Result |
|---|---|
| `python3 -m unittest discover -s tests -b` (this branch) | **404 tests, OK** |
| Latest upstream code (`origin/main`, isolated worktree) | **99 records, 438 tests OK, 0 validation errors, 1 terminology warning** |
| `python3 scripts/oln.py validate` | **1 error, 0 warnings**. The error is `knowledge/dpg-registry-health-lesson.json: references unknown record 'dpg-registry-health'`. The lesson is untracked on this branch but committed on `origin/main` (`da80f34`); `dpg-registry-health` exists there and is missing here because the branch is 67 commits behind. It is not a GovStack record. |
| Scoped validation of the 25 new records | **0 errors, 0 warnings**; 78 claims, 78 evidence items, 149 source references; all `related` targets exist. |
| `python3 scripts/oln.py build` | Wrote `site/`; 62 public records; no GovStack record is public. |
| `python3 scripts/oln.py preview` | Wrote `preview/`; 96 records, including all 25 pending records; 15 records in `digital-public-infrastructure`, 19 in `evaluation`. |
| `python3 scripts/oln.py doctor` | 96 records (62 approved, 34 pending); 3 staged updates; 1 validation error (the branch-gap file above). |
| Public MCP `search_records("GovStack")` | `[]`; `get_record("govstack-overview")` returns "no approved public record"; `list_topics` has 18 topics, without the two new ones. Pending records stay invisible. |
| Isolated approval test | A throwaway copy in `/tmp` (not this repository) approved the 25 records, built, and exercised search and graph paths. Search for `GovStack` returned 8 GovStack records at limit 8; `digital-public-goods` surfaced 4; `sustainability` surfaced 8. `find_paths` found one-hop paths from `procurement-ditap` to `govstack-procurement`, `health-interoperability` to `govstack-health-infrastructure`, and `wsg` to `govstack-evaluation-framework`. That copy was deleted; no real approval occurred. |

## 11. Discovery demonstration

The table maps the brief's audience questions to the records and to a query or graph path that
finds them once approved.

| Question | Where it is answered | Discovery route |
|---|---|---|
| How does GovStack support public procurement? | `govstack-procurement` | query `procurement`; topic `procurement` |
| How does GovStack relate to DITAP? | `govstack-procurement` + `procurement-ditap` | query `DITAP`; one-hop `related` path |
| What distinguishes GovStack compliance from DPG recognition? | `govstack-open-source-stewardship`, `govstack-compliance-evaluation` | query `Digital Public Goods`; topic `digital-public-goods` |
| How can governments evaluate open source suppliers? | `govstack-upstream-contribution-question`, `govstack-marketplace` | query `supplier` or `upstream`; path to `gov-oss-governance-funding` |
| Which evaluation frameworks assess software rather than institutions? | `govstack-evaluation-framework` | query `evaluation`; topic `evaluation` |
| What evidence supports interoperability claims? | `govstack-interchangeability-question`, `govstack-sandbox-simulation` | query `interoperability`; path to `health-interoperability` |
| How does GovStack relate to WHO DPI-H, FHIR and openEHR? | `govstack-health-infrastructure`, `govstack-health-standards-division-question` | query `openEHR`; topic `health` |
| Where are the accessibility and sustainability gaps? | `govstack-accessibility-requirement-disagreement`, `govstack-accessibility-sustainability-question` | query `sustainability`; `disagreements.html` |
| Which frameworks address long-term upstream maintenance? | `govstack-open-source-stewardship`, `govstack-total-cost-question` | query `maintenance`; path to `wsg` and `gov-oss-governance-funding` |
| Where do authoritative sources disagree? | the two disagreement records | `disagreements.html`; query `disagreement` |
| Which procurement practices could strengthen the commons? | `govstack-procurement`, `govstack-open-source-stewardship` | query `commons`; topic `procurement` |
| What evaluation mechanisms are missing? | `govstack-evaluation-framework` + the 11 questions | topic `evaluation`; `questions` |

The two new topics improve navigation for broad queries; the `related` graph improves precision
for specific ones. Neither is a substitute for reading the record's `verification_note` and
`limitations`.

## 12. Plan review and next steps

### 12.1 Workstream status

| Workstream | State | Next action | Blocked by |
|---|---|---|---|
| Reconcile with `origin/main` | Not started; **67 commits behind** | Owner decides commit/stash, then merge or rebase; keep the two new topics; run tests and validate | Owner decision; uncommitted work on both sides |
| Reconcile overlapping records | Not started | Apply the matrix in 6.1: merge or retire the duplicate overview/governance records before adding links | Merge |
| Add typed relations | Not started | Apply the proposed relations in 6.2 using ADR 0020 `relations`, not untyped `related` | Merge; record reconciliation |
| Post-merge link pass | Pending | Link to the upstream DPI-H, DPG and health-standards records; compare duplicate source positions | Merge; reconciliation |
| Human review of the 25 records | Not started | Read sources, check claims, licence and sharing, set `verification`, approve or reject | Reviewer time |
| Compliance-model conflict | Recorded, unresolved | Ask GovStack which model governs which specification version and whether listings migrated | GovStack response |
| Accessibility conflict | Recorded, unresolved | Ask GovStack whether WCAG becomes REQUIRED or moves to 2.2; search building-block specs for stricter clauses | GovStack response; spec reading |
| Primary implementation evidence | Not started | Obtain a full report, an SRS, a switch between implementations, a DPI-H implementation | Supplier or government cooperation |
| Publication and maintenance | Not started | Approve, rebuild, refresh `docs/STATUS.md`, track new sources, run `check-links` | Human review |

### 12.2 Sequenced plan

**Phase 0 — Reconcile the branch (critical path).** The working tree has uncommitted work on
both sides. Commit or stash the GovStack cluster on the feature branch, merge or rebase
`origin/main`, resolve `config/topics.json` (no upstream conflict expected), then run
`python3 scripts/oln.py validate` and the full test suite. This should remove the orphan
`dpg-registry-health` error and bring 67 commits of health, DPG and typed-relation work into the
tree. The latest upstream code is healthy in isolation (99 records, 438 tests, 0 validation
errors); this branch is still on the older code (96 records, 404 tests, 1 error). Do not merge
automatically: the owner should choose the commit/rebase strategy.

**Phase 1 — Reconcile overlapping records.** The upstream branch already has `govstack`,
`govstack-specification-governance`, `govstack-building-blocks`, `govstack-health-relationships`,
`govstack-ai-skills` and `govstack-mcp-server-test`. Apply the matrix in 6.1 before adding links.
The decisions are: which of `govstack-overview` and `govstack-standards-governance` to merge or
retire; whether the health question overlaps `govstack-health-relationships`; and which unique
material moves where. Do not publish two overviews or two governance records.

**Phase 2 — Add typed relations.** Apply the proposed relations in 6.2 with the ADR 0020
`relations` field. Use `proposed` and `drafted_by: model` for editorial record-to-record links;
use `documented` only where a claim in the same record has supporting evidence (for example the
FHIR and openEHR complements in `govstack-health-infrastructure`). Add the upstream version,
the observation date and a note. Do not convert every `related` edge: `related` remains the
untyped "belongs together" link, and `relationship` remains the whole-record disagreement
field.

**Phase 3 — Post-merge link and dedupe pass.** Add the links that were impossible on this
branch:

- `govstack-health-infrastructure` to `who-dpi-h-reference-architecture`,
  `dpg-maturity-assessment`, `dpg-registry-health`, `fhir-openehr-shared-vocabulary`,
  `health-standards-map` and `gdhf-2026-ohs-foundation-session`.
- `govstack-health-standards-division-question` to `fhir-openehr-shared-vocabulary` and
  `health-standards-map`, which already analyse the FHIR/openEHR division and the shared
  vocabulary problem.
- `govstack-dpg-readiness-transfer-question` and `govstack-open-source-stewardship` to
  `dpg-maturity-assessment` and `dpg-registry-health`; the DPG registry lesson is a direct
  example of why a registry filter is not a count.
- `govstack-institutional-readiness` to `alvin-marcelo-capacity-building` and
  `gdhf-2026-pacific-digital-health-academy`.
- `govstack-evaluation-framework` to `dpg-maturity-assessment`.

Two of those targets (`gdhf-2026-pacific-digital-health-academy` and
`alvin-marcelo-capacity-building`) are pending on main; links to them will not appear in the
public graph until they are approved. Compare source positions rather than duplicating them:
main's DPI-H, DPG maturity and DPG registry records, plus the existing DPG material, already
hold readings of those sources. Where the new records add a different reading, keep the
positions separate and say how they differ. Stage updates for approved records; edit pending
records directly.

**Phase 4 — Human review and conflict resolution.** Review the 25 records against the sources,
check the licence split (specifications Apache-2.0, framework repository with no detected
licence, website all rights reserved), and decide whether the two disagreements should stay
open, converge, or become accepted divergence. Use `verification` and `verification_note`
honestly; do not mark a record verified because it was approved. If publishing before full
review, use `--needs-review` rather than claiming a full review.

**Phase 5 — Primary evidence.** The analysis is strongest where it reads primary documentation
and weakest where it infers practice. One full compliance report, one published SRS, one
government switch between implementations, one DPI-H implementation and one Enable Package
follow-up would test the central claims. Prefer these to more desk research.

**Phase 6 — Publication and maintenance.** Approve the records that pass review, rebuild the
site, refresh `docs/STATUS.md`, add the GovStack/WHO/DPG URLs to source tracking (four GovStack
repositories are already tracked upstream), and run `check-links`.

### 12.3 Decisions needed

1. **Merge strategy.** Commit the cluster first, then merge or rebase? Who resolves conflicts?
2. **Which overlapping records to merge or retire.** `govstack-overview` / `govstack` and
   `govstack-standards-governance` / `govstack-specification-governance` are the two urgent
   pairs; the health question is the third.
3. **Which relations are documented.** The FHIR and openEHR complements have claims and
   evidence; most record-to-record links should be `proposed`, not `documented`.
4. **Scope of the post-merge link pass.** Are the eight upstream records in 6.1 in scope, or only
   the health/DPG ones?
5. **Record granularity.** Keep the lifecycle and eight-dimension framework as single records, or
   split them once tested?
6. **Disagreement handling.** Keep both disagreements open until GovStack answers, or record
   accepted divergence with the current evidence?

### 12.4 Critical path

`reconcile main` → `reconcile overlapping records` → `typed relations` → `human review` →
`resolve conflicts` → `publish`.

Primary evidence can run in parallel with human review; it does not block publication of what is
already sourced, but it should block any claim that the framework has been validated in practice.

Do not treat the eleven-stage lifecycle or the eight-dimension framework as findings. They are
OLN interpretations, labelled as such, and need testing against real cases.

## 13. AI assistance

Every new record carries `assisted_by` naming DeepSeek Harness, model `deepseek-flash`, and the
role: read the cited public sources, drafted the record, did not verify or approve it. All 25
records are `review_status: pending` and `verification: unverified`. The evidence items are
`review_status: pending`. No approval, publication, verification or merge occurred in this
repository. The isolated test in section 10 used `approve` only in a throwaway copy, under the
name "Test Reviewer", and that copy was deleted; it is not a review of this content.
