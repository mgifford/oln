# GovStack integration: implementation report

Date: 2026-12-04. Branch: `govstack-integration`, one commit on top of `origin/main`
(`cd3104f`). Status: **rebased; nothing pushed, approved or published.** The 25 new records
remain pending; three staged updates are from this change and three are upstream; 22 typed
relations have been added.

## 1. What was done

- Read the OLN charter, principles, workflow, governance, record schema and graph/validation
  code, then reviewed the newer upstream code before rebasing.
- Fetched and read the GovStack website, specification documentation, framework repository and
  decision records, testing and marketplace pages, implementation playbook, WHO/ITU DPI-H
  draft, DPG Standard and maturity material, and the W3C accessibility and sustainability
  standards.
- Created 25 records: 12 substantive resources, 11 research questions, 2 disagreements.
- Staged three updates to approved records and added two topics.
- Rebased onto `origin/main`, resolved the `config/topics.json` conflict in favour of the
  upstream `gender` topic plus the two new topics, and reconciled the overlapping records.

### 1.1 Rebase and upstream reconciliation

| Item | State |
|---|---|
| Branch | `govstack-integration`, one commit on `origin/main` (`cd3104f`); upstream is an ancestor |
| Records | 124 (85 approved, 39 pending); the 25 new records are pending |
| Tests | 438 pass |
| Validation | 0 errors, 1 pre-existing terminology warning in `gdhf-2026-ai-commons-day-two` |
| Staged updates | 6 total: 3 from this change, 3 upstream |
| Topics | `digital-public-infrastructure` and `evaluation` added; upstream `gender` preserved |
| Typed relations | 22 added: 2 documented (FHIR and openEHR complements), 20 proposed |
| Upstream records | Not edited, not deleted |
| Push / approval | None |

The `config/topics.json` conflict was the only rebase conflict. It happened because the
upstream branch added a `gender` topic after this cluster was drafted. The resolution keeps
`gender` and adds the two new topics; no upstream topic was removed.

The two records that duplicated upstream were narrowed rather than deleted:

- `govstack-overview` became **`govstack-lifecycle`**, limited to the eleven-stage lifecycle and
  the feedback analysis. The upstream `govstack` record remains the entry point.
- `govstack-standards-governance` became **`govstack-working-groups`**, limited to the working
  groups, participation roles and decision records. The upstream
  `govstack-specification-governance` remains the authority record.

No upstream record was edited or deleted, and no upstream commit was rewritten. The rebase
replayed one local commit on top of `origin/main`; every pushed commit remains in history.

### 1.2 What the upstream code added

The upstream branch moved from `08c7682` to `cd3104f` while this cluster was being drafted:

- **Typed relations (ADR 0020).** A record may carry `relations`: eleven types, status
  `documented`/`proposed`/`hypothesis`, optional subject, version, observation date,
  `drafted_by` and note. A documented relation must name a claim whose evidence supports it.
- **Inventories and MCP probes (ADR 0021).** `repo-inventory` writes
  `reports/repositories/govstack.json` (81 repositories, licences, filing kind, activity band);
  `mcp-probe` writes `reports/mcp/specs.govstack.global.json`. Both run on demand.
- **The GovStack mapping (commit `9616e76`).** Six pending records (`govstack`,
  `govstack-specification-governance`, `govstack-building-blocks`,
  `govstack-health-relationships`, `govstack-ai-skills`, `govstack-mcp-server-test`), the
  upstream lesson, the backlog and lessons audit notes, four tracked GovStack repositories, and
  `docs/data/health-dpgs-2026-12-03.csv`.
- **`needs_review`.** `approve --needs-review` publishes before full review and labels the
  record; approving again clears it. None of the 25 new records uses it.

## 2. Records created

### Substantive records (12)

| Record | Type | What it establishes |
|---|---|---|
| `govstack-lifecycle` | resource | An OLN eleven-stage lifecycle and the feedback analysis; companion to the upstream `govstack` entry point, not a second overview. |
| `govstack-working-groups` | resource | Working groups, participation roles, ADR-5/ADR-7, the 1.0/2.0/2.1 history and the 2.2.0 gap; companion to the upstream authority record. |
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

Three updates from this change are staged in `knowledge/updates/` (three more are upstream), all `pending`:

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

The 25 records add **174 `related` entries to 48 unique targets** and **22 typed `relations`**
to upstream records: 23 existing OLN records and all 25 new records are connected. The main
substantive links:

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

### 6.1 Reconciliation outcome

The upstream branch already had six GovStack records. Two of the new records duplicated them
and were narrowed; the rest are kept and linked. No upstream record was edited or deleted.

