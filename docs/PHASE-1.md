# Phase 1: daily knowledge capture

Status of each deliverable, using the labels the project brief requires.
Updated 2026-11-29.

## Implemented and tested

| Deliverable | Where | Test |
|---|---|---|
| Record schema (JSON Schema 2020-12) | `schemas/record.schema.json` | Schema mirrors the validator; both changed together. |
| Dependency-free validator | `core/validate.py` | `tests/test_validate.py` (14 tests) |
| URL-only capture with duplicate detection and ID derivation | `core/cli.py` (`capture`) | `tests/test_cli.py` |
| Question, lesson and experiment capture | `core/cli.py` | `tests/test_cli.py` |
| Review workflow with append-only history and non-interactive approval | `core/cli.py` (`review`, `approve`) | `tests/test_cli.py` |
| `validate`, `sources`, `doctor`, `reflect` commands | `core/cli.py` | `tests/test_cli.py` |
| Public export allowlist, private and pending exclusion | `core/model.py`, `core/build.py` | `tests/test_build.py` |
| Escaping of hostile record content | `core/build.py` | `tests/test_build.py` |
| Build fails closed on invalid approved records | `core/build.py` | `tests/test_build.py` |
| Content available without JavaScript, grouped by type | `core/build.py` | Browser check with JavaScript disabled: 14 records, 5 sections, 22 links |
| Accessible contribution form with no client-side credentials | `core/build.py` (`contribute.html`) | axe 4.10.2: 0 violations; form posts `title` and `body` to the issue URL with JavaScript disabled |
| Node identity removed from shared software | `core/*.py` read `config/node.json` only | `tests/test_build.py` builds with a copied config |

Verification commands:

```sh
python3 -m unittest discover -s tests   # 30 tests
python3 scripts/oln.py validate         # 14 records, 0 errors, 0 warnings
python3 scripts/oln.py build && python3 scripts/oln.py preview
```

Accessibility evidence for the generated pages: axe-core 4.10.2 reports no violations on
`index.html` or `contribute.html` in light or dark colour schemes; 320 px reflow shows no
horizontal scrolling; the skip link moves focus to `<main>`; filters are revealed only
when JavaScript runs, and all records remain visible when it does not.

## Implemented but not fully tested

- **Approval history.** Entries are appended and validated, but there is no test that a
  rejected-then-approved record keeps both entries.
- **`notes` rendering.** Rendered as escaped paragraphs split on blank lines. Not a
  Markdown parser, and not tested against pathological whitespace.
- **Federation manifest.** Shape is generated and asserted, but no consumer exists.

## Partially implemented

- **Record model.** The envelope carries id, type, title, summary, notes, topics, related,
  relationship, next_steps, language, licence, visibility, review status, dates, AI and
  redistribution permissions, sources, evidence and review history. It does not yet carry
  authors, owning community, maintainer, source revision, content fingerprint, derivation
  history or publication status.
- **Source registry.** `config/sources.json` is listed by `sources` but not consumed by any
  discovery process.
- **Governance.** Expanded beyond the original stub, but review requirements and evidence
  rules are still prose without machine enforcement.

## Proposed, not implemented

Discovery and change detection, AI provider abstraction, disagreement records as linked
objects, practice evolution, weekly reflection, feeds, Mastodon, MCP, template extraction,
software synchronisation, Slack and GitLab adapters. `config/network.json` remains an
unused subscription placeholder.

## Deferred, with reasons

| Deferred item | Reason |
|---|---|
| Fetching titles or metadata for a captured URL | Requires network access, timeouts, size limits and redirect rules; shipping it without those would create an SSRF and content-handling surface. |
| Content fingerprint and source revision | Only meaningful once a fetcher exists. Recording a hash of a URL would look like provenance without being provenance. |
| Approving further seed records | The 15 pending records were approved on 2026-11-29; new records start `pending` and are published only after review. |
| Markdown rendering of `notes` | Needs a tested sanitiser; escaped paragraphs are safe today. |
| Per-type pages and stable filtered URLs | The no-JS type sections cover browsing; filtered URLs need a URL design decision. |

## Decisions requiring review

1. **Resolved 2026-11-29.** All 15 pending public records were approved by the maintainer
   after source verification (every URL returned 200 and every summary matched the live
   project description). Each approval is recorded in that record's `review_history`, with
   a note stating that the licence remains unknown where it was not recorded. Additions
   after this point go through `draft`/`promote` and start as `pending` again.
2. **Licensing is undecided.** `config/node.json` records that honestly, and the federation
   manifest reports `"licence": "unknown"`. No licence was invented.
3. **`reviewer` defaults to `unknown`.** Set `OLN_REVIEWER` or pass `--reviewer` so the
   review history names a person.
