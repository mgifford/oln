# OLN implementation audit, November 2026

Assessed commit: `c0fcacf550963b71b064ffa7a2c245728276c991` on `main`,
2026-11-29 19:34 +0700 ("Stage reviewable updates to published records").

This is an assessment and planning document. No feature work was performed, nothing was
committed or pushed, and no external repository or permission was touched.

Labels used throughout: **[verified]** measured or read in the checkout; **[documented]**
stated in a project document; **[inferred]** a judgement from evidence that was not directly
measured.

---

## 1. Executive assessment

**What OLN currently is.** A single-node, static, review-gated knowledge publication system
with unusually careful provenance handling and a working source-monitoring loop. It holds 34
approved records with 213 distinct sources, publishes them as a dependency-free static site
through GitHub Actions, and has been used for real material: two imported compilations, an
EHRcon26 conference round-up, and a source registry with 17 monitored entries. **[verified]**

**What it does well.**

- **The review boundary is real.** A published record cannot be silently changed: imports and
  drafts stage updates in `knowledge/updates/`, which no export reads; applying one re-checks
  a content hash and appends to review history. **[verified]** — 9 applied updates exist, each
  with its own history entry.
- **Provenance per source.** Every one of the 213 sources carries a position explaining what
  that source says, and 2 carry readable titles after this week's change. **[verified]**
- **Source monitoring without AI.** 17 sources resolve to commit SHAs, file-touch commits or
  ETags; detected and reviewed revisions are stored separately; a weekly job reports changes
  and closes the issue on recovery. **[verified]**
- **Accessibility and restraint in the artifact.** 0 axe violations on four pages, no external
  assets, 636 bytes of inline JavaScript, 450 bytes of CSS, 0.22 s build, 456 KB site.
  **[verified]**
- **Tests that assert boundaries, not just functions.** 140 tests, including private/pending
  exclusion, hostile input escaping, stale updates, blocked domains and contact details.
  **[verified]**

**Where it aligns with the mission.** Discovery, organisation, source comparison at record
level, selective promotion and public sharing are implemented and used. Private-to-public
reduction is genuine: a draft's body is never copied, only the fields a person writes.

**Where it diverges.**

1. **Publication is the only quality signal.** All 34 records are `approved`; 0 have evidence
   entries; the site shows "Status: approved" with no distinction between "a maintainer
   approved this text" and "this claim was verified". **This is the most serious
   misalignment**, because it invites readers to infer more certainty than exists.
   **[verified]**
2. **The learning cycle stops after sharing.** One research question, zero experiments, zero
   evidence records, one explicit relationship. Comparison, reflection, disagreement and
   practice evolution are vocabulary in a schema, not workflows. **[verified]**
3. **`capture` writes to the public repository by default.** The fastest command commits a
   pending record to a public repo. Flagged twice in earlier sessions and still open.
   **[verified]** — `core/cli.py`, `_new_record`.
4. **One audience.** `visibility` supports six values; every record is `public`, and no other
   value is exercised. Team and partner sharing do not exist. **[verified]**
5. **Federation is a manifest, not a capability.** 8 fields, 0 peers, no importer, no schema
   versioning beyond `1`. **[verified]**

**Most important limitation.** OLN can tell you where a claim came from and whether a person
approved it. It cannot tell you whether anyone tested it, who disagreed, or what changed its
mind.

**Recommended next milestone.** *Evidence and verification*, in one domain, end to end —
make the distinction between approved, supported and verified explicit in the record, the
page and the export, using the evidence slot that already exists. Detail in §20.

**Direct answer to the framing question.** OLN is, today, a well-engineered **curated
publication system** with the beginnings of a personal research notebook. It is not yet a
system that helps independent communities learn together: comparison, reflection, evidence
and federation are absent, and the only inter-node artifact is a static manifest. The
trajectory is defensible — the foundation is unusually solid — but the next step has to be
verification and learning, not more capture.

---

## 2. Validation report

### Commands executed

| Command | Result |
|---|---|
| `python3 -m unittest discover -s tests` | **140 tests, all passed, 0 skipped**, 6.67 s **[verified]** |
| `python3 scripts/oln.py validate` | 34 records checked, **0 errors, 0 warnings** **[verified]** |
| `python3 scripts/oln.py doctor` | 34 records, all approved; 0 staged updates; 0 peers **[verified]** |
| `python3 scripts/oln.py build` | success, **0.22 s** wall clock **[verified]** |
| `python3 scripts/oln.py review` | "Nothing is pending review" **[verified]** |
| `python3 scripts/oln.py changes --strict` | no tracked source changed since review, exit 0 **[verified]** |
| `python3 scripts/oln.py sources` | 17 configured, all `[reviewed]` **[verified]** |
| `python3 scripts/oln.py check-links --workers 12 --timeout 20` | 208 URLs in 31 records: 203 ok, 4 blocked, 1 unreachable, **0 broken**, 5 documented exceptions **[verified]** |
| axe-core 4.10.2 via Playwright on index, `/topics/health.html`, `/events/ehrcon26.html`, `/contribute.html` | **0 violations**; 41, 31, 31, 41 rules passing **[verified]** |
| JavaScript disabled, index | 34 `<article>` elements present; filter UI stays hidden **[verified]** |
| Skip link, four pages | focus lands on `<main>` **[verified]** |

