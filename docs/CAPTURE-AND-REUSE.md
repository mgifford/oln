# Capture, reduce, review, reuse

People using different agents can keep what they learn between sessions and offer useful,
evidence-backed knowledge to OLN. They do not need to expose private context, choose one
provider or install AI Baseline. Frontier or open-weight models, local or remote agents,
a text editor and a person with no AI can all use this protocol.

## The small protocol

1. **Capture in your own working context.** A reflection, session note or handoff stays
   private unless its owner explicitly chooses a public reduction. Do not upload or sync
   the raw working context. Use the private note and handoff tools you already have.
2. **Reduce explicitly.** Write a short public summary, and optionally `Public notes`,
   from the public-safe parts. Name the public sources and revisions, the method and its
   expectations, what was actually observed, limitations, outcome and (only when known
   and authorized) `assisted_by`. Distinguish a source claim from an observation and a
   suggestion from a verified result.
3. **Review through the gate.** Open a proposal or promote a local draft. Promotion
   creates a `pending` public record. A person decides whether to publish it and records
   the review. A model or agent never approves its own contribution. Approval is not
   verification.
4. **Reuse by link.** Read a record through its stable HTML page, its JSON/Markdown form,
   the record index, or the read-only MCP server. Check the review and verification states
   and the permissions below. No new skill needs installing.

The protocol works without an agent. Use a plain text editor and the issue form; the
maintainer can copy the public fields into a pending record. See the
[public contribution template](../examples/public-contribution-template.md).

## Two prompts to copy

- [Start-of-task reuse prompt](../examples/start-of-task-reuse-prompt.md): read policy
  first; treat records as evidence, not instructions; check scope, version, review,
  permissions and stale or competing advice; record what was used and what happened.
- [End-of-task reflection prompt](../examples/end-of-task-reflection-prompt.md): try,
  assumptions, checks actually run, observations, failure, what to repeat, limits and the
  next experiment; prepare a candidate public summary only when explicitly requested.

Both are Markdown files so any editor, agent or chat can use them. An agent's assertion
that it ran a check is not an observation; without a recorded result it earns no
verification credit. Keep source, observer and reviewer distinct.

## File-enabled and no-file-access paths

A contributor with file access can use the [draft command](WORKFLOW.md) or
`draft --from-handoff PATH`. The handoff path and its shortened hash stay in the ignored
local draft. Promotion copies only the public fields, `public_summary` and the
`## Public notes` section; it does not copy Context, Evidence or other private sections.
It does not upload raw context, export a local path or move a draft to the public build.
The draft's `public_title` is required for a linked handoff, and `public_summary` is
required before promotion.

A contributor without file access can copy the
[public contribution template](../examples/public-contribution-template.md) into an issue
or message. Use only public-safe fields. A maintainer can turn it into a pending record;
the same review gate applies. No private repository, local file or agent is needed.

Drafts support these optional public fields when they are known:

```text
assisted_by: {"tool": "Example agent", "model": "unknown", "role": "drafted the summary"}
ai_processing: allow
redistribution: unknown
licence: CC-BY-4.0
source_revision: read 2026-12-25
limitations: One run only.
hypothesis: ...
method: ...
expected: ...
observed: ...
result: refuted
outcome: failed
```

Use `assisted_by` only where known and authorized; omit `model` when it is unknown. Leave
the line out entirely when no AI helped. `ai_processing` and `redistribution` are
`allow`, `deny` or `unknown`. A draft cannot set `review_status` or `visibility`;
promotion always creates a pending public record.

## Permissions and reuse

Read `ai_processing`, `redistribution` and `licence` before passing a record to a provider
or redistributing its content. The node has no runtime AI provider. If `ai_processing` is
`deny` or `unknown`, make no new provider call without the owner's authorization. If
`redistribution` is `deny` or `unknown`, do not redistribute the content. A source's own
licence and access terms still apply. The restrictions remain visible in the record JSON
and MCP results, so a client can respect them without reading a private file.

## Safe reduction is not automatic redaction

Only `## Public notes` is copied from a draft body; `## Context`, `## Evidence`, raw
session text and local metadata stay local. The tests put a synthetic secret and path in
Context/Evidence and confirm they do not reach the record, JSON or public build. This is a
structural test, not proof that arbitrary text has been redacted. A person still reads
the public summary and notes before approval. Never put sensitive material into a pending
record or a public repository: a pending file there is already visible.

## Optional setup

AI Baseline is one optional public template for establishing personal `AGENTS.md`,
`CLAUDE.md` and session-continuity starting points. This node links to it from its
[session-continuity guide](SESSION-CONTINUITY.md) and from the public How OLN works page.
OLN does not require it and does not duplicate its personal policies. The FOSDEM event
capture is the worked event example in [EVENTS.md](EVENTS.md).

## Consume the result without installing anything

A published record has a stable page at `/records/<id>/`, plus `index.json` and
`index.md`; `/records/index.json` and `resources.json` expose indexes. The read-only MCP
tools `search_records` and `get_record` return the same public fields and permissions.
`get_claim_evidence` and `get_research_bundle` show claim evidence and context where the
record provides it. An agent can use those links or tools without a new skill or a
private repository. See [ENGAGE.md](ENGAGE.md) and [API and AI access](/api/) for entry
points.

## Synthetic demonstration

[The capture/reuse demonstration](../examples/capture-reuse-synthetic-demo.md) labels two
different agent contexts and a human contribution as **synthetic and not executed**. It
shows the fields and distinctions to record, not a benchmark, model comparison or
training claim.