4. **The nine health records were approved on 2026-11-29** at the maintainer's instruction.
   Each review note records the link check from that day (77 ok, 5 blocked, 4 unreachable,
   0 not-found) and names the blocked or unreachable sources per record. Blocked responses
   are bot filters, not evidence that a page is gone.

## Added after Phase 1: conference capture workflow

| Deliverable | Where | Test |
|---|---|---|
| Local drafts (plain text, gitignored) and `draft`/`drafts` commands | `core/notes.py`, `core/cli.py` | `tests/test_notes.py` |
| `promote` condenses a draft; never copies the body | `core/notes.py` | `tests/test_notes.py` |
| `drift` reports draft/record divergence in both directions | `core/notes.py` | `tests/test_notes.py` |
| Topic registry and `topics/` pages with stable URLs | `config/topics.json`, `core/build.py` | `tests/test_build.py` |
| Newest-first ordering within each type | `core/build.py` | `tests/test_build.py` |
| Two verified seed records (Drupal accessibility, Open Source Guides) | `knowledge/` | `python3 scripts/oln.py validate` |
| Bulk import with section matching, source de-duplication and persistent exclusions | `core/importer.py`, `core/cli.py` | `tests/test_import.py` (9 tests) |
| Link integrity check with conservative classification and per-record attribution | `core/links.py`, `core/cli.py` | `tests/test_links.py` (10 tests) |
| Weekly scheduled link check that reports through one issue, closing it on recovery | `.github/workflows/link-check.yml` | `workflow_dispatch` run created issue 1 |
| Environment-block exceptions so a network block is not reported as link rot | `config/link-check-exceptions.json` | `tests/test_links.py` |
| Blocked-domain policy (X, Grok, Grokipedia) enforced in validation, import and promotion | `core/model.py`, `core/validate.py`, `core/importer.py` | `tests/test_validate.py`, `tests/test_import.py`, `tests/test_notes.py` |
| Editorial maps for import ids, topics and summaries | `core/importer.py` | `tests/test_import.py` |
| Event registry, event pages and current-event defaults | `config/events.json`, `core/events.py`, `core/build.py` | `tests/test_events.py` |
| Bulk tagging of existing records to an event | `core/cli.py` | `tests/test_events.py` |
| Screenshot attachment with required alt text, dimensions and figure rendering | `core/media.py`, `core/cli.py` | `tests/test_events.py` |
| Flickr photo import: page metadata plus optional OCR into a private draft | `core/flickr.py`, `core/cli.py` | `tests/test_photo.py` (8 tests) |
| Photo triage: `--scan` and `--min-chars` so thin slides create no drafts | `core/cli.py` | `tests/test_photo.py` |
| An event can nominate a summary record, rendered first on its page | `core/events.py`, `core/build.py` | `tests/test_events.py` |

Total: 137 tests at the end of Phase 3 work. The two new seeds are `pending`, like the rest.

Still not implemented from the original Phase 1 list: nothing was removed, but the
contribution page, topic pages and draft workflow are not covered by an automated
accessibility test in CI; the axe results in this report were produced by hand.

## Phase 1 follow-ups

Found while auditing Phase 1 against the brief, after Phase 2 shipped.

Fixed now:

- The schema had drifted from the validator: `event` and `media` were validated but
  undocumented. Both are in `schemas/record.schema.json`, and a test now fails if any known
  field is missing from the schema.
- Rejection was not exposed as a command, although the status existed and ADR 0003 admitted
  the gap. `reject` now records the decision in `review_history` and keeps the record out of
  every build; a later `approve` adds a second entry rather than erasing the first.
- `examples/` was empty. It now holds a synthetic fixture and says plainly that it is not
  knowledge.
- `capture` printed "(pending, public)" without explaining that the file is committed to a
  public repository even before review. It now says so and points at `draft`.

Still open, and each needs a decision rather than more code:

| Item | Why it matters | Recommendation |
|---|---|---|
| `capture` writes public records by default | Fastest command at a conference also commits to the public repo | Make `draft` the default and require `--public`; this changes documented behaviour, so it needs a decision |
| Review is one record at a time | After a conference there may be 20 drafts | Add `review --event` and `approve --event` for batch review with one note |
| Search only filters the library page | Topic and event pages cannot be searched | Add a client-side filter to those pages, or adopt Pagefind if the library grows |
| No accessibility check in CI | axe is run by hand | Add a Playwright+axe job, or a dependency-free structural check (one `h1`, landmarks, skip-link target, labelled images) |
| `notes` is plain paragraphs | Long-form records cannot use links or lists | Add a tested sanitiser before rendering Markdown |

## Next slice

Source monitoring is now implemented — see `docs/PHASE-2.md`. The next step is to point
`github-file` entries at the few files that actually matter, so a repository's unrelated
activity does not create review noise, and to let a review link the record it should change.