### Measured baseline

| Metric | Value |
|---|---|
| Knowledge records | 34 (all approved) **[verified]** |
| Knowledge types | resource 20, practice 5, project 4, skill 3, question 1, lesson 1 **[verified]** |
| Source references / unique source URLs | 213 / 213 (no duplicate URL across records) **[verified]** |
| Sources with a readable title | 2 **[verified]** |
| Sources with a position | 213 **[verified]** |
| Evidence items | **0** **[verified]** |
| Records with evidence | 0 **[verified]** |
| Explicit relationships (`relationship`) | 1 (`contextual-difference`) **[verified]** |
| `related` links | 17, all resolving to existing records **[verified]** |
| Research questions / experiments / lessons | 1 / 0 / 1 **[verified]** |
| Media attachments | 0 **[verified]** |
| Review-history entries | 42, across 9 records with more than one **[verified]** |
| Applied staged updates | 9 (1 interoperability, 8 workflow-text corrections) **[verified]** |
| Records without `captured_at` | 14 **[verified]** |
| Records without sources | 3 **[verified]** |
| Configured sources / monitored / reviewed | 17 / 17 / 17 **[verified]** |
| Configured federation peers / functioning connections | 0 / 0 **[verified]** |
| Generated site | 23 files, 456 KB; index 82 KB, `resources.json` 70 KB **[verified]** |
| Inline JavaScript / CSS | 636 B / 450 B **[verified]** |
| External asset requests | 0 **[verified]** |
| Python source | 3,319 lines in `core/`, 1,784 in `tests/` **[verified]** |
| Runtime dependencies | Python standard library only; optional `curl` and `tesseract` **[verified]** |
| External services required | none; GitHub Actions for publication and two weekly checks **[verified]** |

### Documentation claims that do not match the code

| Document | Claim | Actual |
|---|---|---|
| `README.md` | command table is current | accurate this commit **[verified]** |
| `docs/PHASE-1.md` | "137 tests at the end of Phase 3 work" | 140 **[verified]** |
| `docs/ASSESSMENT.md` | describes the pre-Phase-1 state, 14 records, 2 tests | historical, not current; reads as a live assessment **[verified]** |
| `docs/PHASE-1.md` | lists `capture` default as an open decision | still true **[verified]** |
| `docs/WORKFLOW.md` | describes updates and titles | accurate **[verified]** |

No claim in this audit depends on a test that was not executed in this run.

---

## 3. Implementation alignment matrix

Maturity and alignment are deliberately separate. A capability can be implemented and
misaligned, or unimplemented and correctly deferred.

