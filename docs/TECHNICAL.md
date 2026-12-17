# Open Learning Network: Technical guide

[Project README](../README.md) | [Charter](CHARTER.md) | [Principles](PRINCIPLES.md) | [Status](STATUS.md)

This guide is for developers, node administrators and maintainers. People contributing knowledge should not need Python, Git or an AI agent. See [Engagement](ENGAGE.md) for participation and [Workflow](WORKFLOW.md) for editorial procedures.

## Architecture and boundaries

OLN is a static, Git-backed knowledge system. Python generates HTML and machine-readable exports from structured records. Each node controls its own content, governance, source registry and sharing decisions. No database, runtime AI provider or always-on application server is required for the core workflow.

```mermaid
flowchart TD
    accTitle: How knowledge moves through an OLN node
    accDescr {
      Jane and her AI, Bob and his AI, and Alex without AI all feed capture and contribution.
      Contributions become local drafts and pending proposals, which go to human review.
      Tracked sources and skills also inform that review. Review produces node-owned knowledge,
      published as an approved public website and JSON. That output feeds a read-only local MCP
      server and a public federation bundle. A peer reviews the bundle independently, producing
      peer knowledge and annotations. Separately, a shared software release updates the node software.
    }
    J[Jane and her AI] --> C[Capture and contribution]
    B[Bob and his AI] --> C
    A[Alex without AI] --> C
    C --> D[Local drafts and pending proposals]
    D --> R[Human review]
    R --> K[Node-owned knowledge]
    S[Tracked sources and skills] --> R
    K --> P[Approved public website and JSON]
    P --> M[Read-only local MCP]
    P --> F[Public federation bundle]
    F --> N[Independent peer review]
    N --> O[Peer knowledge and annotations]
    U[Shared software release] --> T[Node software]
```

The diagram describes the logical architecture, not a live multi-user service. Human and AI contributions use the available CLI, files, issues and pull requests; a unified contribution interface is not yet implemented.

| Path | Responsibility |
|---|---|
| `core/` | Shared model, validation, build, CLI, source checks, federation and synchronization |
| `scripts/` | CLI, build and MCP entry points |
| `schemas/` | Record contract |
| `tests/`, `examples/` | Software tests and synthetic fixtures |
| `config/` | Node identity, topics, sources, events, network and ownership |
| `knowledge/` | Node records and staged updates |
| `governance/` | Node-specific rules |
| `media/` | Record attachments |
| `reports/` | Source state and reports |
| `local/` | Gitignored drafts, private builds and backups |
| `docs/` | Operational guidance, status and architecture decisions |

## Install and validate

Python 3.9 or later and Git are required; the test suite runs on 3.9 and 3.12 in CI, and
3.12 is recommended. Commands below work in a POSIX shell, including macOS zsh. Tesseract is
optional for slide OCR.

```sh
git clone https://github.com/mgifford/oln.git
cd oln
python3 -m unittest discover -s tests -b
python3 scripts/oln.py doctor
python3 scripts/oln.py validate
python3 scripts/oln.py --help
```

Run these checks on the revision you intend to deploy. Do not rely on historical test counts in documentation.

## Create an independent node

Use a fork to contribute software or work with this public collection. Use a blank export to establish a separate community. A fork retains existing content and Git history.

```sh
python3 scripts/oln.py export-template --out ../my-oln
cd ../my-oln
python3 -m unittest discover -s tests -b
python3 scripts/oln.py doctor
```

Edit `config/node.json` (identity, description, repository and base URL), `config/topics.json`, `config/sources.json`, `config/events.json`, `config/collections.json` (external collections; see `docs/EXTERNAL-COLLECTIONS.md`), `config/network.json`, and `governance/GOVERNANCE.md`. Review the generated charter and content licence. Do not assume network configuration establishes live subscriptions.

Create a new repository with the desired visibility before pushing. Do not copy personal knowledge, reports, credentials or drafts. Review generated workflows and disable public deployment for a private node until hosting and access controls are established.

The export is a working template directory, not a separately maintained upstream template repository. See [ADR 0012](adr/0012-template-extraction.md).

## Build and serve

