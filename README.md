# Mike Gifford's Open Learning Network (OLN)

Personal public node of the Open Learning Network: continuous, evidence-informed learning
about accessibility, Drupal, sustainability, open source and AI-assisted work.

Shared software is separated from node content so a generic template can be extracted
later. No mandatory AI provider, database or paid service: `python3` and a browser.

The node is a pilot. It does not claim to be a knowledge authority, a conformance system
or a bookmark manager. Its value is whether the records help someone understand a
difference in guidance, reproduce an experiment, or improve an upstream project.

## Engaging

- **Technical contributors:** [docs/ENGAGE.md](docs/ENGAGE.md) — the short version.
- **AI agents:** [AGENTS.md](AGENTS.md) — same rules, machine-facing.
- **Machine index:** [`/llms.txt`](https://mgifford.github.io/oln/llms.txt) — what to read first.
- **MCP:** `python3 scripts/oln_mcp.py` — read-only tools over approved public records;
  see [docs/MCP.md](docs/MCP.md).

## Start

Python 3.10+; from the repository root:

```sh
python3 -m unittest discover -s tests
python3 scripts/oln.py doctor
python3 scripts/oln.py build && python3 scripts/oln.py preview
python3 -m http.server 8000 --directory preview
```

Open http://localhost:8000. `preview/` includes pending public candidates and is local
only; never publish it. `site/` is built from approved public records and is deployed by
`.github/workflows/pages.yml`.

## Capture

```sh
python3 scripts/oln.py capture https://example.org/article --topic accessibility --why "Why it matters"
python3 scripts/oln.py capture https://example.org/link --public --why "Safe to publish as-is"
python3 scripts/oln.py question "When should unavailable controls stay focusable?"
python3 scripts/oln.py lesson "Deploying twice was needed" --outcome failed --summary "The first run failed on a stale cache."
python3 scripts/oln.py experiment "Compare two fixtures" --summary "Hypothesis: the fixture matters."
```

`capture` needs only a URL. It writes a **private draft** in `local/drafts/` (gitignored), or
a pending public record with `--public`. It refuses a duplicate of a recorded source or an
existing draft, and nothing is fetched from the network.

`question`, `lesson` and `experiment` record investigative and experiential knowledge.
`lesson` accepts `--outcome worked|failed|mixed|unknown`.

## Detail in private, claim in public

Detailed notes stay local (`local/drafts/`, gitignored) and are condensed into public
records. Promotion never copies the note: it requires a `public_summary` you write, so the
public record is a reduction rather than a duplicate.

```sh
python3 scripts/oln.py draft "Session: accessible forms in health services" \
  --source https://example.org/talk --topic health --topic accessibility
$EDITOR local/drafts/session-accessible-forms-in-health-services.md
python3 scripts/oln.py promote session-accessible-forms-in-health-services
python3 scripts/oln.py drift     # where a draft and its public record disagree
```

See `docs/WORKFLOW.md` for the draft format, the conference loop, and the rules for what
must not appear in a public summary.

## Updating a published record

An approved record is public. An import never rewrites it: new material is staged in
`knowledge/updates/<record-id>.json`, which is excluded from every page and export.

```sh
python3 scripts/oln.py import notes.md --dry-run   # shows what would be staged
python3 scripts/oln.py import notes.md             # stages it, record unchanged
python3 scripts/oln.py review                      # lists records and staged updates
python3 scripts/oln.py approve <id> --update       # applies, keeping the earlier history
python3 scripts/oln.py reject <id> --update        # discards, record unchanged
```

The staged file records the content hash it was prepared against. If the record has changed
since then, approval refuses and marks the update `stale`, so an update can never be applied
to a version it did not describe. A proposed update that would fail validation is not
written at all; the published record stays as it was.

Repeat imports are safe: staging the same source twice merges rather than duplicating, and a
source already staged is reported as staged rather than new.

## Importing a compilation

Long lists arrive as documents, often the same one twice. Import reconciles rather than
duplicates:

```sh
python3 scripts/oln.py import notes.md --prefix health --topic health --dry-run
python3 scripts/oln.py import notes.md --prefix health --topic health
```

Sections become records and each table row's annotation becomes that source's position.
Sections can be given exact ids, topics and written summaries, so the import does not leave
editorial work behind:

```sh
python3 scripts/oln.py import doc.md --prefix gov-oss \
  --ids-file ids.json --topics-file topics.json --summaries-file summaries.json
```

A section is matched to an existing record by title first, then by source overlap, so a
re-import updates instead of creating a second copy. A URL already recorded anywhere is
skipped; a URL in `config/import-exclusions.json` is never added and the report names it
along with the reason. A source that disappears from the document is reported, not
deleted. New records start `pending` with an auto-generated summary and a `next_steps`
reminder to rewrite it.

## Review and publish

```sh
python3 scripts/oln.py review            # list pending public records
python3 scripts/oln.py validate          # schema-level check of every record
python3 scripts/oln.py approve <id> --note "Checked source, licence and accuracy"
python3 scripts/oln.py reflect           # local review inventory
```

`approve` requires public visibility and a non-empty summary, appends a `review_history`
entry naming the reviewer (`$OLN_REVIEWER` or `--reviewer`), and supports `--yes` for
non-interactive use. It refuses records that fail validation.

Only records that are both `visibility: public` and `review_status: approved` reach
`site/`. Public export is an allowlist of fields, so an unlisted field never ships. That
filter is a safety net, not a confidentiality boundary: never commit private notes to this
public repository.

## Commands

| Command | Purpose |
|---|---|
| `build` / `preview` | Generate `site/` (approved public) or `preview/` (adds pending) |
| `capture` | Record a URL with minimal effort |
| `draft` / `drafts` | Start and list detailed local notes (never published) |
| `promote` | Condense a local draft into a pending public record |
| `drift` | Report divergence between a draft and its public record |
| `updates` | Show staged updates to published records |
| `import` | Import a curated Markdown compilation without duplicating sources |
| `build --audience` | Build for public, team or private scope |
| `check-links` | Check that recorded source URLs still resolve |
| `federate-export` | Write a peer bundle of approved public records |
| `federate-import` | Import a peer bundle as pending records with provenance |
| `federate-remove` | Remove the records imported from one peer |
| `annotate` | Add this node's own annotation to a record |
| `export-template` | Write a blank node without this node's content |
| `export-bookmarks` | Write sources as a standard bookmarks file for a link library |
| `import-bookmarks` | Create private drafts from a bookmarks export |
| `software-status` | Version, and shared files that differ from the recorded release |
| `software-update` | Compare with, and apply, a software release |
| `questions` | List research questions by lifecycle state |
| `question-status` | Move a question between open, testing, answered and abandoned |
| `event` | List events, or set the current one used for new records |
| `tag-event` | Attach existing records to an event |
| `attach` | Add a screenshot to a record, with required alt text |
| `photo` | Draft text from Flickr photos of slides (optional OCR) |
| `check-sources` | Detect the current revision of each tracked source |
| `review-source` | Record that a source revision has been reviewed |
| `changes` | Tracked sources that changed since their last review |
| `question`, `lesson`, `experiment` | Record investigative and experiential knowledge |
| `review` | List public records pending review (`--strict` exits 1) |
| `approve` | Record an approval decision with history |
| `reject` | Record a rejection, which keeps the record out of every build |
| `validate` | Report errors and warnings for every record |
| `sources` | List the configured source registry (registry only) |
| `doctor` | Counts, validation summary and peer configuration |
| `reflect` | Print a review inventory, not a change report |

All commands accept `--root <dir>` to operate on another node directory.

## Architecture and ownership

```
core/       shared software (model, validation, build, CLI)
scripts/    thin entry points and the build wrapper
schemas/    the record contract
tests/      software tests
docs/       shared documentation and decision records
config/     this node's identity, sources, topics, network, ownership map
knowledge/  this node's published records
governance/ this node's rules
media/      screenshots attached to records (served from this site)
local/      detailed private notes and drafts (gitignored, never deployed)
```

`config/ownership.json` records the shared/node split. `core/` contains no owner,
repository or domain names: every node-specific value comes from `config/node.json`, which
is why the test suite can build a different node from a copied config.

Records use a small common envelope with type-specific extensions; see
`schemas/record.schema.json`. Unknown fields are reported as warnings and never exported.
Absent metadata means unknown. Dates, authors and licences are never guessed.

## Events

A record can name the event it came from, so an idea can be traced to the room it was heard
in rather than to a memory of a week.

```sh
python3 scripts/oln.py event                 # list; * marks the current event
python3 scripts/oln.py event gdhf-2026       # new captures and drafts use this event
python3 scripts/oln.py tag-event ehrcon26 health-clinical-systems health-us-federal-ehr
```

An event can nominate one record as its summary, which renders first on the event page with
the other records below:

```sh
python3 scripts/oln.py event ehrcon26 --summary ehrcon26-takeaways
```

Events live in `config/events.json`. Each gets a page at `events/<id>.html`, and a record's
metadata links to its event page. The current event is used automatically by `capture`,
`draft`, `question`, `lesson`, `experiment` and `import`, so at a conference the flag is not
repeated.

## Screenshots

```sh
python3 scripts/oln.py attach health-interoperability slide.png \
  --alt "Slide listing four FHIR profiling requirements" \
  --caption "Opening slide" --credit "GDHF 2026 session"
```

Alt text is required and the command refuses to run without it. Images are copied into
`media/<record-id>/`, width and height are read from the file header so the page does not
jump while loading, and the site renders a `<figure>` with caption and credit. Review every
image for personal data before approval: names, faces, patient banners, browser profiles.

## Photos of slides

```sh
python3 scripts/oln.py photo https://www.flickr.com/photos/mgifford/55551774395/ \
  --event ehrcon26 --topic health
```

No Flickr API key: the public photo page already publishes the image, description and date.
If `tesseract` is installed, the slide text is read and placed in the draft; without it the
draft is still created with the link and description, and the command says so.

The output is a **local draft**, never a record. OCR on a 1024px conference photograph
catches headings and misses body text, and it will happily transcribe a name badge, so a
person condenses it before anything is published.

Most slides carry little worth keeping, so triage before drafting:

```sh
python3 scripts/oln.py photo <url> --scan          # read and report, create nothing
python3 scripts/oln.py photo <url> --min-chars 80  # skip slides with thin text
```

Draft only the slides that say something. A good one becomes a record whose summary says
what the slide argued, with the photo as its source.

## Tracked sources

`config/sources.json` registers the upstream projects this node watches. Detection is
deterministic and separate from review:

```sh
python3 scripts/oln.py sources          # registry and state
python3 scripts/oln.py check-sources    # fetch current revisions (--dry-run to preview)
python3 scripts/oln.py changes          # what changed since the last review
python3 scripts/oln.py review-source accessibility-trusted-sources \
  --record accessibility-md --note "Registry changed; record checked"
```

A repository is tracked by its latest commit SHA, a file by the latest commit that touched
that path, a web page by its ETag (or a content hash when the server sends none). Busy
repositories are tracked at file level, because a repository revision changes on any push.
A review names the records it affects, and the change report shows them. Detected revisions live in `reports/source-state.json`; a
reviewed revision is recorded separately and is never silently replaced. Changing a source
creates a review task, never a record: nothing is imported automatically.

When a source's revision changes, the check prints a **bounded diff** for GitHub sources — the
changed files with additions, deletions and patch text, capped at eight files and about 3,500
characters. Web pages are reported as changed without a diff, because their content is not
stored and guessing would be worse than saying so. `--no-diff` skips the extra request.

`.github/workflows/source-check.yml` runs the same check weekly and keeps one issue current,
closing it when every source is back at its reviewed revision. The issue carries the diff.

## Checking links

A record claims a source. If the source has moved, the record is weaker than it looks:

```sh
python3 scripts/oln.py check-links --include-blocked
python3 scripts/oln.py check-links --record health-clinical-systems --json local/links.json
```

Only `broken` (4xx), `error` (5xx) and `unreachable` (DNS/TLS/timeout) count as failures
and set a non-zero exit code. `blocked` (401/403/429) is advisory, because a check that
treats every bot filter as link rot gets ignored within a week. Nothing is edited
automatically: a person decides whether to replace a link, drop the claim, or accept that
the page is gone.

`.github/workflows/link-check.yml` runs the same check weekly. It opens one issue when a
source stops resolving, updates that issue while it stays broken, and closes it when
everything resolves again. It does not fail the build for blocked responses.

A URL that cannot be reached from any check environment is recorded in
`config/link-check-exceptions.json` with a reason, so an environment-specific block does not
produce a weekly false alarm. The entry names when it was added and what to recheck.

## Questions, experiments and reflection

A question has a life beyond publication:

```sh
python3 scripts/oln.py questions --status open
python3 scripts/oln.py question-status disabled-controls-question testing
```

`question_status` is `open`, `testing`, `answered` or `abandoned`, and is separate from
`review_status`. Changing it on a published question is staged and reviewed like any other
change.

An experiment names the question it investigates and records the parts needed to judge it:
`hypothesis`, `method`, `expected`, `observed`, `limitations` and a `result` of `supported`,
`refuted`, `inconclusive` or `incomplete`.

```sh
python3 scripts/oln.py experiment "Automated checks on the generated site" \
  --question oln-automated-checks-question \
  --method "axe-core 4.10.2 in Chromium against the built site" \
  --observed "0 violations on four pages" --result supported
```

`reflect` prints a deterministic inventory since a date — captured and updated records,
staged updates, open questions, incomplete experiments, changed sources, unpromoted drafts:

```sh
python3 scripts/oln.py reflect --since 2026-11-22 --write reports/reflections/2026-11-29.md
```

It says in its own output that it is an inventory, not an interpretation. It does not
summarise, and it does not claim anything was learned.

## Audiences

`visibility` is a scope, and the build enforces it:

| Scope | Included in |
|---|---|
| `public` | `site/` and every larger audience |
| `team` | `build --audience team` (and private) only |
| `private` | `build --audience private` only |

```sh
python3 scripts/oln.py build                        # site/, public only
python3 scripts/oln.py build --audience team        # local/build/team/
python3 scripts/oln.py build --audience private     # local/build/private/
```

Team and private builds default to `local/build/<audience>/`, are never deployed, and the
build refuses to write them into `site/`. Only the public build writes a federation manifest.
A non-public record committed to this public repository produces a validation warning: the
repository is the confidentiality boundary, not the build.

## Federation

A prototype, not a network: two nodes exchange a bundle directory.

```sh
python3 scripts/oln.py federate-export --out /tmp/oln-bundle
python3 scripts/oln.py federate-import /tmp/oln-bundle --dry-run
python3 scripts/oln.py federate-import /tmp/oln-bundle
```

A bundle is a versioned manifest plus the approved public records, with a hash that covers the
records. Import checks the version and hash, validates every record, applies the blocked-domain
and contact rules, and lands each record as a **pending** proposal with an `origin` block.
Import cannot publish anything. Local ids are never overwritten, and annotations are local:
this node's reading is added with `annotate`, never merged into the peer's text.

A peer's annotations arrive as **readings**, never merged into this node's own annotations:

```sh
python3 scripts/oln.py annotate <record-id> --body "Our reading" --by "Maintainer"
python3 scripts/oln.py reconcile <record-id> open --note "A reads this as X; we read it as Y"
python3 scripts/oln.py reconcile <record-id> converged --note "Agreed on one reading"
python3 scripts/oln.py annotations
```

`reconciliation` is `open`, `converged` or `accepted-divergence`; anything but `open` needs a
note. A difference can be recorded against one claim instead of the whole record:

```sh
python3 scripts/oln.py reconcile <record-id> open --claim <claim-id> --note "Nodes differ here"
``` Every difference is listed at `/disagreements.html`, so a reader can find them without
reading the whole library. Differences are allowed to exist, are visible on the page, and are expected to converge —
`accepted-divergence` is a deliberate end state with a reason, not a silent one. Annotating or
reconciling a published record stages a reviewable update.

See `docs/FEDERATION.md` for the guarantees and the limits.

## Writing about Indigenous peoples

`docs/TERMINOLOGY.md` sets the wording for this node's own voice: **Indigenous** by default,
Inuit rather than Eskimo, Inuktut or Inuktitut for the language, and "Tribal" only for US
Tribal Nations as legal entities. Source titles are quoted as written; summaries and positions
follow the guidance. Validation warns on terms worth reviewing, and imports report terminology
found in the document.

## AI assistance

Records may be drafted with a model, and the record says so:

```json
"assisted_by": [{"tool": "DeepSeek Harness", "model": "deepseek-flash", "role": "drafting"}]
```

The page shows "AI-assisted", a person reviews and approves, and a model may not supply
evidence or approve anything. `python3 scripts/oln.py share <record-id>` prints a Slack-ready
summary, link and verification caveat.

## Sources and their identity

Every source gets a stable id derived from its normalised URL, so two records citing the same
document share the id while keeping their own title and position:

```sh
python3 -c "from core.model import source_id; print(source_id('https://Example.org/a/#x'))"
# src-b5b10dd042
```

`site/sources.json` is the catalogue of unique sources with the records that cite them, and
`/sources.html` is the readable version. Peer bundles include the catalogue, and an import
reports which of the peer's sources this node already cites.

## Verification

Approval and verification are different questions. `review_status` records that a person
allowed the text to be published; `verification` records how far the claim itself was checked
(`unverified`, `partially-verified`, `verified`). Anything above `unverified` requires at least
one evidence item and a note saying what was and was not checked.

```json
"verification": "partially-verified",
"verification_note": "The specification was read; no deployment was tested.",
"evidence": [{"url": "...", "type": "standard", "stance": "supports",
              "summary": "Defines the behaviour.", "limitations": "Not a deployment test.",
              "visibility": "public", "review_status": "approved"}]
```

Evidence types are closed: `standard`, `research`, `primary-documentation`,
`professional-assessment`, `lived-experience`, `practice-guidance`, `manual-at-test`,
`automated-test`, `experiment`. Stances are `supports`, `challenges`, `informs`. The site
renders each item with its stance and limitation, and an unverified record says plainly that
approval is not verification.

### Claims

A record can name the specific assertions it makes, and evidence can attach to one:

```json
"claims": [
  {"id": "wcag-target", "text": "Drupal core targets WCAG 2.2 AA and ATAG 2.0."},
  {"id": "site-not-automatic", "text": "A finished site is not automatically accessible."}
],
"evidence": [{"url": "...", "type": "primary-documentation", "stance": "supports",
              "claim": "wcag-target", "summary": "...", "limitations": "..."}]
```

The site renders each claim with its own evidence; evidence without a claim is shown under
"Other evidence". A claim reference that does not exist is a validation error.

## Evidence and disagreement

Keep source positions separate. Record context, contradictory evidence and unresolved
questions. Lived experience and accessibility professionals are central; automated tools
do not establish usability or conformance. Use versioned fixtures and tool versions when
recording experiments. Do not publish participant identities without consent.

See `governance/GOVERNANCE.md` for the node's rules, `docs/CHARTER.md` for what the project
is for, and `docs/STATUS.md` for what is actually implemented.

## Documentation

- `docs/CHARTER.md` — purpose, non-goals, learning loop, deployment contexts
- `docs/PRINCIPLES.md` — the commitments and what each forbids
- `docs/STATUS.md` — measured state and capability maturity (the only such claims)
- `docs/WORKFLOW.md` — capture privately, condense into a public record
- `docs/INTEROPERABILITY.md` — projects to reuse, reference or not duplicate
- `docs/adr/` — architecture decision records
- `docs/audit/` — the November 2026 audit
- `docs/archive/` — superseded phase documents, not maintained

## Publish

Push `main` to `mgifford/oln`. Pages deploys from GitHub Actions (Settings > Pages,
Source: GitHub Actions). Adjust `config/node.json` when using another name or repository.
Do not publish `preview/`.

## Licensing

Software in this repository is licensed under the **GNU Affero General Public License,
version 3 only** (`AGPL-3.0-only`). See `LICENSE`.

Knowledge content — the records in `knowledge/`, their annotations, and the compiled
descriptions — is licensed under **Creative Commons Attribution-ShareAlike 4.0
International** (`CC-BY-SA-4.0`). See `LICENSE-CONTENT`. Attribution: name this node and link
to the record's public URL. If you remix or build on the content, share alike.

The content licence covers original text written for this node. It does not cover linked
third-party sources, which keep their own licences, and it does not grant rights to quote
material from them.

Sources linked from records keep their own licences; a record's `licence` field describes the
described content, not this repository.

## Exporting a template

```sh
python3 scripts/oln.py export-template --out ../open-learning-network
```

The exported node contains the software, schemas, tests, example fixtures, workflows and
reusable documentation, with a blank identity, no events, no topics, no sources and no peers.
It excludes knowledge, reports, media, local drafts, this node's status and decision records.
It must pass its own test suite, validate and build — the test suite enforces that.

See ADR 0012 for what is included and what a template deliberately does not do.

## Updating the software

The template writes a `release.json` manifest (version plus a hash per shared file), so a node
can take software fixes without touching its knowledge:

```sh
python3 scripts/oln.py software-status
python3 scripts/oln.py software-update --from ../oln-release          # dry run
python3 scripts/oln.py software-update --from ../oln-release --apply  # writes
```

Only shared paths are written. Knowledge, configuration, governance, reports, media, local
drafts, the charter, status and ADRs are protected even if a release lists them. Every file is
hash-checked, a broken release is refused as a whole, and replaced files are backed up under
`local/backup/` first. See ADR 0014.

## Limitations

Local drafts are not synchronised with any other repository, including the private
`ai-home`; move text deliberately. No discovery, change detection, AI providers, MCP, feeds,
Slack, Mastodon or GitLab adapters yet; `config/sources.json` and `config/network.json` are configuration without
consumers. No content fetcher, so no source revision or content fingerprint yet. No
Markdown renderer: `notes` renders as escaped paragraphs. Software and content licensing
remain undecided; the federation manifest reports `unknown` rather than inventing one.
`photo` needs `tesseract` for OCR and degrades without it; every other command runs on a
stock Python install. No security audit and no manual accessibility audit have been performed. Automated
accessibility checks pass; that is not a conformance claim.