| Capability | Maturity | Alignment | Evidence | Limitation / action |
|---|---|---|---|---|
| Personal knowledge capture | Implemented and tested | Partially aligned | `capture`, `draft`, `question`, `lesson`, `experiment` in `core/cli.py`; `tests/test_cli.py`, `tests/test_notes.py` | `capture` commits to a public repo by default; no mobile path |
| Link management | Implemented and tested | Aligned | URL identity, per-source positions, `check-links` | No source object; identity is the URL string |
| Knowledge classification | Implemented and tested | Aligned | type, topics registry, event registry; topic/event pages | Topic vocabulary is free text with a soft warning |
| Local private notes | Implemented and tested | Aligned | `local/drafts/` gitignored; `tests/test_notes.py` | No encryption; local only by convention |
| Selective promotion | Implemented and tested | Aligned | `promote` requires `public_summary`, copies only `## Public notes` | Not yet exercised with a real draft (only tests and two Flickr drafts) |
| Public knowledge reduction | Implemented and tested | Aligned | export allowlist in `core/model.py`; staged updates | Reduction is field-level, not audience-level |
| Multiple sharing destinations | Configuration or schema only | Premature implementation | `visibility` enum with six values; all records `public` | Either implement team/partner scopes or reduce the enum |
| Conference capture | Demonstrated through real use | Aligned | 10 records event-tagged `ehrcon26`; event page with nominated summary | Photo/OCR path unproven beyond two images |
| Compilation import | Demonstrated through real use | Aligned | 2 compilations, 213 sources; `tests/test_import.py`, `tests/test_updates.py` | Section mapping is lossy; shared annotations flagged, not resolved |
| Source identity | Prototype | Partially aligned | URL as identity; 213 refs = 213 unique URLs today | No normalisation; the same source in two records would become two objects |
| Source monitoring | Implemented and tested | Aligned | 17 entries, commit/file/ETag revisions; `tests/test_sources.py`; weekly workflow | Revisions, not semantic change; no diff; no propagation to records |
| Source revision tracking | Implemented and tested | Aligned | `reports/source-state.json`, detected vs reviewed | Only the latest revision is kept; no history of prior revisions |
| Claims | Not implemented | Insufficient evidence | `summary` is the de facto claim; no identity, no decomposition | Needed for disagreement, evidence and specificity |
| Annotations | Partially implemented | Partially aligned | One `position` per source; no separate annotator | Cannot hold two community readings of the same source |
| Knowledge relationships | Configuration or schema only | Partially aligned | `relationship` used once; `related` used twice | `related` format is validated, existence is not; no discovery UI |
| Disagreement | Not implemented | Insufficient evidence | One `contextual-difference` question; no disagreement type in use | Cannot be found without reading every record |
| Increasing specificity | Design documented | Partially aligned | Relationship vocabulary in schema and governance | No workflow that records what became more specific |
| Practice evolution | Not implemented | Deferred appropriately | 5 `practice` records; only record-level history | No versions of a practice or supersession path |
| Research questions | Partially implemented | Aligned | 1 `question` record; `next_steps` holds the open work | No question lifecycle (open → testing → answered) |
| Experiments | Not implemented | Insufficient evidence | `experiment` type exists; 0 records; no fixture fields | The type is a label, not a workflow |
| Evidence | Configuration or schema only | **Misaligned** | `evidence` array on all 34 records, 0 entries; exporter requires public+approved | Approval is presented as the only quality signal |
| Human expertise | Not implemented | Deferred appropriately | No contributor, role or expertise model | Needed before team deployment |
| Lived experience | Not implemented | Deferred appropriately | No evidence type, consent or attribution fields | Governance describes the requirement; the model cannot hold it |
| AI enrichment | Not implemented | Appropriately deferred | `ai.provider: none`; no provider code | Correct to defer until evidence exists |
| Weekly reflection | Not implemented | Partially aligned | `reflect` prints an inventory; no scheduled workflow | Converts activity to a list, not to learning |
| Team collaboration | Not implemented | Deferred appropriately | Single maintainer, no roles or review assignment | Blocks the CivicActions context |
| Federation manifests | Prototype | Partially aligned | `site/federation.json`, 8 fields | No schema version negotiation, licensing, contacts or feeds |
| Federation imports | Not implemented | Deferred appropriately | `config/network.json` peers `[]`; no importer | Smallest demo not attempted |
| GitLab interoperability | Not implemented | Design documented | Static build is portable; no CI or manifest support | Untested assumption |
| Public website | Demonstrated through real use | Aligned | live site, 34 records, 15 topic pages (plus index), 2 event pages (plus index) | Single language, single voice |
| MCP | Not implemented | Deferred appropriately | none | — |
| Slack integration | Not implemented | Deferred appropriately | none | — |
| Mobile capture | Not implemented | Deferred appropriately | CLI only; contribution form works in a phone browser | No share target or offline queue |
| Mastodon | Not implemented | Deferred appropriately | none | — |
| Template extraction | Not implemented | Deferred appropriately | `config/ownership.json`; two personal URLs in user-agent strings | Ready structurally, not procedurally |
| Software synchronisation | Not implemented | Deferred appropriately | none | — |
| Governance | Implemented | Partially aligned | `governance/GOVERNANCE.md`; review history | Rules are prose; only status transitions are enforced |
| Privacy | Implemented and tested | Partially aligned | allowlist export, gitignored drafts, contact and blocked-domain guards; `tests/test_build.py` | `capture` public default; no private multi-audience model |
| Accessibility | Demonstrated through automated checks | Partially aligned | axe 0 on 4 pages, no-JS content, skip link | No manual AT testing, no keyboard walk, no disabled participants |
| Sustainability | Implemented | Aligned | static, 636 B JS, 0 external assets, 0.22 s build | Two weekly network workflows; negligible |
| Reviewable updates | Implemented and tested, demonstrated | Aligned | `core/updates.py`; 9 applied updates; `tests/test_updates.py` | All-or-nothing; no source removal operation |
| Source titles | Implemented and tested, demonstrated | Aligned | schema, validator, importer, renderer, export; `health-interoperability` | Only 2 sources titled so far |
| Persistent exclusions | Implemented and tested, demonstrated | Aligned | `config/import-exclusions.json`, 8 entries; blocked-domain rules | Exclusion list is public config; fine, but grows silently |
| Draft drift detection | Implemented and tested | Useful emergent capability | `drift`; `tests/test_notes.py` | No UI; reports only |
| Flickr/OCR capture | Prototype | Useful emergent capability | `core/flickr.py`; 2 real photos; optional `tesseract` | No batch, no album listing, lossy |

---

## 4. Architecture assessment

**Shape.** A one-way pipeline with a human gate:

```
local/drafts (gitignored) ──promote──▶ knowledge/<id>.json ──approve──▶ site/ ──▶ Pages
imports (markdown) ──────────────▶ knowledge/ or knowledge/updates/
config/sources.json ──check-sources──▶ reports/source-state.json (never imported)
```

**Strengths.**

1. **One canonical representation per record**, rendered and exported from the same
   projection, so the site and the JSON cannot disagree.
2. **Explicit export allowlist** (`PUBLIC_FIELDS`), which is the right direction for safety.
3. **No runtime dependencies or services.** The build is deterministic and fast; the site
   loads nothing external.
4. **Human gate with history.** Approval and update application both append evidence of who
   decided what, when.
5. **Tests target boundaries** — private/pending exclusion, hostile input, stale updates —
   rather than only unit behaviour.

**Weaknesses.**

1. **The record is the only unit of knowledge.** Sources are embedded dictionaries, so there
   is no way to say two records discuss the same source, or that one claim disagrees with
   another. The 213-vs-213 uniqueness is a happy accident of current content, not a
   structural guarantee.
