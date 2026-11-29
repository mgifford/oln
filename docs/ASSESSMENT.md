# OLN implementation assessment

Status of the `mgifford/oln` node as inspected on 2026-11-29, before Phase 1 work.
Method: read every source file, ran the documented commands, checked every recorded
source URL over the network, and scanned the generated pages with axe-core 4.10.2.

Evidence for each claim is a command or file that a reader can re-run.

## 1. What works today

| Capability | Evidence | Notes |
|---|---|---|
| Static build from knowledge records | `python3 scripts/oln.py build` produces `site/index.html`, `site/resources.json`, `site/federation.json` | Deterministic; no network, no database. |
| Local preview including pending candidates | `python3 scripts/oln.py preview` → `preview/index.html` (14 records) | Preview never writes JSON feeds and is never published. |
| Public-export filtering | `site/` contains 1 approved record; `preview/` contains 14 | Private and pending records are excluded by `records()` in [core/build.py](../core/build.py). |
| Unit tests | `python3 -m unittest discover -s tests` → 2 tests pass | Covers private/pending sentinels. |
| Record capture | `python3 scripts/oln.py capture <id> <url> <title>` | Requires a hand-written ID, URL and title. |
| Approval gate | `python3 scripts/oln.py approve <id>` | Requires public visibility plus a non-empty summary, then interactive `yes`. |
| Doctor summary | `python3 scripts/oln.py doctor` → 1 approved, 14 public candidates, 0 peers | Counts only. |
| GitHub Pages deployment | `.github/workflows/pages.yml`; live at https://mgifford.github.io/oln/ | Enabled with `build_type=workflow` on 2026-11-29. |
| Contribution entry point | `.github/ISSUE_TEMPLATE/resource.yml` | Issue form accepts a URL and free text. |

Source verification performed for this assessment: all 13 seeded source URLs returned
HTTP 200, and each provisional summary matches the project's live description. The two
URLs cited by the approved `disabled-controls-question` record also return 200.

Accessibility of the generated page at review time: axe-core reports 0 violations in
light and dark colour schemes (34 rules passing), no horizontal scroll at 320 px width,
and the skip link moves focus to `<main>` after the Phase 1 fixes.

## 2. Partially implemented

| Area | What exists | What is missing |
|---|---|---|
| Knowledge model | 10 fields in practice: id, type, title, summary, topics, relationship, next_steps, review_status, visibility, sources, evidence | No authors, dates, licence, language, source revision, fingerprint, related records, AI permissions, redistribution permissions. |
| Source registry | `config/sources.json` lists 13 enabled sources | Nothing reads it. No `sources` command, no trust classification, no cadence, no last-checked revision. |
| Federation | `federation.json` with schema_version, id, name, resources | No maintainers, canonical repository, website, licensing, sharing policy or feed list. `config/network.json` peers are unused and empty. |
| Validation | Implicit checks inside `records()` for the subset being exported | No schema file, no `validate` command, no diagnostics for records that are skipped as private or pending. |
| Review workflow | `review_status` string; `approve`; `reflect` inventory | No review history, reviewer, review date, or recorded reason. Status is overwritten in place. |
| Ownership boundary | `config/ownership.json` lists shared and node paths | Nothing enforces it; no template extraction. |
| Governance | 7-line `governance/GOVERNANCE.md` | No contribution policy, review requirements, evidence rules, AI rules, federation policy or retention rules, despite the brief requiring them. |
| CLI | 7 commands | No `question`, `lesson`, `experiment`, `review`, `validate`, `sources`, `discover`, `export-template`. No dry-run. `scripts/oln.py` runs `argparse` at import, so the CLI cannot be unit tested in-process. |

## 3. Documented but not implemented

`schemas/` and `examples/` exist but are **empty**; `adapters/`, `templates/`,
`branding/` and `reports/` do not exist. The README's ownership section, the
"capture ... then edit the JSON" workflow, and the `reports/` reference therefore
describe intentions, not functioning code. There is no discovery, change detection,
AI provider layer, MCP server, feed, weekly reflection, Mastodon publishing, template
extraction or software-sync mechanism. `README.md` correctly labels most of these as
limitations.

## 4. Architectural weaknesses

