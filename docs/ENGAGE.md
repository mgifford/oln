# Engaging with this node

OLN is a public, reviewed knowledge library about a few topics — accessibility, Drupal,
sustainability, health interoperability and Indigenous data sovereignty — with the sources
named. It is not a blog, a bookmark manager, a scanner, a certifier, or a vendor site.

## The one idea

A record is a short, checkable statement set: a summary, the sources it rests on, each
source's position written separately, and evidence attached to specific claims. A person
approves what is published; approval is not a claim of verification.

## Three ways in

1. **Suggest a source** — use the issue form, or send a link to the maintainer. Say what it is
   and why it matters; a one-line reason is enough.
2. **Open a pull request** — add `knowledge/<id>.json` with `"review_status": "pending"`, or
   stage an update to an approved record. Run `python3 scripts/oln.py validate` first.
3. **Bring a collection** — a Markdown table of links and descriptions can be imported:
   `python3 scripts/oln.py import collection.md`.

## What makes a useful record

- One topic per record, not a link dump.
- Every source has a position, in your words, and a limitation where there is one.
- Claims are specific; evidence says what it supports and what it cannot.
- Dates, names and numbers are checked against the source.
- Uncertain things are marked unverified rather than smoothed over.

## Review

New records are `pending`. A maintainer approves, rejects or asks for a change; the decision is
recorded in `review_history`. Once approved, a record is not rewritten — a change is staged,
reviewed and applied, so the old text stays in history.

## For AI tools

Start with `AGENTS.md`. The short version: cite sources, never invent evidence, disclose model
assistance in `assisted_by`, do not approve or publish, and run the tests. A model may draft; a
person decides.

A read-only MCP server is available for tools that speak it: `python3 scripts/oln_mcp.py`.
It exposes approved public records only and has no write tools. See `docs/MCP.md`.
For a copyable start-of-task reuse prompt, an end-of-task reflection prompt and the
no-file-access path, see [CAPTURE-AND-REUSE.md](CAPTURE-AND-REUSE.md).

## Reading a skill sheet

An approved record of type `skill` renders a sheet at `/skills/<id>.md`, with an index at
`/skills/index.json`. A sheet names the upstream project, its licence, the revision the
guidance was read at, the evidence attached, and any local readings. It is a reviewed note
*about* a skill, not a skill package: nothing is installed or executed, and an unpinned
revision is labelled unverified.

To adapt one for your own context, copy the Markdown, change it in your own repository, and
record the divergence as an annotation pinned to the revision you responded to. Offer the
improvement upstream rather than publishing a competing copy — that cycle is the point.

Fabric users can try a sheet as a pattern without any integration:

```sh
mkdir -p ~/my-custom-patterns/oln-<id>
cp /path/to/oln/site/skills/<id>.md ~/my-custom-patterns/oln-<id>/system.md
```

Fabric's own custom-pattern precedence (local wins, upstream updates never clobber it) is the
convention this node's local-adaptation rule adapts; see ADR 0017.
The full page for Fabric users, including what is not tested, is `docs/FABRIC.md`.


## What to avoid

- Contact details, private notes, or anything from a private repository.
- Links to X, Grok or Grokipedia.
- A summary that merges positions into one conclusion, or that claims more than the sources do.
- "Best", "leading" or vendor comparisons without a named, checkable source.

## Where things are

| Path | What |
|---|---|
| `knowledge/*.json` | The records |
| `knowledge/updates/*.json` | Staged changes to approved records |
| `schemas/record.schema.json` | The field reference |
| `docs/WORKFLOW.md` | Capture, draft, promote, review |
| `docs/FEDERATION.md` | Peer bundles and reconciliation |
| `AGENTS.md` | The agent-facing version of this page |