2. **Review status conflates publication and quality.** `approved` means "a person allowed
   this text to be published". The UI presents it next to the claim, and there is no evidence
   to qualify it.
3. **State files are overwritten.** `reports/source-state.json` keeps only the latest detected
   and reviewed revision, so "what did this source say last quarter" is unavailable.
4. **Personal identifiers in shared code.** Two user-agent strings hardcode
   `mgifford.github.io/oln` (`core/flickr.py`, `core/links.py`). Small, but it is exactly the
   kind of assumption template extraction is supposed to remove.
5. **Documentation is accumulating rather than consolidating.** Six docs plus three ADRs, one
   of which (`ASSESSMENT.md`) is a point-in-time snapshot that now misleads.

**Constraints that follow.**

- Static-only hosting means no server-side access control: multi-audience sharing needs
  separate repositories or encrypted artifacts, not a `visibility` field.
- Federation without a server needs file-based exchange with explicit schemas, provenance and
  revision identifiers.
- A single JSON record per knowledge item makes claim-level comparison awkward; either claims
  become objects inside a record, or the record becomes a claim.

---

## 5. Architectural drift report

### Beneficial evolution — retain

| Emerged feature | Why it is justified | Belongs in |
|---|---|---|
| Events and event summaries | Real use (EHRcon26); ties learning to context | Core |
| Staged updates (`core/updates.py`) | Fixes a publication-integrity flaw; proven with 9 real updates | Core |
| Compilation import with reconciliation | Real use (2 compilations, 213 sources) | Core |
| Persistent exclusions and blocked domains | Prevents a removed source returning | Core (config per node) |
| Source titles | Readability; real example applied | Core |
| Source monitoring | Weekly, deterministic, no AI | Core |
| Flickr/OCR | Personal capture convenience, clearly optional | Optional module |
| Draft drift detection | Keeps private and public copies honest | Core |

### Problematic divergence — act

| Drift | Why problematic | Recommendation |
|---|---|---|
| `capture` writes public by default | Privacy footgun at the moment of capture | Make `draft` the default; `--public` explicit |
| Editorial workflow text in `next_steps` | Published workflow state (fixed) | Keep the new `summary_status`; add a test that published fields carry no workflow text |
| Docs duplication and stale snapshots | Contradictory sources of truth | Consolidate into charter, principles, status; archive snapshots |
| Per-import JSON maps (`ids`, `topics`, `summaries`) | One-off interface, invisible to users | Fold into a single import manifest with a documented schema, or drop |
| `visibility` enum with unused values | Implies capability that does not exist | Reduce to public/private until scopes are implemented |

### Appropriately deferred — leave alone

AI enrichment, federation imports, MCP, Mastodon, Slack, mobile capture, template extraction,
software synchronisation. Each depends on a capability that does not exist yet (evidence,
multi-audience, schema versioning).

### Premature implementation — reconsider

`ai_processing` and `redistribution` fields (0 records use them), `relationship` vocabulary
(1 use), six-value `visibility` (1 use). They cost little, but they describe a system OLN is
not yet.

---

## 6. Is OLN becoming a learning system?

| Stage | Current state | Real example | Manual work | Automation | Missing | Evidence of usefulness |
|---|---|---|---|---|---|---|
| 1 Discover | Capture and import | 213 sources from 2 compilations | Deciding what to capture | None (monitoring only) | Feeds, peer discovery | Real material captured |
| 2 Organise | Type, topic, event, source positions | 13 topics, 2 events | Choosing topics, writing summaries | Validation, page generation | Taxonomy governance | Pages used and linked |
| 3 Compare | Multiple sources per record, one position each | HL7 FHIR vs SMART App Launch; disabled-controls question | Reading every source | None | Side-by-side comparison, claim-level view | The one relation that exists |
| 4 Reflect | `reflect` inventory | none | Everything | None | Prompts, cadence, private reflections | None |
| 5 Questions | `question` type | disabled-controls question | Writing the question | None | Lifecycle, ownership | One real question |
| 6 Experiments | Type exists | none | Everything | None | Fixtures, results, reproduction | None |
| 7 Evidence | Schema slot only | none | Everything | None | Evidence objects, verification states | None |
| 8 Practices | 5 `practice` records | Drupal accessibility | Manual edits | None | Evolution, supersession | Content exists, no lifecycle |
| 9 Share | Public site, topics, events | health, open-source, EHRcon26 | Review and approval | Build and deploy | Team/partner scopes | Live site in use |
| 10 Upstream | Nothing | `next_steps` occasionally mentions | Everything | None | Tracking, contribution records | None |

**Classification.** OLN is currently a **curated publication platform** with a **personal
research notebook** attached inside `local/`. It is not a continuous learning system: stages
4–7 and 10 have no implementation. It is not a federated system: stages 1 and 9 are
single-node.

---

## 7. Knowledge model assessment

**What the model holds well.** Identity (`id`), type, title, summary, notes, topics,
relationship vocabulary, next steps, language, licence, captured/updated dates, sources with
titles and positions, media with alt text, event, review status and history, related links.
Coverage is broad; 213 sources each carry a position, which is more than most systems manage.

**What it does not hold.**

