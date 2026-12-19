# Status

Measured state of this node. The only place maturity claims live. Refresh with the commands
listed at the end; do not estimate.

The figures are accurate as of the measurement date and commit in the first row. They are not
refreshed on every push; for current counts run `python3 scripts/oln.py doctor`.

| | |
|---|---|
| Measured | 2026-12-11, `main` at `2e18fb6` (PR #134) |
| Knowledge records | 142 public and approved; 30 pending candidates unpublished; 0 staged updates. 53 approved records carry `needs_review`, including the 30 GovStack records published on 2026-12-08 and newer OCC/DPGA records |
| Source references / unique URLs | 852 / 639 in approved records (including the collaboration records) |
| Sources with a readable title | 414 of the 639 unique URLs in approved records |
| Evidence items | 424 across 142 approved records, 98 of them approved (in 24 records) and drawn in the graph; 326 evidence items remain pending. The 3 Research Archive collaboration records add 12 pending evidence items; `mcp-dojo` has 7 approved evidence items. Its claims remain unreviewed and the record is unverified |
| Verification | Approved: 18 partially verified, 124 unverified (41 with none recorded), 0 verified. Pending: 30 unverified |
| Research questions | 20 (18 open, 1 testing, 1 answered, 0 without a status); all 20 are approved. The 12 GovStack questions remain open |
| Experiments | 2, both approved: 1 supported, 1 inconclusive (the GovStack MCP server test, carrying `needs_review`) |
| Explicit relationships | 3, all approved: 2 `contextual-difference`, 1 `normative-disagreement` |
| Tracked sources / reviewed | 50 / 17 (32 enabled not yet checked; 1 disabled) |
| Federation peers / connections | 0 / 0 (prototype tested between local nodes) |
| Scopes in use | public 172 (142 approved, 30 pending), team 0, private 0 |
| Tests | 631, passing locally on Python 3.14; CI runs 3.9 and 3.12 on every pull request |
| Site | static, 199 HTML pages (142 canonical record pages), 0 external asset requests; homepage 89,339 B uncompressed / 21,645 B gzip; 3,065 B inline JavaScript, no external scripts; the design kit's tokens and theme scripts are inlined. `/api/` explains how an MCP question travels, with a text alternative and a link to MCP Dojo |
| Record URLs and discovery | Implemented: `/records/<id>/`, JSON and Markdown per record, `records/index.json`, canonical links, sitemap (189 URLs), JSON-LD, `/api/`, `server.json`, experimental `server-card.json`, `discovery.json`, `topics.json`, `changes.json`, `snapshot.json`, `search-synonyms.json`, `agents.md` |
| MCP | 15 tools in the shared contract and 6 resources; local stdio lists all 15. The deployed Worker initialized with 15/15 tool names but serves the older 130-record snapshot `a278c6737a73.57d93d106c06` and no `compact` bundle; the existing `npm run verify` passes but does not check the new contract. Local snapshot `b33d09149c9b.dbb400aff311` (142 records). Registry `io.github.mgifford/oln@0.7.0` is active |
| Software licence | AGPL-3.0-only (`LICENSE`) |
| Content licence | CC-BY-SA-4.0 (`LICENSE-CONTENT`) |

External collection change, measured 2026-12-16 with `python3 scripts/oln.py doctor` and the
full test suite: 201 records (201 approved, all of the previously pending records published as
Needs review), 656 tests, 2 staged updates, two registered collections
(`gdhf-knowledge-hub` and `open-source-accessibility`, both metadata pending), discovery state
with 94 and 8 observed upstream entries. The older rows above are the 2026-12-11 measurement
and are kept as history where they are not refreshed.

Review model, measured 2026-12-18 at `c7f85f6` after ADR 0027: 201 public approved records,
89 human-reviewed, 112 listed without a recorded human review, 0 unpublished, 2 staged
updates, 657 tests. Listing is the normal public state; review is optional and is recorded
separately from verification. Full review is no longer treated as a queue that has to reach
zero.

## Capability maturity

Maturity only. Architectural alignment, limitations and recommended action are in
`docs/audit/2026-11-29-assessment.md`, which remains the evidence base.

| Capability | Maturity |
|---|---|
| Validation, export allowlist, private/pending exclusion | Implemented and tested |
| Reviewable updates to published records | Implemented, tested, used (51 applied, 0 staged); a finished update is archived under `knowledge/updates/applied/` before a new staging replaces it |
| Import with reconciliation and persistent exclusions | Implemented, tested, used |
| Local drafts and selective promotion | Implemented and tested; drafts can start from an ai-home handoff (path and hash only) |
| Events and event summaries | Implemented, tested, used (2 events) |
| Source monitoring (commit, file, ETag) | Implemented, tested, used (50 sources, 17 reviewed); changed sources and records with no tracked source are listed on `/gaps.html` |
| External knowledge collections | Implemented and tested (2026-12-16): `config/collections.json`, generic `json` and `js-array` adapters, conditional HTTP, robots check, change detection, duplicate candidates, weekly workflow and reports under `reports/collections/`. Two collections registered, both with metadata pending review: `gdhf-knowledge-hub` (94 upstream entries) and `open-source-accessibility` (8 repositories, config-only reuse test). No transcripts were downloaded. Collection filter and `list_collections` are in the shared MCP contract; the remote Worker still needs a redeploy. See `docs/EXTERNAL-COLLECTIONS.md` and `docs/audit/2026-12-16-external-knowledge-collections-audit.md` |
| Bounded diffs for changed sources | Implemented, tested; GitHub only, web pages report no diff |
| Link checking | Implemented, tested, weekly |
| Source titles | Implemented, tested, used (296 unique URLs in approved records) |
| Verification and evidence | Implemented, tested; verification recorded on 89 approved records (18 partially verified), evidence on 77 approved records |
| Human review | Optional elevation (ADR 0027): `review --sample N` offers a small reading list; `review --all` lists every unreviewed id; `review --strict` counts only unpublished records and staged updates. 112 of 201 public records are listed without a recorded human review. No obligation to clear them; approval and verification remain separate |
| Question lifecycle | Implemented and tested, 20 questions (20 approved); the 12 GovStack questions remain open |
| Experiments | Implemented and tested, 2 experiments (both approved) |
| Reflection inventory | Implemented, deterministic, no synthesis; weekly practice in `docs/REFLECTION.md` |
| Knowledge graph | Derived public graph generated by build, library neighborhoods, connections and gaps pages, MCP graph tools and bounded paths; no accept/reject workflow yet. After generic-topic tuning there were 6 suggestions, all judged useful (5 strong, 1 transitive); with 85 approved records at the 2026-12-04 measurement there were 37 suggestions, and with 100 approved records at the 2026-12-07 measurement there were 40, none yet judged. Generic topics are marked in `config/topics.json`. `graph/manifest.json` describes each edge type (`edge_types`) |
| Media attachments and Flickr/OCR import | Prototype, used twice. `attach` strips EXIF, XMP, IPTC and text metadata and refuses images it cannot strip safely; the build copies only images a published record references |
| Disagreement beyond one record | Implemented: disagreement records and the `/disagreements.html` index; the 2 GovStack disagreement records are approved with `needs_review` |
| Practice evolution / supersession | Data model, validation and rendering implemented (ADR 0015 Phase A); approval policy, roles and notification not |
| Audience scopes and audience builds | Implemented and tested; no team records yet |
| Federation exchange | Prototype: bundle export, verified import as pending, provenance, unsubscribe |
| Annotations, readings and reconciliation | Implemented, tested, demonstrated between two nodes |
| Claims with attached evidence | Implemented, tested; 208 claims on 52 approved records |
| Accessible learning views | Implemented: `/claims.html` lists claims with and without public evidence and links each to its record anchor; `/questions.html` groups by status and shows sources, possible next steps, related records and open collaboration; `/experiments.html` shows result, hypothesis, method, expected, observed and limitations; `/lessons.html` lists lessons; the Learning page links all four plus disagreements. Axe found 0 violations on 16 pages on 2026-12-08 in light 1280, light 320, dark and forced-colours modes; no screen-reader pass yet |
| Clinical-authoring demonstrator | Maintainer-approved draft page (2026-12-08): `/authoring.html` brings accessible interface practice and clinical-authoring records into one checklist, shows which items have public evidence, and states what would make it a finding. No new record or evidence; the maintainer approved publication as a draft, but a clinician and an accessibility practitioner still need to review it; axe found 0 violations on 2026-12-08 in light, dark and forced-colours modes; see `docs/HUMAN-TODO.md` item 9 |
| Retrieval quality | Implemented: `scripts/retrieval_quality.py` runs 13 representative tasks against the local MCP server. The bundle took 13 calls / 322,318 bytes and found 13/13 anchors; search plus records took 75 calls / 924,560 bytes and found the same 13/13. `reports/retrieval-quality-2026-12-07.json` and `docs/analysis/retrieval-quality-2026-12-07.md` record the result; this is coverage, not a human relevance judgement |
| Known-answer retrieval evaluation | Implemented: 11 cases with Recall@5, Precision@5, MRR, claim recall, citation accuracy, unsupported detection, context size and latency. Baseline 0.727 recall / 0.500 unsupported detection; after acronym expansion, a two-term bundle threshold and title-aware ranking, 1.000 recall / 1.000 unsupported detection. The full bundle grew to 456,125 bytes (11 cases) and the compact bundle is 217,688 bytes. See `docs/analysis/retrieval-eval-comparison-2026-12-09.md`; no LLM answer evaluation |
| Claim review | Implemented and tested: a claim-level `review` with status, method, independence, reviewer, date, note, limitations, source revision and question; `review_history` is append-only; a blind `review-packet` omits the record summary and earlier conclusions; `claim-review` stages a review on approved records and writes a pending record directly. Reviewer name, note and limitations are private unless `review.visibility` is public |
| Evidence revalidation | Implemented and tested with a fake fetcher: conditional requests, content hashes and passage comparison classify unchanged, evidence-intact, source-changed, passage-changed, passage-removed, unavailable, gone and restricted. A temporary failure never invalidates evidence; a report flags affected claims and never edits a record. 91 approved public evidence items are due; no live revalidation run was made |
| Report checking | Implemented and tested: `check-reports` validates citations, numbers, quotations, private-evidence leakage, stale evidence and verification language against claims and evidence. It is not wired into the build; existing reports are not retroactively certified |
| Attributed learning | Implemented: `config/attribution.json` is the machine-readable register, `docs/ATTRIBUTION.md` the policy, `THIRD-PARTY-NOTICES.md` the licence text and `docs/ATTRIBUTED-LEARNING.md` the cycle. Research Archive Template is pinned at `540083ad27bf6714876650100b4e146f596f823e` (MIT, Dan Goodwin). No upstream code was copied. Research Archive: three idea entries, four method adaptations, one reciprocal entry and one independent entry. MCP Dojo: three idea entries, one reciprocal entry and one independent entry; no licence declared, so no code entry |
| Research Archive interoperability | Prototype: `import-research-archive` reads a local checkout and imports explicitly selected sources, points, facts, questions and conflicts as pending proposals, preserving original ids, revision, licence, quotations and verification wording under `upstream.status`. Duplicate and changed records are reported, not overwritten. Tested on the public example fixture; not run against a third-party archive |
| MCP Dojo attribution and profile | Documented in `docs/MCP-DOJO.md` and `examples/mcp-dojo-profiles.json`; MCP Dojo pinned at `595d0c88f77e027da1ca1b53734164c775d72189`. No licence file or package licence field exists at that revision, so no code, schema, component, test or documentation was copied. The profile example passed MCP Dojo's own parser (`reports/mcp-dojo-profile-validation-2026-12-09.json`). Local and remote initialize with 15/15 tools and protocol `2025-06-18`; the remote content/contract lags |
| MCP evaluation levels | Documented in `docs/MCP-EVALUATION.md`. Level 1 protocol and Level 2 deterministic retrieval were executed; Level 3 context efficiency was partially measured; Levels 4–6 (agent tool selection, answer quality, human usefulness) were **not executed**. Blockers: hosted MCP Dojo is replay-only, live mode needs an Anthropic key, its agent loop is Anthropic-only, and its system prompt is DKAN-specific |
| MCP context measurement | Implemented and run: 11 cases measure system instructions (566 chars), tool definitions (7,266 chars), question and tool-result characters for full bundle, compact bundle and search+records. Totals: 456,095 / 217,542 / 755,237 characters; estimated tokens 135,728 / 76,090 / 210,514 at four characters per token. Estimates, not provider tokens; no energy or carbon claim |
| MCP demonstrations | Three deterministic retrieval demonstrations (open health standards, GDHF DPG status, WCAG/automated checks) in `docs/analysis/mcp-demonstrations-2026-12-09.md`. They are actual local MCP calls, not model sessions and not MCP Dojo replays |
| Recording provenance | Policy in `docs/MCP-RECORDINGS.md`: metadata, original/redacted/reconstructed/synthetic distinction, nine-step publication review and no default raw-conversation ingestion. No adapter is implemented because OLN transcripts lack the user, model, context and timing events a faithful MCP Dojo log requires |
| Prompt-injection boundary | `tests/test_mcp_injection.py` builds a local fixture with instruction-like source text and checks that OLN returns it as data, keeps the server instructions, adds no tool and changes no record. It is a boundary test, not a claim about model behaviour |
| MCP tool description experiment | Design and alternative texts in `docs/analysis/mcp-tool-descriptions-2026-12-09.md`. Not executed; canonical descriptions intentionally unchanged without agent evidence |
| Search terminology | Implemented: `config/search-synonyms.json` publishes 11 acronym/expansion groups to `site/search-synonyms.json`; local and remote servers apply the same expansion. The bundle requires two matched terms for a multi-word question and gives a small weight to title matches. Short terms match at a word start, so `ai` does not match inside `said` |
| Source identity, catalogue and sources page | Implemented and tested; 520 sources in the approved graph |
| Template export | Implemented and tested; the exported node passes its own suite and builds |
| Human-first search and appearance | Implemented and tested: compact homepage, full record index, search page with type filter, phrase and ranking, System/Light/Dark theme, described topic collections and a Discover strip that includes Events; `scripts/browser_smoke.py` covers 13 pages for 320px reflow, 200% text, search/Back, theme and forced colours; keyboard, screen-reader and full-zoom checks remain |
| Engagement guides | `AGENTS.md`, `docs/ENGAGE.md`, generated `/llms.txt` (linked from every page footer; it points AI tools to the MCP server), and a README section on using the node with an AI tool |
| Guide editions | Generated from approved records by series, with editions, Markdown and a changelog; implemented and tested. The `working-with-ai` series has 3 practices and a 2026-12 edition |
| MCP server | Read-only stdio tools over approved public records; no write API. Path search is capped (6 hops, 10 paths) and results are compact JSON. The same tools run remotely at `https://oln-mcp.mike-gifford.workers.dev/mcp` (Cloudflare Workers free plan, reading the published site). `npm run verify` passed against it on 2026-12-08 with 15 tools. On 2026-12-09 it initialized with 15/15 tool names at protocol `2025-06-18` and the existing `npm run verify` passed, but it serves the older 130-record snapshot and no `compact` bundle; the verify script does not check the new contract. It needs a site deploy, Worker redeploy and a fresh verify. The MCP Registry entry is active. No screen reader or zoom review has been done of its `/` page |
| Skill guidance sheets | Implemented and tested: build writes `site/skills/index.html`, `index.json` and one `.html`/`.md` per public approved `skill` record, naming the upstream licence and revision; validation warns when a skill source has no pinned revision; the three skill records pin the revision source tracking recorded (agent baseline, 2026-12-02); nothing is installed or executed (ADR 0017) |
| Skill reviews open | 3, in `docs/HUMAN-TODO.md`. Each needs a person to read the upstream at its pinned revision; no field records a review that found nothing to change |
| Skill review scaffold | Implemented and tested: `skill-review` writes local, gitignored worksheets that link the upstream at the pinned revision and the tracked skill files at their revisions; staging and applying stay the normal review gate. The reading, the wording and verification remain a person's, and no field records a "read, no change" review yet (`docs/SKILL-REVIEW.md`) |
| Skill inventory | Implemented and tested: `skill-inventory` reads each approved collection at its pinned revision and writes `reports/skills/<id>.json` (name, "use when" description, licence, version, path, hash). 64 skill files across three collections; 2 without front matter; 9 duplicated names in zivtech. Catalogue, not adoption; network only on demand; reports committed |
| Typed sources | Implemented and tested: an optional `sources[].role` (`repository`, `api`, `mcp`, `data`, `documentation`, `skills`), validated, exported and labelled on record cards; `surfaces` reports coverage and gaps. Seventeen approved projects and three skill records name no typed surface yet; two projects are pending (ADR 0018, 2026-12-04) |
| Typed relations | Implemented and tested (ADR 0020, proposed): eleven relation types with `documented`, `proposed` or `hypothesis` status, version, date and `drafted_by`; documented relations must name a claim with supporting evidence; an optional subject lets a map record link one upstream identifier to another. Rendered on cards under "not a finding" headings for proposals, exported, and drawn as graph edges. Used by 11 approved and 17 pending records (2026-12-07): 66 relations, 18 documented, 46 proposed and 2 hypotheses |
| Upstream inventories | Implemented and tested (ADR 0021, proposed): `repo-inventory` lists an organisation's public repositories with SPDX licences, an activity band and changes since the last listing; `mcp-probe` lists an MCP server's tools, resources and prompts without calling any. Run once each, for GovStack (81 repositories; one server with four tools, one of which writes upstream). On demand only; reports committed |
| GovStack knowledge | 30 GovStack records published with `needs_review` on 2026-12-08: 13 resources, 12 questions, 2 disagreements, 1 skill, 1 experiment and 1 project; `govstack-evaluation-framework` remains pending as an OLN `practice`. The A3 packet and per-record manifest record the five decisions and unresolved limits. No record was verified. Pull request 46 (the public compliance list as evidence) is merged. Backlog in `docs/audit/2026-12-04-govstack-backlog.md`; questions for GovStack drafted in `docs/audit/2026-12-04-govstack-questions.md` |
| Accessibility policy and page | Implemented: `/accessibility.html` generated from `docs/ACCESSIBILITY.md`; WCAG 2.2 AA baseline, applicable AAA criteria, ATAG for authoring systems, Web Sustainability Guidelines, evidence categories and limits; footer link and sitemap entry; axe found 0 violations in the 2026-12-08 15-page runs |
| Collaborative learning themes | Implemented: the Learning page shows five data-driven themes from `config/learning-themes.json`, with an HTML list of linked resources and a supplementary SVG map. The SVG is hidden from assistive technology and hidden on narrow screens; the list carries the same information. Theme records resolve from approved public rows; external standards link to their canonical pages. |
| Cross-project reuse | Documented in `docs/CROSS-PROJECT-REUSE.md`: OCC, the DPG/DPI map, Open Scans and Vital Core reuse records, sources and questions by identifier and snapshot; no automatic propagation or unverified claims. |
| Clinical terminology | 13 approved records (2026-12-07, pull request 114): Open Concept Lab as an initiative, a toolkit and a hosted service; SNOMED International, Snowstorm and the Global Patient Set; CIEL; openEHR and EHRbase; the wider terminology ecosystem; content licensing; a terminology server comparison; and Open Care Commons' terminology architecture. Approved with a recorded licence caveat; verification stays unverified. Synthesis in `reports/clinical-terminology-interoperability-2026-12-04.md` |
| Offline review | Implemented and tested: `offline-pack` saves the sources of records awaiting review into `local/offline/` with an index page; `docs/REVIEW-ON-FLIGHT.md` lists what works offline. Every review and reflection command in it was run with the network cut off (2026-12-04). First run: 17 records, 110 sources, 88 saved, 22 refused by the drafting environment's network. After pull requests 43 and 44: 41 records and 8 updates, 209 sources, 164 saved (45 MB). After PR #48 and the day-three update: 64 items (55 pending records and 9 staged updates), 264 sources, 260 saved (79 MB), 4 refused. The guide's commands were run verbatim in interactive zsh |
| Link library handoff | `export-bookmarks` writes Netscape bookmarks; no API integration; the library is the inbox, not the publisher |
| Software synchronisation | Implemented and tested: versioned release, hash-checked, dry-run first, protected paths; release paths outside the shared software are reported and never written |
| Indigenous terminology | Guide, validation warnings and import flags; topics for Indigenous, Indigenous health and Indigenous youth |
| Indigenous health and data sovereignty | 11 records, 1 testing and 2 open questions; Canadian practice case added |
| openEHR and Indigenous data authority | 1 fit-test record against CARE/OCAP and the six evaluation questions |
| Youth health data sources | 2 records: 7 U.S. general sources, plus the NSCH Indigenous children brief (2022-2024) |
| Claim-level reconciliation | Implemented and tested |
| Disagreements index | Implemented; lists open, converged, accepted and contextual differences |
| Machine-readable discovery (P1 enabler) | Implemented and tested locally: stable record pages and JSON/Markdown, sitemap, JSON-LD, `/api/`, `llms.txt`, `agents.md`, `server.json`, experimental `server-card.json`, `discovery.json`; `scripts/check_discovery.py` and `scripts/discovery_benchmark.py`. Deployed and refreshed on 2026-12-08: the live `records/index.json` lists 130 records, the sitemap has 177 URLs, and `/api/` responds. The MCP Registry entry is published; root robots/sitemap remain owner actions. See `docs/DISCOVERABILITY.md` and [ADR 0022](adr/0022-public-record-urls-and-discovery.md); this is not P0 and does not replace review |
| AI-assisted drafting | Disclosed per record in `assisted_by`; human review required; no runtime AI provider |
| AI governance | `docs/AI-GOVERNANCE.md`: local-context precedence, ModelCheck, handoff, provenance, disagreement, the discretionary margin |
| Team collaboration, mobile, Mastodon, Slack | Not implemented, deferred |
| Private/team hosting (second repository, encryption) | Not implemented; the build supports it, the home does not exist |
| Separate template repository | Not implemented; export exists, the repo split is deferred |

## Known limits

- Automated accessibility only: axe-core 4.14.0 via `@axe-core/playwright` found **0
  violations on all 128 built pages on 2026-12-05** at 1280px, light mode, with the WCAG
  2.0-2.2 A/AA tags. Six representative pages (home, `/api/`, records index, one record, a
  topic and sources) also had 0 violations at 320px, in dark mode and in forced-colours mode.
  The earlier 2026-12-04 run covered the then 41 pages in light, dark and emulated forced
  colours, and all 41 fit a 320px viewport. Before body text was set to break long
  words, paths, URNs and bare URLs in record text overflowed by up to 78px. A second axe-core
  run on 2026-12-08 covered 16 representative pages, including the new claims, questions,
  experiments, lessons, authoring, accessibility, learning and published GovStack pages: 0 violations at 1280px in
  light, dark and forced-colours modes and at 320px in light mode, WCAG 2.0-2.2 A/AA. The forced-colours run excludes `color-contrast`
  because system colours are not measurable. No keyboard walk, screen reader or participant
  testing; the newer pages were not scanned at 320px in dark or forced-colours modes. No conformance claim is made. Raw result:
  `reports/a11y-discoverability-2026-12-05.json`.
- Verification is a maintainer judgement recorded against evidence, not an independent
  certification.
- Review is one record at a time.
- Private notes live outside the repository by convention (`local/`, gitignored), not by
  encryption.
- The site is English-only and single-voice; independent annotations do not exist.
- Source-change detection covers the 49 enabled tracked sources, 32 of them not yet checked. 77
  of the approved records cite no tracked source, so a change to their sources does not open a
  review task; `/gaps.html` calls this a coverage limit, not a defect.
- Three skill reviews are open human tasks (`docs/HUMAN-TODO.md`). Each needs a person to
  read the upstream at the pinned revision; the tooling prepares the worksheet and
  nothing else.
- Skill guidance sheets are only as good as the pinned revision. The three skill records pin the
  revision source tracking recorded, which is an agent baseline rather than a person reading the
  skill at that commit. The axe run recorded below predates the four skill pages.
- Suggestion quality depends on curated generic topics. A broad topic added with new data can
  still produce noise until it is marked `generic` in `config/topics.json`.
- `/gaps.html` reads the committed `reports/source-state.json`. A `check-sources` run that is
  not committed is not reflected on the page.
- One validator warning remains: `knowledge/gdhf-2026-ai-commons-day-two.json` uses
  "indian" in `notes`. It needs a terminology decision, either the official name or a
  paraphrase.
- The GovStack records are pending and unreviewed, so the site, the graph and both MCP servers
  do not show them yet. Their relations were drafted by a model; documented ones rest on cited
  sources, the rest are proposals. GovStack has not reviewed them.
- Supersession is a reviewer judgement, not proof that the new practice is better. ADR 0015
  Phase B (roles, notification and the objection window) is not implemented, so structural
  changes still need maintainer approval.

## Refresh

```sh
python3 -m unittest discover -s tests -b
python3 scripts/oln.py doctor
python3 scripts/oln.py validate
python3 scripts/oln.py sources
python3 scripts/oln.py questions
python3 scripts/oln.py changes --strict
python3 scripts/oln.py graph stats
```

Optional browser smoke (needs Chrome or Chromium; skipped otherwise):

```sh
python3 scripts/browser_smoke.py --json reports/browser-smoke-2026-12-07.json
python3 scripts/retrieval_quality.py
python3 scripts/axe_scan.py --axe local/axe.min.js
python3 scripts/axe_scan.py --axe local/axe.min.js --width 320
python3 scripts/axe_scan.py --axe local/axe.min.js --theme dark
python3 scripts/axe_scan.py --axe local/axe.min.js --forced-colours
python3 scripts/axe_print.py --axe local/axe.min.js --theme dark
python3 scripts/axe_print.py --axe local/axe.min.js --theme light
python3 scripts/axe_print.py --axe local/axe.min.js --theme system-dark
```

## Corpus limitations

- **The 3 Research Archive collaboration records have 12 pending evidence items.** The records are
  public and their sources and claims are visible, but the evidence is pending and not exported.
  Approve the evidence separately if it should be shown; a model must not do it. The `mcp-dojo`
  record's 7 evidence items were approved on 2026-12-09; its claims are still unreviewed.
- **No MCP Dojo agent experiment was executed.** Hosted MCP Dojo is replay-only; live mode
  needs an Anthropic key and a per-profile prompt, neither of which was available. The
  protocol and retrieval checks are real; agent tool selection and answer quality are not
  measured.
- **MCP Dojo has no declared licence** at the reviewed revision. Only documented interfaces and
  general concepts were used; no code, schema, component, test or documentation was copied.
- **The remote MCP content lags.** Its snapshot has 130 records and no `compact` bundle; it needs
  a site deploy, Worker redeploy and verification.
- **Both collection metadata entries still await human review.** The 29 new records and the
  17 older pending records were published as **Needs review** at the maintainer's direction on
  2026-12-16; their source, evidence, licence, attribution and AI-processing checks are not
  done. Two source additions to approved GDHF records remain staged. Discovery state is
  committed locally; the scheduled workflow reports changes but does not commit state. GDHF
  licence and transcript reuse, and repository licences outside the framework repository,
  remain unverified.
- **The collection discovery report is a proposal.** It reads linkable metadata and hashes only.
  It does not establish accuracy, relevance, session coverage or permission to reuse text.
- **No approved evidence carries `stance: challenges`.** Every claim drawn in the public graph
  is supported. Three evidence items with `stance: challenges` sit in approved records but are
  themselves pending review: the CIEL licence conflict, the OCC catalogue gap and OCL's pricing
  page. This is a limitation of the corpus, not a retrieval defect: it needs research and review,
  not code.
- **Licence claims for the 13 terminology records approved on 2026-12-07 are provisional.**
  Each record says the licence was not read at source and must be re-checked before any
  redistribution decision.
