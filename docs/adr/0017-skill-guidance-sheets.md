# 17. Skill guidance sheets: render what a record claims, never install a skill

Date: 2026-12-02
Status: accepted

## Context

The README names skill discovery, provenance, comparison and monitoring as the node's practical
purpose. Three records of type `skill` exist, and the MCP server exposes them like any other
record. Nothing yet answered the question a person or a tool actually asks: *what does this
skill claim, at which version was it read, and under which licence?*

Feedback suggested [Fabric](https://github.com/danielmiessler/Fabric) as prior art. What was
verified in its repository on 2026-12-02:

- 268 pattern directories, 267 with `system.md`, 51 with `user.md`, 27 with any README.
- No per-pattern metadata: no author, licence, revision, evidence or evaluation field.
- One MIT repository; patterns arrive by pull request and maintainer review.
- It serves a REST API and an Ollama-compatible endpoint; it *uses* MCP as a client (Parallel
  search), and does not expose an MCP server.
- Patterns are prompts to run. It has no skill format, no progressive disclosure and no
  permissions.

So the overlap is rudimentary, as the feedback said, and it is at the level of **distribution
ergonomics**, not crowdsourcing. Crowdsourcing 268 unreviewed prompts is the failure mode this
node exists to avoid. Three Fabric conventions are worth adapting:

1. `--print-prompt` renders a composed prompt for another tool to consume instead of asking the
   tool to adopt Fabric. Render, don't install.
2. `custom_patterns` takes precedence over built-in patterns, and `--updatepatterns` never
   clobbers it. Local adaptation survives upstream sync.
3. An Ollama-compatible endpoint lets existing clients use the library without changing
   protocol. Meet clients where they are.

## Decision

`build` writes a guidance sheet per public approved skill record, plus an index:

```
site/skills/index.html      human index, with the provenance of each sheet
site/skills/index.json      machine index (kind: guidance-sheet-index, installable: false)
site/skills/<id>.html       one page per skill
site/skills/<id>.md         the same content as Markdown for a tool to read
```

- Sheets are rendered from **full records**, not from `build.records()` rows, because
  `PUBLIC_FIELDS` deliberately drops `review_history` and `annotations`; the same reason guides
  read records. Pending candidates appear only in a preview build, marked "Not published".
- A sheet carries: approval month, type, verification, topics; for each source its link, the
  licence from `config/sources.json`, the recorded revision or "revision not pinned", and the
  source's own position; public and approved evidence only; local readings (annotations) with
  the revision each responded to; three before-you-use steps; the record link; the content
  licence.
- The machine index is deterministic (no timestamp), carries `installable: false`, and repeats
  what each upstream source and revision is.
- A skill record with no `sources[].revision` gets a validation **warning**, not an error. An
  unpinned skill can be published; it cannot claim to describe a version.
- Revisions are edited through `knowledge/updates/`, never by editing an approved record.
- The local-adaptation convention is documented rather than automated: copy the Markdown sheet
  into your own guidance location, adapt it, record the divergence as an annotation pinned to
  `on_revision`, and send an improvement upstream. A consumer's local copy is never
  overwritten, matching Fabric's custom-pattern precedence.
- Nothing is installed, executed or mirrored, and no skill package format is invented. This is
  consistent with the charter ("not an AI skill marketplace") and with the existing proposal to
  use the Agent Skills specification rather than a local format.

## Attribution

The render-don't-install convention is adapted from Fabric by Daniel Miessler and contributors
(MIT, <https://github.com/danielmiessler/Fabric>). No code is copied; the borrow is the idea
that a curated library should export what another tool needs instead of requiring that tool to
join. Fabric has no per-pattern provenance or licence, which is the part this node already had
and now renders.

## Consequences

- A tool can fetch one Markdown sheet and know what is claimed, by whom, at which revision, and
  under which licence, without an MCP client.
- The sheet cannot overstate: an empty evidence list is printed as empty, and an unpinned
  revision is labelled unverified rather than omitted.
- The three skill records pin the revisions source tracking recorded on 2026-11-29, applied
  2026-12-02 through staged updates. The approval note states the limit: an agent baseline, not a
  person reading the skill at that commit. A pin says which version was described, not that
  anyone vouched for it.
- Sheets are per record. Discovery across skills is the index or `resources.json`; there is no
  semantic search.
- Fabric interop remains manual and one-way: copy a sheet into a Fabric custom patterns
  directory as `system.md`. Nothing writes to a user's Fabric configuration.
- The index is not a package registry and must not become one without a charter change.

## Implementation

`core/skills.py`, `core/mdtext.py` (Markdown escaping shared with guides), the skills block in
`core/build.py`, the navigation entry, the `llms.txt` entry, the warning in `core/validate.py`,
`tests/test_skills.py`. Revision pins for the three existing skill records were staged in
`knowledge/updates/` and applied on 2026-12-02. The convention and the Fabric interop steps are
in `docs/TECHNICAL.md` and `docs/ENGAGE.md`.