| Missing concept | Consequence today | Evidence |
|---|---|---|
| Source object | The same source in two records becomes two unrelated entries; revision of "the source" is not tracked per record | 213 refs = 213 URLs, so the problem is latent |
| Claim | A record's summary is a paragraph, not a proposition; disagreement and evidence cannot attach | 0 evidence entries; 1 relationship |
| Evidence | Verification is invisible | 0 of 34 records have evidence |
| Verification state | `approved` is read as "verified" | Site shows "Status: approved" |
| Contributor / expertise | No professional or lived-experience attribution | No fields |
| Audience scope | Only public exists | `visibility` all public |
| Practice version | Edits overwrite; only record history remains | 5 practices, no versions |
| Question lifecycle | A question has no state beyond `pending/approved` | 1 question |

**Concrete problems found.**

1. **Misleading certainty** — the strongest finding. Every record presents as approved, with
   no evidence and no verification level.
2. **Claim/annotation conflation** — `summary` mixes the maintainer's claim with description;
   `position` is the only place a source's view can be stated, and only once.
3. **No integrity check on `related`** — format is validated, existence is not. Currently 17/17
   resolve, but nothing prevents a dangling link (`core/validate.py`).
4. **Lost provenance** — the registry tracks a repository's current revision, not the revision
   that was read when the record was written.
5. **Metadata gaps** — 14 records lack `captured_at`; 3 have no sources; 1 has a licence.

**Representative records reviewed.**

- `accessibility-md` — practice, 1 source, no evidence.
- `drupal-accessibility` — practice, 1 source, substantial summary.
- `health-digital-ehrs` — practice, **no sources**, 9 `related` links.
- `health-indigenous-data-governance` — 6 sources, governance narrative in notes.
- `gov-oss-procurement` — 25 titled-by-position sources, summary written for the import.
- `disabled-controls-question` — the only record with two competing source positions and an
  explicit `relationship`.

**Recommendation.** Do not normalise sources yet. Do not introduce a claim object yet. First
use the evidence slot that exists and add a verification state; that will show whether claims
need identity. Structural change before that evidence would be speculation.

---

## 8. Disagreement and changing understanding

The only worked example is `disabled-controls-question`: two sources, each with its own
position, and `relationship: contextual-difference`. It is genuinely useful — it shows the
form the system should support.

What is missing:

- **Discovery.** There is no page that lists disagreements; a reader must read every record.
  One relationship in 34 records is invisible.
- **Granularity.** The relationship attaches to the whole record, not to a claim. A record can
  only say "these documents differ", not "these two sentences differ".
- **Vocabulary in use.** The schema names 10 relationship values; 1 is used.
- **Supersession.** Nothing records that a practice replaced an earlier one.
- **Source-change linkage.** `affects` connects a monitored source to a record, but nothing
  says which claim would change if it did.

A changed source currently produces a review task naming a record. That is a real connection,
and it is the seed of the missing capability.

---

## 9. Evidence model

The `evidence` array exists on every record and requires `visibility: public` and
`review_status: approved` to be exported. It is empty everywhere. **[verified]**

The system therefore distinguishes **source availability** (link check), **source review**
(`review-source`), and **publication approval** (`approve`). It does **not** distinguish:

- claim verification,
- evidence quality,
- currency,
- independent reproduction,
- professional assessment,
- lived experience.

The interface implies more than the data supports: a reader sees "Status: approved" beside a
claim with no evidence, and nothing on the page says what that approval covered.

**Recommendation (the next milestone).** Use the existing slot: evidence entries with a type,
a note, a limitation, and a record-level verification state that is separate from
`review_status`. Render it and export it. Do not invent an evidence score.

---

## 10. Source monitoring

**What it does.** 17 entries: 5 repositories, 9 files, 3 web pages. Revisions are a commit
SHA, the latest commit touching a file, or an ETag/content hash. Detected and reviewed
revisions are separate; `review-source` records who reviewed and which records it affects; a
weekly workflow reports and closes. **[verified]**

**What it does not do.**

- **No content comparison.** A revision tells you *something* changed, not what.
- **No substantive-change judgement.** A README typo and a changed recommendation look alike.
- **No revision history.** Only the current detected/reviewed pair is stored.
- **No propagation.** A change does not stage an update; it opens an issue and names a record.
- **No export/reuse of the reviewed revision** in the record itself.
- **No reuse of the `accessibility-skills` sync vocabulary** beyond the concept: their
  `SYNC.md` records canonical source plus reviewed commit per skill; OLN has no equivalent
  artifact on the record.

**Assessment.** This is the most mature optional layer, and it is aligned: deterministic,
cheap, human-gated. It should be extended with a diff before any AI is considered.

---

## 11. Related projects and interoperability

Verified in `docs/INTEROPERABILITY.md` (2026-11-29) and reused here:

- **Reuse:** `ACCESSIBILITY.md/examples/TRUSTED_SOURCES.yaml` is now monitored as a file, so
  OLN does not maintain a competing registry. `accessibility-skills/docs/OPERATING_MODEL.md`
  is monitored, not copied.
- **Reference:** axe-core, Playwright, Guidepup, open-scans, vital-core, drupal-core-lab,
  record-a-goose-sighting appear as records with positions; no code is vendored.
- **Not duplicated:** no scanner, no skill package manager, no agent framework, no repository
  sync platform. This is holding.
