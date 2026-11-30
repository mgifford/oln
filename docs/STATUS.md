# Status

Measured state of this node. The only place maturity claims live. Refresh with the commands
listed at the end; do not estimate.

| | |
|---|---|
| Measured | 2026-11-30, commit `2e99782` (base of this change) |
| Knowledge records | 49, all approved |
| Source references / unique URLs | 257 / 251 |
| Sources with a readable title | 46 |
| Evidence items | 29, across 10 records |
| Verification | 9 partially verified, 40 unverified, 0 verified |
| Research questions | 4 (2 open, 1 testing, 1 answered) |
| Experiments | 1 (supported) |
| Explicit relationships | 1 (`contextual-difference`) |
| Tracked sources / reviewed | 17 / 17 |
| Federation peers / connections | 0 / 0 (prototype tested between local nodes) |
| Scopes in use | public 49, team 0, private 0 |
| Tests | 279, all passing |
| Site | static, 0 external asset requests, 636 B inline JavaScript |
| Software licence | AGPL-3.0-only (`LICENSE`) |
| Content licence | CC-BY-SA-4.0 (`LICENSE-CONTENT`) |

## Capability maturity

Maturity only. Architectural alignment, limitations and recommended action are in
`docs/audit/2026-11-29-assessment.md`, which remains the evidence base.

| Capability | Maturity |
|---|---|
| Validation, export allowlist, private/pending exclusion | Implemented and tested |
| Reviewable updates to published records | Implemented, tested, used (23 applied) |
| Import with reconciliation and persistent exclusions | Implemented, tested, used |
| Local drafts and selective promotion | Implemented and tested; drafts can start from an ai-home handoff (path and hash only) |
| Events and event summaries | Implemented, tested, used (2 events) |
| Source monitoring (commit, file, ETag) | Implemented, tested, used (17 sources) |
| Bounded diffs for changed sources | Implemented, tested; GitHub only, web pages report no diff |
| Link checking | Implemented, tested, weekly |
| Source titles | Implemented, tested, used (46 sources) |
| Verification and evidence | Implemented, tested, used on 10 records |
| Question lifecycle | Implemented and tested, 4 questions |
| Experiments | Implemented and tested, 1 experiment |
| Reflection inventory | Implemented, deterministic, no synthesis |
| Knowledge graph | Derived public graph, record-page neighborhoods, explainable suggestions, metrics and bounded paths; no explorer page or MCP yet |
| Media attachments and Flickr/OCR import | Prototype, used twice |
| Disagreement beyond one record | Not implemented |
| Practice evolution / supersession | Not implemented |
| Audience scopes and audience builds | Implemented and tested; no team records yet |
| Federation exchange | Prototype: bundle export, verified import as pending, provenance, unsubscribe |
| Annotations, readings and reconciliation | Implemented, tested, demonstrated between two nodes |
| Claims with attached evidence | Implemented, tested, seeded on 2 records |
| Source identity, catalogue and sources page | Implemented and tested; 251 unique sources |
| Template export | Implemented and tested; the exported node passes its own suite and builds |
| Engagement guides | `AGENTS.md`, `docs/ENGAGE.md`, generated `/llms.txt` |
| MCP server | Read-only stdio tools over approved public records; no write API |
| Link library handoff | `export-bookmarks` writes Netscape bookmarks; no API integration; the library is the inbox, not the publisher |
| Software synchronisation | Implemented and tested: versioned release, hash-checked, dry-run first, protected paths |
| Indigenous terminology | Guide, validation warnings and import flags; topics for Indigenous, Indigenous health and Indigenous youth |
| Indigenous health and data sovereignty | 11 records, 1 testing and 2 open questions; Canadian practice case added |
| openEHR and Indigenous data authority | 1 fit-test record against CARE/OCAP and the six evaluation questions |
| Youth health data sources | 2 records: 7 U.S. general sources, plus the NSCH Indigenous children brief (2022-2024) |
| Claim-level reconciliation | Implemented and tested |
| Disagreements index | Implemented; lists open, converged, accepted and contextual differences |
| AI-assisted drafting | Disclosed per record in `assisted_by`; human review required; no runtime AI provider |
| AI governance | `docs/AI-GOVERNANCE.md`: local-context precedence, ModelCheck, handoff, provenance, disagreement |
| Team collaboration, mobile, Mastodon, Slack | Not implemented, deferred |
| Private/team hosting (second repository, encryption) | Not implemented; the build supports it, the home does not exist |
| Separate template repository | Not implemented; export exists, the repo split is deferred |

## Known limits

- Automated accessibility only; no keyboard walk, screen reader, forced colours or
  participant testing. No conformance claim is made.
- Verification is a maintainer judgement recorded against evidence, not an independent
  certification.
- Review is one record at a time.
- Private notes live outside the repository by convention (`local/`, gitignored), not by
  encryption.
- The site is English-only and single-voice; independent annotations do not exist.

## Refresh

```sh
python3 -m unittest discover -s tests
python3 scripts/oln.py doctor
python3 scripts/oln.py validate
python3 scripts/oln.py sources
python3 scripts/oln.py questions
python3 scripts/oln.py changes --strict
```
