# 8. Annotations are identified, peer readings are separate, differences are reconciled

Date: 2026-11-30
Status: accepted

## Context

An annotation was an anonymous `{body, by, at}` list item. Import dropped a peer's annotations
entirely, so the one thing that matters between two nodes — that they read the same record
differently — was invisible. There was no way to say "we know we differ", let alone that the
difference had been settled.

## Decision

- **Local annotations are identified**: `id`, `node`, `body`, optional `by`, `at`, and
  `on_revision` (the content hash the annotation responded to). The id is derived from the body
  and made unique within the record.
- **Received readings are separate**: a peer's annotations arrive as `readings`, each carrying
  the peer's node id, the original body and the import date. They are never merged into
  `annotations`, and `annotate` always writes a local annotation.
- **Bundles carry one hop**: export includes this node's `annotations` and strips `readings`.
  A node's readings of another node's record stay at the node that formed them.
- **Differences have a state**: `reconciliation` is `open`, `converged` or
  `accepted-divergence`, with a note required once it is not `open`, plus who and when.
- **Published records stay immutable**: annotating or reconciling an approved record stages an
  update, so the difference and its resolution are both reviewable.

## Consequences

- A record can show its local reading, the peer's reading, and the reconciliation state side by
  side. The demo shows exactly that: A reads the WCAG target as "a floor, not a
  certification"; B treats it as a per-site commitment; the record stays `open` with a note
  explaining the scope difference.
- Differences are expected to be temporary but are not forced to converge. `accepted-divergence`
  is a deliberate end state with a reason, not a quiet failure to reconcile.
- Reconciliation travels with the record in a bundle, so the peer can see how the difference was
  resolved here.
- The cost is another review cycle: annotating a published record stages an update.

## Limits

- Reconciliation is one local judgement per record; there is no negotiation, no proposal and no
  counter-proposal.
- Reading identity across nodes relies on `node` + `id` + `on_revision`; there is no global
  identifier and no history of edits to a reading.
- `on_revision` is a hash of the record at annotation time, not a resolvable revision chain.
- Accepted divergence does not expire; nothing reopens it when a source changes.