1. **One-file renderer.** `core/build.py` holds data loading, export filtering, HTML,
   CSS and JavaScript in a 15-line expression. Presentation cannot vary per node
   without editing software, which contradicts the ownership boundary.
2. **Hardcoded node identity in software.** `build.py` falls back to
   `https://github.com/mgifford/oln` and fixes the headings "Knowledge library" and
   "Propose a contribution" in code. Reusable software must not assume this node.
3. **Silent data loss.** `records()` projects an allowlist of fields into the export.
   That is the right direction for safety, but unknown or newly added fields vanish
   without a warning, and no validator reports it.
4. **No stable knowledge identity beyond a slug.** `id` doubles as the HTML anchor and
   the lookup key; there is no content fingerprint or source revision, so change
   detection cannot be added cleanly later.
5. **Status as a single mutable string.** `pending` → `approved` erases who approved
   what, when, and on what evidence, which the governance text requires.
6. **No provenance separation.** Source claims, maintainer annotation and (future) AI
   interpretation are all prose in `summary`; the model cannot represent disagreement
   even though it is a stated core requirement.
7. **Tests exercise rendering, not the safety boundary directly.** The sentinel test
   checks output text, but there is no test that hostile input is escaped, that IDs are
   rejected, or that duplicate IDs fail.
8. **Single-commit history.** The initial import was squashed, so there is no reviewable
   history for the pre-existing code.

## 5. Security and privacy limitations

Verified strengths: every interpolation is escaped with `html.escape`; `safe_url()`
restricts links to `http`/`https` with a hostname, so `javascript:` URLs cannot reach
`href`; record IDs are validated against `[a-z0-9][a-z0-9-]*` and duplicates raise; the
export is built from an explicit field allowlist; no secrets, tokens or `.env` files are
tracked; `site/`, `preview/`, `.env` and `local/` are gitignored.

Limitations to address:

1. **Public repository is the confidentiality boundary.** Nothing prevents a committed
   record from containing private notes in `summary`, `next_steps` or `position`. The
   README says so; no check enforces it.
2. **No content-size, timeout or redirect policy** for future fetchers. Not exploitable
   today because nothing fetches remote content, but it must exist before discovery.
3. **No integrity check on external links** beyond manual verification; a link can rot
   while the record claims to be reviewed.
4. **Approval is interactive only**, so automated review cannot record a decision
   without a pseudo-terminal.
5. **No AI provider layer**, therefore no enforceable rule that restricted records are
   never sent to an unapproved provider. The `ai` config block is currently decorative.

## 6. Missing tests

- Hostile input: `<script>`, quotes, `javascript:` URLs, path traversal in IDs.
- Invalid or duplicate record IDs; malformed JSON.
- `validate` diagnostics (once it exists).
- Capture de-duplication and canonical URL normalisation.
- Federation manifest shape and the absence of private metadata.
- CLI exit codes and non-interactive approval.
- Accessibility regression: no axe run in CI.

## 7. Reuse opportunities

Do not rebuild what already exists:

- **ACCESSIBILITY.md** for the accessibility guidance OLN itself must satisfy.
- **accessibility-skills** for its reviewed-upstream synchronization model, which OLN's
  source monitoring should mirror rather than invent.
- **axe-core, Playwright, Guidepup** for evidence, referenced by version.
- **open-scans and vital-core** for published scan evidence instead of a new scanner.
- **Agent Skills specification** for any skills catalog, without a competing installer.
- **GitHub Issue Forms** as the contribution channel, which avoids repository write
  credentials in client-side code.

`docs/INTEROPERABILITY.md` records the per-project licence and maintenance findings.

## 8. Phase 1 scope chosen from this assessment

Implemented in this phase (see `docs/PHASE-1.md`): schema plus dependency-free
validator, `validate`/`review`/`sources`/`question`/`lesson`/`experiment` commands,
URL-only capture with de-duplication, review history, no-JS sections on the site,
an accessible contribution page with a pre-filled issue link and bookmarklet, removal of
node-specific defaults from reusable code, and tests for the security boundaries.

Deliberately deferred: discovery, change detection, AI providers, federation imports,
MCP, feeds, weekly reflection, template extraction. Each is listed with its blocking
reason in `docs/PHASE-1.md`.
