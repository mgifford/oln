# 28. Learning views: an optional lens, with type-based legacy defaults

Date: 2026-12-24
Status: proposed (owner review pending)

## Context

Phase 2 of the learning-commons roadmap (#157) asks readers to follow a learning thread
instead of a flat list of records. The existing record types describe a shape (resource,
question, experiment, lesson and so on); they do not say whether the record teaches a
subject, reports a test, supports working with AI, or draws an understanding together.

Reading `outcome` or the review or verification state as a learning kind would confuse
three different facts. A new record type would make the same record appear twice and
would break the existing canonical unit. Existing records also need useful views without
being edited: approved records are immutable and change only through a staged update.

## Decision

A record may carry an optional `learning` list:

| Value | Reader-facing label | Meaning |
|---|---|---|
| `domain` | Learning about a domain | A source, explanation or comparison that teaches a subject |
| `research` | Learning through research, building and testing | A project, experiment or check whose method and observations teach something |
| `ai` | Working with AI | A skill or practice for working with AI tools |
| `synthesis` | Synthesised understanding and unresolved questions | A lesson, disagreement or open question that draws learning together |

The list may hold several values. It is optional, additive and validated: an unknown
value or a repeated value is an error. It is edited and reviewed with the record; changing
it on an approved record uses the normal staged-update path.

When the field is absent, the build uses conservative legacy defaults from the record type:

| Record type | Legacy view(s) |
|---|---|
| `resource` | `domain` |
| `project` | `domain`, `research` |
| `experiment` | `research` |
| `skill` | `ai` |
| `practice`, `lesson`, `question`, `disagreement` | `synthesis` |
| `evidence` | none (unclassified) |

A record with `hypothesis`, `method`, `expected`, `observed` or `outcome` also serves
`research`, and a record in the `working-with-ai` series or tagged `ai` also serves `ai`.
An explicit `learning` list replaces these defaults; an explicit empty list marks the
record unclassified. This is a display default, not a finding about who made the record or
whether anyone reviewed it.

The public export carries both source and effective values: `learning` is the explicit
record field (when present), and `learning_kinds` is the derived list used by the site,
`records/index.json`, resources, search and MCP. Both are the same vocabulary. The derived
field is not written back to an approved record.

The learning page groups records by these views, with a separate **Unclassified** section.
An event, topic or research-round view offers the same grouping for the records in its
scope. A record can appear in several views when it serves several kinds. Within one view
it appears once. A record absent from a view is **not related** to that kind; it is not
therefore unclassified. A record with no view is **unclassified**. The page says this
explicitly rather than guessing a kind from a missing value.

The optional `learning-threads.json` configuration is an editorial path through record
ids, not another record type or store. A thread says why the steps belong together; the
records remain the canonical source, and a thread without a completed experiment says so.
Its page and `research_round` views use the same grouping. The MCP list and search tools
accept `learning` as an optional filter and return `learning_kinds` and `needs_review`
alongside the existing review and verification states.

## Consequences

- Existing records work unchanged and appear in useful views immediately. A record whose
  type is a rough fit can override its views without a new type or a new store.
- Readers can tell publication, human review, verification and a learning view apart.
  Being approved but not yet reviewed stays visible, and a verification state is never
  inferred from a learning view.
- `learning_kinds` appears in resources and JSON exports, so new clients do not have to
  reimplement the legacy rule. A client that uses only the original schema can ignore it.
- A new record may pick its views with `learning`; the validator names the four values.
  Renaming or adding one is a reviewed schema change, not a free-text tag.

## Limits

- The legacy default is a convenience, not a claim about the record's quality. An
  `ai` topic on a resource makes it also a working-with-AI record even if the record is
  mainly a source. The explicit field can correct that through a staged update.
- A view is not evidence of learning outcome, adoption or impact. It only says what kind
  of learning the record may help someone do.
- Grouping is static HTML. There is no per-reader ranking, progress tracking or claim that
  a particular reader learned something.
- `learning-threads.json` is curated and can go stale; a step whose record is no longer
  public is omitted rather than linking to a pending or private record.