- **Gap:** the trusted-source registry is monitored but not *used*; OLN's own source list is
  separate. Deciding whether to derive from that registry is an open decision.
- **Gap:** `design-system-lab`, `wcag-spine`, `FASTER`, `CivicActions/ai-runbook-jh`,
  `tune-my-repos`, `codecarbon` are not represented at all.

---

## 12. Federation readiness

| Requirement | Status |
|---|---|
| Independent node identity | Yes (`id`, `name` in config) |
| Independent governance | Yes (prose) |
| Independent source registries | Yes |
| Independent knowledge bases | Yes |
| Independent peer subscriptions | Placeholder (`peers: []`) |
| Versioned exchange schemas | Only a record schema; manifest has `schema_version: 1` |
| Authorized knowledge exports | Public only |
| Peer discovery | None |
| Selective imports | None |
| Incremental updates | None |
| Provenance preservation on import | Not implemented |
| Independent annotations | Not represented |
| Redistribution restrictions | Field exists, unused |
| Unsubscription | N/A |
| Cross-version compatibility | Not addressed |

**Verdict:** preparation, not federation. A published manifest is not a federation.

**Smallest useful demonstration** (when the time comes): two local node directories, each
with its own governance and one distinct record; node A exports `resources.json` plus a
versioned manifest; node B imports one record while preserving provenance and adding its own
annotation; node A unsubscribes. No network, no organization, no permissions.

---

## 13. Team readiness

| Context | What works | What blocks it |
|---|---|---|
| Personal public OLN | Everything currently built | — |
| CivicActions OLN | Static build, governance, review history | Public repository by default; no team/partner scope; no roles; no read-only canonical consumption model |
| Drupal community OLN | Portable static build; Markdown knowledge | GitHub-specific CI assumptions; no GitLab automation; no issue/MR references; no community governance template |

The architecture does not prevent these, but the current **sharing model does**. A team node
cannot be built from this codebase without either a private repository or an encryption story,
because `visibility` is not enforced anywhere except the export allowlist.

---

## 14. Generic template readiness

**Already separated:** `core/`, `scripts/`, `schemas/`, `tests/`, `.github/workflows` are
node-agnostic; `config/ownership.json` records the split; `config/node.json` carries identity;
`knowledge/`, `governance/`, `local/`, `media/` are clearly personal.

**Assumptions that would leak into a template:**

- Two user-agent strings hardcode `mgifford.github.io/oln` (`core/flickr.py`, `core/links.py`).
- `config/sources.json`, `config/topics.json`, `config/events.json`,
  `config/import-exclusions.json` contain this node's curated choices.
- `governance/GOVERNANCE.md` reads as this node's decisions, not a template.
- `docs/` mixes reusable documentation with dated personal reports.
- The default `capture`/`draft` workflow assumes a public personal node.

**Verdict:** extraction is **not** ready, and should remain deferred until after the evidence
milestone. The structural separation is good; the procedural content (charter, principles,
initialisation, example config) does not exist. Extracting now would ship an empty shell with
one node's opinions baked into governance.

---

## 15. Privacy and security

**Flows traced.** Capture/draft → `local/drafts/` (gitignored) → promote → `knowledge/` →
approve → `site/` → Pages. Imports read a local Markdown file and write `knowledge/` or
`knowledge/updates/`. Monitoring reads tracked URLs and the GitHub API; it writes only
`reports/source-state.json`.

**Safeguards implemented and tested.** Export allowlist; private/pending exclusion; staged
updates excluded from every artifact; contact-detail guard on promotion and validation;
blocked-domain rule at validation, import, promotion and link check; media path traversal
check; atomic writes; `.gitignore` covers `site/`, `preview/`, `local/`, `.env`, caches.

**Gaps.**

1. **`capture` writes public pending records.** Pending is not private; the file is in a public
   repository. This is documented but the default remains unsafe at a conference.
2. **Staged updates are public JSON** (`knowledge/updates/`). They must be publishable even
   though they are never rendered. Governance does not say this explicitly.
3. **Screenshots** can carry names, faces or patient data; the only control is prose in
   `GOVERNANCE.md`, plus a required alt text. No consent field, no review state per image.
4. **No secret or private-marker scan in CI.** Synthetic markers are tested at export, but a
   stray note committed to `knowledge/` would pass validation.
5. **No AI providers**, so no prompt-boundary risk exists yet. `ai_processing` is unused and
   therefore unenforced.

**Not protection:** public-export filtering. The repository itself is the boundary, and
`GOVERNANCE.md` says so.

---

## 16. Accessibility and sustainability

**Accessibility — what has actually been tested.**

- Automated: axe-core 4.10.2, 0 violations on index, health topic, EHRcon26 event and
  contribute pages; 41/31/31/41 rules passing. **[verified]**
- Structure: one `h1`, ordered `h2`–`h4`, landmarks, skip link moves focus, 320 px reflow
  checked earlier. **[verified]**
- No-JS: 34 records and all topic/event pages render; filters hidden. **[verified]**
- **Not tested:** keyboard-only walk, screen reader (VoiceOver/NVDA), zoom/reflow at 400%,
  forced-colours mode, manual professional evaluation, and any evaluation involving people
  with disabilities.