```sh
python3 scripts/oln.py build
python3 -m http.server 8000 --bind 127.0.0.1 --directory site
```

Open http://localhost:8000. Stop the server with Ctrl+C before starting another on the same port.

```sh
python3 scripts/oln.py preview
python3 -m http.server 8000 --bind 127.0.0.1 --directory preview
```

`site/` contains approved public records. `preview/` includes pending public candidates and must not be deployed. Team and private builds are separate:

```sh
python3 scripts/oln.py build --audience team
python3 scripts/oln.py build --audience private
```

These default to `local/build/team/` and `local/build/private/`. Audience filtering is not authentication. Git repository visibility, hosting permissions and credentials establish confidentiality boundaries.

For public GitHub Pages, configure Settings > Pages > Source: GitHub Actions and review `.github/workflows/pages.yml`. Private repositories do not automatically produce private Pages sites. Consult [GitHub's private Pages documentation](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/about-privately-published-github-pages-sites). GitLab hosting is a portability objective; a GitLab CI adapter is not supplied.

## Capture, review and maintain records

```sh
python3 scripts/oln.py capture https://example.org/article --topic accessibility --why 'Relevant to a research question'
python3 scripts/oln.py draft 'Accessible forms in health services' --source https://example.org/talk --topic accessibility
```

Edit the generated local draft, supply a deliberate `public_summary`, then promote it using its generated identifier. Do not copy confidential working notes into public records.

```sh
python3 scripts/oln.py promote accessible-forms-in-health-services
python3 scripts/oln.py drift
python3 scripts/oln.py review
python3 scripts/oln.py validate
```

For a resource already suitable for public review, `capture --public` creates a pending record. To approve, substitute the actual record identifier:

```sh
python3 scripts/oln.py approve RECORD_ID --note 'Reviewed source and publication suitability'
```

Approval is a human editorial decision, not verification. Review history identifies the reviewer (`OLN_REVIEWER` or `--reviewer`). Never delegate approval to a model.

### Compilation and bookmark imports

```sh
python3 scripts/oln.py import notes.md --prefix research --topic accessibility --dry-run
python3 scripts/oln.py import notes.md --prefix research --topic accessibility
python3 scripts/oln.py updates
```

Imports reconcile existing records and stage changes to published records rather than silently replacing them. Review duplicate-source handling: a repeated URL can still carry a valuable independent interpretation. Use `config/import-exclusions.json` for deliberate exclusions. Removed sources are reported rather than automatically deleted.

```sh
python3 scripts/oln.py approve RECORD_ID --update
# Alternatively, reject the staged update.
python3 scripts/oln.py reject RECORD_ID --update
```

Staged updates carry a base content hash; stale updates require renewed review. `export-bookmarks` and `import-bookmarks` provide a standard bookmarks-file handoff; consult their `--help` for arguments. They are not a live bookmark-service integration.

### Events and media

```sh
python3 scripts/oln.py event
python3 scripts/oln.py event EVENT_ID
python3 scripts/oln.py tag-event EVENT_ID RECORD_ID
python3 scripts/oln.py event EVENT_ID --summary RECORD_ID
python3 scripts/oln.py attach RECORD_ID slide.png --alt 'Description of the relevant slide' --caption 'Session slide' --credit 'Presenter'
python3 scripts/oln.py photo PHOTO_URL --scan
```

Configure events before selecting them. Review media rights, personal information and alt text. Flickr slide processing can produce local drafts; OCR is optional and unreliable on small text. Do not publish raw OCR or participant information without review.

## Knowledge, evidence and disagreement

Use [the record schema](../schemas/record.schema.json) as the field reference. Records have stable identifiers, types, summaries, visibility and review state. Source identities derive from normalized URLs; positions and annotations retain context. Unknown metadata should remain unknown.

Claims can have their own identifiers and associated evidence. Evidence stances distinguish support, challenge and information. Verification (`unverified`, `partially-verified`, `verified`) is separate from publication approval; higher verification states require evidence and a note. Verification is a recorded judgement, not certification.

```sh
python3 scripts/oln.py question 'When should unavailable controls remain focusable?'
python3 scripts/oln.py lesson 'A stale cache invalidated the first run' --outcome failed --summary 'Record the conditions and the corrective action.'
python3 scripts/oln.py experiment 'Compare two fixtures' --summary 'Hypothesis: context changes the result.'
python3 scripts/oln.py questions --status open
python3 scripts/oln.py question-status QUESTION_ID testing
```

Record fixture revisions, environment, tool versions, method, expected and observed results, limitations and reproduction steps where available. Use evidence from real users and professionals appropriately; automated tools and simulated assistive technology cannot establish usability or conformance.

```sh
python3 scripts/oln.py annotate RECORD_ID --body 'Our interpretation and its context' --by 'Jane'
python3 scripts/oln.py reconcile RECORD_ID open --claim CLAIM_ID --note 'Bob and Jane interpret this claim differently.'
python3 scripts/oln.py annotations
```

Use `converged` or `accepted-divergence` only with a reason. Agreement is not mandatory. Claim-level reconciliation and the disagreements index exist; automatic discovery of contradictions across the entire corpus remains future work.

## Source monitoring and reflection

Configure scoped repositories, files and web pages in `config/sources.json`. Track specific files when whole-repository changes would be noisy.

```sh
python3 scripts/oln.py sources
python3 scripts/oln.py check-sources --dry-run
python3 scripts/oln.py check-sources
python3 scripts/oln.py changes
python3 scripts/oln.py review-source SOURCE_ID --record RECORD_ID --note 'Reviewed the detected revision'
python3 scripts/oln.py check-links --include-blocked
python3 scripts/oln.py reflect --since 2026-11-23 --write reports/reflections/example.md
```

GitHub checks can report bounded diffs; web checks use ETags or content hashes and do not provide equivalent diffs. Detected revisions and reviewed revisions are separate. Link availability does not establish correctness. A blocked HTTP response is advisory, not necessarily link rot.

Scheduled source and link checks maintain review issues. Reflection is a deterministic inventory, not a synthesis of what was learned. Review the report before sharing. Curated newsletter discovery, historical archive ingestion and semantic change analysis are proposed extensions, not existing general-purpose ingestion services.

## Typed sources and surfaces

A source is a citation by default. An optional `role` marks it as a surface of the project
itself: `repository`, `api`, `mcp`, `data`, `documentation` or `skills` (ADR 0018).

- `repository` means the project's **own** code home, never a dependency or a cited file.
- `api` and `mcp` point at an endpoint or the page documenting it. A role is a claim from the
  source, not a test of the endpoint: exercising it belongs in `evidence`, with a method.
- `skills` points at a directory where the project publishes skills. Per-skill detail is the
  inventory's job, not the record's.
- No role means a citation, so existing records are unchanged and valid.
- `validate` warns on an unknown role. `build` exports the role in `resources.json` and renders
  it as a label on the record card.
- `python3 scripts/oln.py surfaces [--json PATH]` reports coverage and gaps, and fetches
  nothing.

At 2026-12-03 seven approved projects name no `repository` and three skill records name no
`skills` (one more project is pending review); `surfaces` lists them. Assigning a role is a
reviewer decision, staged like any record change.

## Typed relations

`related` says two records belong together. `relations` says how (ADR 0020): eleven types
such as `implements`, `tested-against`, `extends`, `complements`, `overlaps` and `aligns-with`,
each pointing at a record (`target`) or an upstream identifier (`target_url`, with a label).

- `status` is `documented`, `proposed` or `hypothesis`. A documented relation names a claim in
  the same record that has supporting evidence, or validation fails.
- `version` and `observed` pin the relation to an upstream version and a date. `drafted_by`
  says whether a person or a model proposed it.
- By default the record is the subject. A map record can name another subject with
  `subject_url` and `subject_label` ("DHIS2 v41 tested against Digital Registries 23Q4"); the
  graph edge then starts at that source node, which the record cites.
- Relations are reviewed with their record. The card lists documented relations first and
  proposals under a "not a finding" heading. The graph shows each as an edge whose origin is its
  status.
- Other requested relationships already have homes: `related`, `supersedes`, claims, and source
  roles (`api`, `mcp`, `skills`, `repository`).

## Upstream inventories

Two on-demand commands record what an upstream community publishes (ADR 0021). Neither runs
in the build or on a schedule.

```sh
python3 scripts/oln.py repo-inventory --id govstack            # organisation endpoint, ETag
python3 scripts/oln.py repo-inventory --id govstack --method search
python3 scripts/oln.py mcp-probe https://specs.govstack.global/~gitbook/mcp
```

- `repo-inventory` reads `config/inventories.json` and writes `reports/repositories/<id>.json`:
  GitHub's own metadata with SPDX licences, a filing `kind` from local naming rules, an
  `activity` band from the last push, and what changed since the previous report. An unchanged
  listing leaves the file alone. Activity is not maturity; kind is not an upstream label.
- `mcp-probe` writes `reports/mcp/<host>.json`: protocol versions accepted, and the tools,
  resources and prompts listed. It never calls a tool. Descriptions are hashed, not copied, and
  tools not marked read-only are flagged.

## Offline review

`offline-pack` saves a copy of every source and evidence URL cited by pending records and
staged updates into `local/offline/` (gitignored), with an index page that links each record to
its copies. It is on demand and the only step that needs a network; nothing in the build reads
it. A refused request is recorded as not saved, with the reason, and is not retried under
another identity. Files over `--max-mb` (default 25) are skipped, and a rerun fetches only what
is missing. Everything else a reviewer needs runs offline. See [Reviewing on a flight](REVIEW-ON-FLIGHT.md).

```sh
python3 scripts/oln.py preview
python3 scripts/oln.py offline-pack            # or: offline-pack ID [ID ...]
```

## AI skills and collaborative learning

OLN is adjacent to `.ai`, not a replacement for local or organizational agent instructions. Jane and Bob may use different models and skills; Alex can contribute without AI. Shared knowledge must remain understandable to all three.

```mermaid
flowchart LR
    accTitle: How reviewed knowledge and skills improve each other
    accDescr: Reviewed knowledge feeds reusable skills and guidance, which support human and AI-assisted work. That work produces lessons and experiments, which go through evidence and human review. Review updates the reviewed knowledge and also produces upstream improvements, which feed back into the skills and guidance.
    K[Reviewed knowledge] --> S[Reusable skills and guidance]
    S --> W[Human and AI-assisted work]
    W --> L[Lessons and experiments]
    L --> E[Evidence and human review]
    E --> K
    E --> U[Upstream improvements]
    U --> S
```

### Existing integrations

- Structured skill and knowledge records, source references, claims, evidence and annotations.
- Source revision monitoring for selected upstream skill files.
- AI assistance disclosure through `assisted_by`.
- Read-only local MCP over approved public records.
- File-based exchange of reviewed public knowledge.

### Guidance sheets (implemented)

Each approved public record of type `skill` gets a rendered sheet and an index entry:

```
site/skills/index.html   human index with the provenance of each sheet
site/skills/index.json   machine index, kind guidance-sheet-index, installable: false
site/skills/<id>.html    one page per skill
site/skills/<id>.md      the same content as Markdown for a tool to read
```

A sheet names the upstream source, the licence recorded in `config/sources.json`, the revision
the guidance was read at, that source's own position, public and approved evidence, local
readings with the revision each responded to, and the record's content licence. An unpinned
revision is labelled unverified, and an empty evidence list is printed as empty. Validation
**warns** when a skill record names a source without `sources[].revision`; it does not block
publication, because an unpinned skill can still be useful and cannot honestly claim to
describe a version.

Nothing is installed, executed or mirrored, and no skill package format is invented here. Use
the Agent Skills specification for the skill itself and reference the canonical repository and
revision from the record (ADR 0017).

**Local adaptation.** Copy the Markdown sheet into your own guidance location and change it
there. Record the divergence as an annotation pinned to `on_revision`, and offer the
improvement upstream. A consumer's local copy is never overwritten. This is the same precedence
rule Fabric applies to custom patterns, adapted to a reviewed node.

**Review scaffold.** `python3 scripts/oln.py skill-review [--record ID]` writes a local
worksheet under `local/reviews/skills/` (gitignored): the record's current claims, the
upstream linked at the pinned revision, the tracked skill files at their revisions, the
questions to answer, and the exact staging command. The reading and the decision stay a
person's; the procedure and its open questions are in `docs/SKILL-REVIEW.md`.

**Skill inventory (on demand).** `python3 scripts/oln.py skill-inventory [--record ID]` reads
each approved `skill` record's pinned GitHub collection and writes `reports/skills/<id>.json`:
one row per `SKILL.md` with its front matter name, the publisher's own "use when" description,
licence, version, author, path and content hash. It never touches the build, and the report is a
catalogue, not an adoption: 64 skill files across three collections at the 2026-12-02 pins,
including nine zivtech names duplicated between `.agents/skills/` and `.claude/skills/`.
It needs the network and honours `GITHUB_TOKEN`; a recursive tree larger than the 256 KB default
is requested at 8 MB, and a tree GitHub marks truncated is an error rather than a partial
inventory. A missing front matter is recorded as such, not as a blank skill. Refresh the reports
and commit them after review, like `reports/source-state.json`.

**Fabric interop.** Fabric (MIT) reads a pattern from a directory containing `system.md`. To use
a sheet with it, copy the Markdown into a custom patterns directory:

```sh
mkdir -p ~/my-custom-patterns/oln-<id>
cp site/skills/<id>.md ~/my-custom-patterns/oln-<id>/system.md
fabric --pattern oln-<id> "your input"
```

Nothing in this node writes to a Fabric configuration, and the sheet is guidance, not a
prompt crafted for a model. The sheet is attributed to Fabric's render-don't-install
convention; Fabric has no per-pattern provenance or licence of its own.
The public version of this page, written for Fabric users and stating what is
not tested, is `docs/FABRIC.md`.

### Proposed skill interoperability

Use the [Agent Skills specification](https://agentskills.io/) rather than inventing a package format. Reference canonical repositories and revisions, preserve licences and attribution, and reuse their installation and evaluation tools. Do not automatically install or execute skills discovered through OLN.

Relevant upstream projects include [ACCESSIBILITY.md](https://github.com/mgifford/ACCESSIBILITY.md), [accessibility-skills](https://github.com/mgifford/accessibility-skills), [Mike Mai's Agent Skills](https://github.com/mikemai2awesome/agent-skills), [Zivtech Accessibility Skills](https://github.com/zivtech/accessibility-skills), and the [CivicActions AI Runbook](https://github.com/CivicActions/ai-runbook-jh).

Reuse the [accessibility-skills operating model](https://github.com/mgifford/accessibility-skills/blob/main/docs/OPERATING_MODEL.md) for independent review, synchronization and intentional divergence. Future skill records should link canonical skill identity and revision, task, applicable context, supporting knowledge, evaluation results and limitations. Compare specific claims and behaviors, not just names or model-generated scores.

Evaluation should record model/version, skill revision, prompt or task, fixture, tools, expected and observed behavior, failures, resource use and human review. Avoid answer-key leakage and unsupported generalizations. Prefer upstream contributions over duplicating maintained skills. Dedicated skill discovery and evaluation orchestration are not implemented; installation is deliberately absent (ADR 0017).

### Local MCP

```sh
python3 scripts/oln_mcp.py --root .
```

Example stdio client configuration (replace paths):

```json
{
  "mcpServers": {
    "oln": {
      "command": "python3",
      "args": ["/absolute/path/to/oln/scripts/oln_mcp.py", "--root", "/absolute/path/to/oln"]
    }
  }
}
```

Tools include `search_records`, `get_record`, `list_topics`, `list_sources`, `get_source`, and `get_manifest`. Search is substring-based. No write tools, authentication or network service is provided. See [MCP](MCP.md) and [AGENTS.md](../AGENTS.md). A model proposes changes through reviewed contribution workflows.

Browser models, local inference, Hugging Face and Cloudflare are potential optional enrichment adapters. They are not built-in runtime providers. External processing must be explicitly authorized; never expose credentials in browser code or send private data by default. Treat retrieved documents and skills as untrusted input.

## Knowledge graph (derived)

The graph is rebuilt from approved public records. It is not canonical: delete it and run the
command again. Suggestions are candidates, not relationships.

```sh
python3 scripts/oln.py graph build          # writes site/graph/
python3 scripts/oln.py graph stats
python3 scripts/oln.py graph suggest --limit 20
python3 scripts/oln.py graph path drupal-accessibility health-interoperability
```

`site/graph/manifest.json` carries the schema version, node id, counts, a content fingerprint,
a description of each edge type (`edge_types`, from `EDGE_TYPES` in `core/graph.py`) and
warnings. `nodes.json`, `edges.json`, `suggestions.json` and `metrics.json` follow. `build`
writes the graph too; `graph build` is for rebuilding it alone or writing elsewhere.

Structural edges (`references`, `cites`, `has-topic`, `asserts`, evidence, `investigates`,
`supersedes`) come from record fields. Suggestions use uncommon shared sources and non-generic
topics, keep their reasons, and are never rendered as facts. A topic marked `generic: true` in
`config/topics.json` (currently HTML, Sustainability, Testing and Procurement) never justifies a
suggestion on its own; a shared source or a narrow topic still does. There is no database, AI
provider or graph library.

Record cards in the knowledge library include a related-knowledge section: **Referenced by**,
**Shared sources** and, separately, **Suggested connections** with the reason and a "not a
finding" note. Topic and event pages stay focused on their own records. `/connections.html`
lists the same suggestions as a review queue; `/gaps.html` lists deterministic review
opportunities (records with no record edges, claims without their own evidence, questions
without experiments, experiments without questions, records with no shared source or topic,
tracked sources changed since review, and records with no tracked source).
All of it is plain HTML and works without JavaScript.

## Federation and software updates

These are independent operations.

```mermaid
flowchart TD
    accTitle: Software updates and knowledge exchange are separate
    accDescr: A trusted software release updates the software of Node A and Node B. Separately, Node A approved public knowledge goes into a versioned bundle, which arrives at Node B as pending proposals. Human review at Node B turns them into Node B knowledge and annotations.
    R[Trusted software release] --> A[Node A software]
    R --> B[Node B software]
    KA[Node A approved public knowledge] --> X[Versioned bundle]
    X --> Q[Node B pending proposals]
    Q --> H[Human review]
    H --> KB[Node B knowledge and annotations]
```

### Exchange knowledge

```sh
python3 scripts/oln.py federate-export --out /tmp/oln-bundle
# Run in the receiving node directory:
python3 scripts/oln.py federate-import /tmp/oln-bundle --dry-run
python3 scripts/oln.py federate-import /tmp/oln-bundle
python3 scripts/oln.py federate-remove PEER_ID --dry-run
```

Bundles include a manifest, records and source catalogue. Imports validate the record hash and schema, preserve origin, avoid overwriting local IDs and create pending proposals. Changed peer revisions need manual review. Local annotations and peer readings remain distinct. The hash is not sender authentication. No live subscriptions, authenticated private federation or automatic incremental synchronization are implemented. See [Federation](FEDERATION.md).

### Update software

Use a trusted local release directory generated by template export:

```sh
python3 scripts/oln.py software-status
python3 scripts/oln.py software-update --from ../oln-release
python3 scripts/oln.py software-update --from ../oln-release --apply
python3 -m unittest discover -s tests -b
python3 scripts/oln.py validate
```

Review the dry run and back up the node before applying. Shared files are hash-checked; node-owned knowledge, configuration, governance and reports are protected, and any other path a release lists (a git hook, an absolute path, a `..` path) is reported and ignored. Review changes to workflows and licensing files too. Hashes do not establish trust in a release publisher. See [ADR 0014](adr/0014-software-synchronisation.md).

## Public URLs, snapshots and discovery

The public build has one knowledge model and several representations. An approved record is
published as a canonical page at `records/<id>/`, a JSON object at `records/<id>/index.json`, a
Markdown document at `records/<id>/index.md`, and an entry in `records/index.json`. The older
`index.html#<id>` fragment remains, but it is not the citation URL.

`core/discovery.py` generates the machine-readable layer from `config/node.json`, the approved
rows, `VERSION` and `schemas/mcp-tools.json`:

- `sitemap.xml` — canonical pages only, with `lastmod` where a date is known.
- `server.json` — MCP Registry shape, generated only when `mcp_endpoint` and
  `discovery.server_name` are set.
- `server-card.json` — experimental MCP Server Card, same conditions.
- `discovery.json` — an OLN project convention linking website, data, MCP and snapshot; it is
  not an accepted standard.
- `mcp.json`, `api/index.json`, `topics.json`, `changes.json`, `snapshot.json`,
  `records/index.json`.

The snapshot id is `resources_sha256[:12] + '.' + graph_fingerprint[:12]`. It is derived, not
invented, and appears in `federation.json`, `snapshot.json`, record citations and MCP
`get_record` results. The build is deterministic; it does not write a wall-clock timestamp.

JSON-LD is generated from the same rows: `WebSite`/`CollectionPage` on the homepage,
`Article`/`BreadcrumbList` on records, `CollectionPage` on topic and source indexes, and
`WebAPI`/`Dataset` on the API page. Tests parse every block and check the visible page and
structured data agree on the canonical URL and record id.

Run `python3 scripts/check_discovery.py` after a build. It checks the built files and performs
a real MCP initialize/search/get round trip. `scripts/discovery_benchmark.py` is the reproducible
retrieval benchmark; it is not an LLM benchmark. The audit, baseline, crawler decision and
remaining limitations are in [DISCOVERABILITY.md](DISCOVERABILITY.md).

## Organizational deployment and security

For an organization such as CivicActions, a separate private repository with an organization-wide Read team and designated reviewers is a possible deployment. Use issues for broad contributions, protected branches for canonical records, and least-privilege credentials for automation. Restrict outside collaborators and review private fork policies. This is a proposed configuration, not a verified organizational deployment.

- Never commit confidential information to a public repository, including staged updates, attachments and Git history.
- Gitignore and export allowlists are safeguards, not access controls.
- Review generated indexes, logs, reports, artifacts and nested metadata for leaks.
- Restrict network retrieval, redirects and untrusted inputs; review SSRF, injection and malicious bundle/release risks before production use.
- Keep private hosting and public publishing separate. Do not deploy previews or private builds to public Pages.
- Treat MCP as local read-only access, not an authenticated organizational API.
- Review consent, data sovereignty, licences and redistribution rights independently of technical access.

No comprehensive security audit is asserted. Validate these controls before handling sensitive organizational information.

## Accessibility, sustainability and maintenance

Aim for WCAG 2.2 AA and progressive enhancement. Test keyboard navigation, focus, headings, landmarks, forms, reflow, forced colors, dark mode and no-JavaScript operation. Automated tests are not a conformance claim; include professional and lived-experience evaluation.

Follow the [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/). Prefer static delivery, small assets, scoped source checks, deterministic processing and caching. Measure build time, transfer size, unchanged sources and AI usage when applicable. Do not invent energy or carbon estimates. Consider [Tune My Repos](https://github.com/mgifford/tune-my-repos) for resource-accounting interoperability.

For substantial changes, identify the objective, evidence, alternatives, affected principles, tests, privacy implications and maintenance costs. Update existing architecture decisions and [STATUS.md](STATUS.md) rather than creating competing sources of truth. Keep documentation claims separate from executed test results.

## Licensing and references

Software: [AGPL-3.0-only](../LICENSE). Original knowledge in this node: [CC BY-SA 4.0](../LICENSE-CONTENT). Linked sources retain their own licences. Adopters must establish lawful content licensing; the software licence cannot simply be replaced when redistributing covered code.

See [Workflow](WORKFLOW.md), [Federation](FEDERATION.md), [MCP](MCP.md), [Interoperability](INTEROPERABILITY.md), [Principles](PRINCIPLES.md), and [architecture decisions](adr/). Use CLI `--help` for current arguments. This guide describes the inspected implementation and explicitly marked future capabilities; it is not a substitute for testing the deployed revision.