| New record | Closest upstream record | Outcome |
|---|---|---|
| `govstack-lifecycle` | `govstack` (project) | Renamed from `govstack-overview` and narrowed to the lifecycle and feedback analysis. Upstream `govstack` remains the entry point. Two proposed relations. |
| `govstack-working-groups` | `govstack-specification-governance` | Renamed from `govstack-standards-governance` and narrowed to working groups, roles and decision records. Upstream governance remains the authority record. One proposed relation. |
| `govstack-specification-framework` | `govstack-specification-governance`, `govstack-building-blocks` | Kept. Requirement model and the FHIR/openEHR/WCAG/ACT/OpenACR comparison are unique. Two proposed relations. |
| `govstack-dpi-architecture` | `govstack-building-blocks` | Kept. Principles, interoperability layers and DPI scope limits are unique. One proposed relation. |
| `govstack-procurement` | none | Kept; no upstream equivalent. |
| `govstack-compliance-evaluation` | `govstack`, `govstack-building-blocks` | Kept. The two-model conflict and procurement checklist are unique. One proposed relation. |
| `govstack-sandbox-simulation` | `govstack` (sandbox mention) | Kept. The reproducibility analysis is unique. |
| `govstack-institutional-readiness` | `alvin-marcelo-capacity-building`, `gdhf-2026-pacific-digital-health-academy` | Kept. Two proposed relations. |
| `govstack-marketplace` | `govstack-building-blocks` | Kept. The service-company ladder is unique. One proposed relation. |
| `govstack-open-source-stewardship` | `govstack-ai-skills`, `govstack` (repository licences) | Kept. The supplier evidence set is unique. Two proposed relations. |
| `govstack-health-infrastructure` | `govstack-health-relationships` | Kept as the DPI-H resource; four relations, two of them documented. |
| `govstack-evaluation-framework` | none | Kept; no upstream equivalent. One proposed relation to the DPG maturity record. |
| 11 questions | `govstack-health-relationships` (question) | Kept. The health-standards question has three relations; whether to merge it with the upstream question remains a review decision. |
| 2 disagreements | none | Kept. |

### 6.2 Typed relations added

Twenty-two relations were added under ADR 0020. Record-to-record editorial links are
`proposed`, `drafted_by: model`, observed 2026-12-04. The FHIR and openEHR links are
`documented` and name claims whose evidence has stance `supports`.

| Holder | Relations |
|---|---|
| `govstack-lifecycle` | `complements` → `govstack`, `govstack-specification-governance` (proposed) |
| `govstack-working-groups` | `complements` → `govstack-specification-governance` (proposed) |
| `govstack-specification-framework` | `complements` → `govstack-specification-governance`, `govstack-building-blocks` (proposed) |
| `govstack-dpi-architecture` | `complements` → `govstack-building-blocks` (proposed) |
| `govstack-compliance-evaluation` | `complements` → `govstack-building-blocks` (proposed) |
| `govstack-marketplace` | `complements` → `govstack-building-blocks` (proposed) |
| `govstack-health-infrastructure` | `complements` → `govstack-health-relationships`, `who-dpi-h-reference-architecture` (proposed); `complements` → FHIR R4 and openEHR specifications (documented, claims `fhir-recommended` and `clinical-standards`) |
| `govstack-health-standards-division-question` | `overlaps` → `govstack-health-relationships`; `complements` → `health-standards-map`, `fhir-openehr-shared-vocabulary` (proposed) |
| `govstack-institutional-readiness` | `complements` → `alvin-marcelo-capacity-building`, `gdhf-2026-pacific-digital-health-academy` (proposed) |
| `govstack-open-source-stewardship` | `complements` → `govstack-ai-skills`, `dpg-maturity-assessment` (proposed) |
| `govstack-dpg-readiness-transfer-question` | `complements` → `dpg-maturity-assessment`, `dpg-registry-health` (proposed) |
| `govstack-evaluation-framework` | `complements` → `dpg-maturity-assessment` (proposed) |