**Conclusion:** the site is not known to violate WCAG 2.2 AA in the tested areas, and no
conformance claim is made or should be. The gap between "axe clean" and "accessible" is large
and documented in `ASSESSMENT.md` but not in the site.

**Sustainability.** Static HTML; 636 B inline JavaScript; 450 B CSS; no fonts, images,
analytics or third-party requests; 456 KB total for 34 records; 0.22 s build; two weekly
network workflows (link check, source check) and one deploy-on-push. No database, no AI, no
always-on service. No measurements of energy or carbon were made, and none should be inferred.

Unnecessary consumption is minimal. The largest avoidable cost is the 70 KB `resources.json`
duplicating page content, which is acceptable for portability.

---

## 17. Test quality

**Strengths.** 140 tests, 10 files, 6.7 s. They test boundaries rather than happy paths:

- private/pending exclusion from every artifact;
- hostile input escaping (`<script>`, quote break-out, `javascript:`);
- contact-detail and blocked-domain refusal;
- staged updates: no export, stale refusal, invalid refusal, history preservation;
- import: idempotency, editorial preservation, rejected-record skip, title extraction;
- source monitoring: revision per type, dry-run, transport errors, stale review refusal;
- media: alt required, path safety, missing file.

**Weaknesses.**

- **No integrity test for `related` existence** (format only).
- **No CI accessibility test**; axe is run by hand.
- **No end-to-end test of a workflow file**; the weekly jobs are exercised manually.
- **String assertions** in places (exact report sentences), which will make copy edits noisy.
- **Some duplication**: `test_build.py` and `test_events.py` both assert event rendering.
- **No negative schema test** for undocumented extra fields, only missing ones.
- **No federation or multi-audience tests**, because neither exists.
- **`reflect`, `doctor`, `sources` output** are barely asserted.

**Recommended architectural tests** (not more count):

1. A sweep asserting no artifact under `site/` or `preview/` contains any private, pending,
   rejected, staged-update or contact string.
2. A test that every `related` id resolves.
3. Once added: publication without verification cannot render as verified.
4. A dependency-free structural check in CI (one `h1`, landmarks, skip-link target, every
   `<img>` has alt), plus axe if a Node step is acceptable.

---

## 18. Decision register

| # | Decision | Current | Alternatives | Recommendation | Reversibility |
|---|---|---|---|---|---|
| 1 | Is a claim a first-class object? | No; summary is the claim | (a) keep summary, (b) claim list per record, (c) claim files | **Defer** until evidence exists; then trial claim lists on 2 records | High |
| 2 | Normalise sources into objects? | Embedded dicts keyed by URL | (a) keep, (b) `sources/<hash>.json` with references | **Defer**; URL identity is adequate at 213 unique URLs | Medium |
| 3 | Verification vs publication | One `review_status` | (a) status quo, (b) separate `verification` field, (c) evidence-only | **Separate field** (milestone 4) | High |
| 4 | Disagreement granularity | Record-level `relationship` | (a) keep, (b) link two records explicitly, (c) claim-level | Explicit record-to-record link **plus** a disagreements index | High |
| 5 | `capture` default | Writes public pending | (a) keep, (b) draft by default + `--public` | **(b) now**; it is a safety fix, not a feature | High |
| 6 | Audience scopes | 6-value enum, public only | (a) reduce enum, (b) implement private repo per audience, (c) encryption | Reduce to public/private now; design scopes before team use | Medium |
| 7 | Source monitoring depth | Revision detection | (a) keep, (b) store diffs, (c) semantic extraction | Store a bounded diff (b) before any AI | High |
| 8 | AI providers | None | (a) defer, (b) local, (c) hosted | **Defer** until evidence and verification exist | High |
| 9 | Federation | Manifest v1 | (a) keep, (b) two-node demo, (c) hosted hub | Two-node local demo when multi-audience exists | High |
| 10 | Template extraction | Deferred | (a) now, (b) after milestone 5 | **After** charter/principles and evidence | Low |
| 11 | Licensing | `unknown` | software AGPL/MIT; content CC BY 4.0 | Decide before inviting reuse; do not invent now | Low |
| 12 | Documentation set | 6 docs + 3 ADRs, one stale | consolidate into charter, principles, status, ADRs | Consolidate (§22) | High |
| 13 | Import manifest interface | Three JSON maps per import | (a) keep, (b) single manifest file | Single documented manifest (b) | High |

---

## 19. Revised roadmap

Dependency-aware, evidence-first. Nothing below is started.

| Milestone | Purpose | Depends on | Scope | Explicitly out |
|---|---|---|---|---|
| **M4 Evidence and verification** (next) | Make certainty visible | Existing record model | Evidence entries, verification state, rendering, export, 3 real examples, tests | Claims, federation, AI |
| M5 Reflection and questions | Turn activity into learning | M4 (evidence to reflect on) | Weekly reflection record, question lifecycle (open/testing/answered), experiment fields on 2 records | Automation, AI |
| M6 Multi-audience sharing | Enable team nodes | Decision 6 | Private/team scope in a second repo or encrypted artifact; read-only consumption | Org deployment |
| M7 Two-node federation demo | Prove exchange | M6, manifest v2 | Two local nodes, versioned manifest, selective import, provenance, unsubscription | Public network |
| Deferred | — | — | AI, MCP, Mastodon, Slack, mobile, template extraction, software sync | — |
| Maintenance | Pay down drift | — | `capture` default, docs consolidation, CI structural check, related-ID test, user-agent URLs | — |

---

## 20. Recommended next milestone: evidence and verification

**Problem.** Every published record presents as equally approved and equally certain. There is
no evidence, no verification state, and no way for a reader or a maintainer to distinguish "a
source was listed" from "someone checked the claim". This misleads precisely the audience —
accessibility professionals and disabled people — for whom evidence quality matters most.
Demonstrated by: 34/34 approved, 0/34 with evidence, 0/34 with a verification state.

**Scope (one or two sessions).**

1. A record-level `verification` field with a small closed set: `unverified`, `partially
   verified`, `verified`, each requiring a note when not `unverified`.
2. Use the existing `evidence` array: type (`standard`, `research`, `professional-assessment`,
   `lived-experience`, `manual-at-test`, `automated-test`, `experiment`), summary, limitation,
   and whether it supports or challenges the claim.
3. Render both on the record: a "What supports this" section and a verification line distinct
   from approval. Keep the language plain.
4. Export both in `resources.json`; add them to the schema and validator.
5. Seed three real records with genuine evidence: `drupal-accessibility` (normative: WCAG 2.2
   AA target, from Drupal's page), `disabled-controls-question` (specification vs professional
   guidance), and one accessibility record using this repository's own axe run as an
   automated-test evidence item with its limitation stated.
6. Tests: verification cannot be `verified` without evidence; unverified evidence cannot
   export; rendering separates approval from verification; JSON carries both.

**Acceptance.** On the live site, a reader can see for each seeded record what is asserted,
what supports it, what limits it, and how far verification goes — and no record claims more
certainty than its evidence.

**Migration.** None for existing records: default `verification: unverified`, which is honest.
Backfill only the three seeded records.

**Architectural implications.** Makes the evidence slot real without new objects; creates the
hook that claims, disagreement and reflection will need; forces the question "what counts as
evidence here" into governance.

**Why before alternatives.** Federation without evidence shares unverified claims further.
Multi-audience without verification shares them with partners. AI without evidence accelerates
the problem. Reflection without evidence has nothing to reflect on.

**Reconsideration trigger.** If seeding three records proves the evidence schema cannot hold
real professional or lived-experience material without new fields, revisit decision 1 (claims)
before proceeding.

**Exclusions.** No claim objects, no source normalisation, no AI, no federation, no UI
framework changes, no new dependencies.

---

## 21. Ongoing alignment process

Minimum viable, reusing existing files:

1. **`docs/CHARTER.md`** — purpose, non-goals, the ten learning stages, deployment contexts.
   Stable; changes require a decision entry.
2. **`docs/PRINCIPLES.md`** — the nine architectural commitments from the brief, each with a
   one-line "what this forbids" (e.g. "optional AI forbids a mandatory provider dependency").
3. **`docs/STATUS.md`** — the alignment matrix from §3, updated when a milestone lands; the
   only place maturity claims live. Retire the dated PHASE documents into an archive folder.
4. **ADRs** — for decisions that constrain future work (updates model, source monitoring,
   evidence/verification, audience scopes). Keep the existing three.
5. **Change checklist** for substantial work (not bug fixes): objective, principles touched,
   what is preserved, assumptions introduced, alternatives, how tested, docs updated.

A `status` command that regenerates the measured columns of `docs/STATUS.md` would keep it
honest, but is not required for the next milestone.

---

## 22. Proposed documentation improvements

| Document | Action |
|---|---|
| `README.md` | Keep; add verification language once M4 lands; correct test count |
| `docs/ASSESSMENT.md` | **Retire** to `docs/archive/`; it describes the pre-Phase-1 state and reads as current |
| `docs/PHASE-1.md`, `PHASE-2.md`, `PHASE-3.md` | Consolidate into `docs/STATUS.md` + ADRs; archive the phase narratives |
| `docs/WORKFLOW.md` | Keep; it is the operator manual and is accurate |
| `docs/INTEROPERABILITY.md` | Keep; add the unrepresented projects from §11 |
| `governance/GOVERNANCE.md` | Keep; add: staged updates are public JSON; evidence and verification rules |
| `config/ownership.json` | Keep; add `docs/audit/` as node-owned if an audit archive is kept |
| New: `docs/CHARTER.md`, `docs/PRINCIPLES.md`, `docs/STATUS.md` | Create, replacing the phase-document accumulation |

Do not create a fourth status document; the phase files should be archived, not superseded.

---

## 23. Assessment limitations

- Automated accessibility only; no screen reader, keyboard walk, forced colours or disabled
  participants. No conformance claim.
- No link check was run against a second network; 4 blocked and 1 unreachable response were
  environment-dependent.
- Federation, team and multi-audience assessments are of *readiness*, not behaviour: they were
  not exercised.
- Interoperability findings rely on `docs/INTEROPERABILITY.md` (verified 2026-11-29) and were
  not re-verified against every upstream repository in this run.
- The audit did not inspect private repositories, credentials or organizational systems.
- Maturity labels reflect this commit (`c0fcacf`); several are within one session's work of
  changing.