`related` remains the untyped "belongs together" link, and `relationship` remains the
whole-record disagreement field. The two disagreement records keep `normative-disagreement`.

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
| `python3 -m unittest discover -s tests -b` | **438 tests, OK** |
| `python3 scripts/oln.py validate` | **0 errors, 1 warning** across 124 records. The warning is a pre-existing terminology warning in `gdhf-2026-ai-commons-day-two` (`indian`), unrelated to this change. |
| Scoped validation of the 25 new records | **0 errors, 0 warnings**; 78 claims, 78 evidence items, 149 source references, 22 typed relations (2 documented). |
| `python3 scripts/oln.py build` | Wrote `site/`; 85 public records; no GovStack record is approved yet. |
| `python3 scripts/oln.py preview` | Wrote `preview/`; 124 records, including all 25 new records; 15 records in `digital-public-infrastructure`, 19 in `evaluation`, 3 in `gender`. |
| `python3 scripts/oln.py doctor` | 124 records (85 approved, 39 pending); 6 staged updates (3 from this change, 3 upstream); 0 errors. |
| Public MCP `search_records("GovStack")` | `[]`; `get_record("govstack-lifecycle")` returns "no approved public record"; `list_topics` has 18 topics, without the two new ones. Pending records stay invisible. |
| Git | One local commit on `origin/main` (`cd3104f`); upstream is an ancestor; **not pushed**. |

The earlier branch-gap error (`dpg-registry-health-lesson` referencing a missing record) is gone
because the rebase brought `dpg-registry-health` into the tree.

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

## 12. Plan after the rebase

### 12.1 Status

| Workstream | State |
|---|---|
| Rebase onto `origin/main` | **Done.** One local commit on top of `cd3104f`; upstream is an ancestor; no pushed commit rewritten. |
| Resolve the topics conflict | **Done.** Kept upstream `gender`; added `digital-public-infrastructure` and `evaluation`. |
| Reconcile overlapping records | **Done.** `govstack-overview` → `govstack-lifecycle`; `govstack-standards-governance` → `govstack-working-groups`; both narrowed. No upstream record edited or deleted. |
| Add typed relations | **Done.** 22 relations: 2 documented (FHIR, openEHR), 20 proposed. |
| Human review of the 25 records | **Pending.** None approved; all `verification: unverified`. |
| Compliance-model conflict | **Open.** Recorded in `govstack-compliance-model-disagreement`. |
| Accessibility conflict | **Open.** Recorded in `govstack-accessibility-requirement-disagreement`. |
| Primary implementation evidence | **Pending.** No full report, SRS, switch or DPI-H implementation obtained. |
| Push / publication | **Not done.** The branch is local; nothing was pushed or deployed. |

### 12.2 Remaining plan

**Phase 1 — Human review.** Read the 25 new records and the six upstream GovStack records
together. Decide which pending records to approve, whether the two narrowed companions should
stay separate or be folded into the upstream records, and whether the health question should
merge with `govstack-health-relationships`. Check sources, licences and sharing; set
`verification` and `verification_note` honestly. Use `--needs-review` only if publishing before
full review.

**Phase 2 — Resolve the conflicts.** Ask GovStack which compliance model governs which
specification version, whether the catalogue migrated, and whether WCAG becomes REQUIRED or
moves to 2.2. Keep both disagreements open until there is an answer or record an accepted
divergence with the evidence.

**Phase 3 — Primary evidence.** Obtain one full compliance report, one published SRS, one
government switch between implementations, one DPI-H implementation and one Enable Package
follow-up. These test the claims that desk research cannot.

**Phase 4 — Publication and maintenance.** Approve the records that pass review, rebuild the
site, refresh `docs/STATUS.md`, add the remaining GovStack/WHO/DPG URLs to source tracking and
run `check-links`. Four GovStack repositories are already tracked upstream.

### 12.3 Decisions needed

1. **Which pending records to approve.** The 25 new records and the six upstream GovStack
   records overlap in places; approve a coherent set, not both versions of the same idea.
2. **Companion records.** Keep `govstack-lifecycle` and `govstack-working-groups` as narrowed
   companions, or fold them into `govstack` and `govstack-specification-governance`.
3. **Documented relations.** Review the two documented FHIR/openEHR relations; the other 20 are
   proposals and should be labelled as such.
4. **Health question.** Merge `govstack-health-standards-division-question` with
   `govstack-health-relationships`, or keep both with an `overlaps` relation.
5. **Disagreement handling.** Keep both disagreements open until GovStack answers, or record an
   accepted divergence.

### 12.4 Critical path

`human review` → `resolve conflicts` → `publish`. Primary evidence can run in parallel; it
should block any claim that the framework has been validated in practice.

Do not treat the eleven-stage lifecycle or the eight-dimension framework as findings. They are
OLN interpretations, labelled as such, and need testing against real cases.

## 13. AI assistance

Every new record carries `assisted_by` naming DeepSeek Harness, model `deepseek-flash`, and the
role: read the cited public sources, drafted the record, did not verify or approve it. All 25
records are `review_status: pending` and `verification: unverified`. The evidence items are
`review_status: pending`. No approval, publication, verification or merge occurred in this
repository. The isolated test in section 10 used `approve` only in a throwaway copy, under the
name "Test Reviewer", and that copy was deleted; it is not a review of this content.
