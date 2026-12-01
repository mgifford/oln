# 16. The knowledge graph is a derived public artifact; suggestions are not relationships

Date: 2026-11-30
Status: accepted

## Context

The records already contain explicit references (44), sources (251 unique), claims (18),
evidence (29), topics (19) and one typed relationship. They do not contain a graph, and the
supplied prototype could not build one from the public export: it filtered on `visibility`,
which `PUBLIC_FIELDS` deliberately omits, so the command produced zero records. With the filter
removed, the prototype produced 434 suggestions for 49 records, dominated by broad topics
(accessibility 170, health 141). It also used a second source hash and global source/topic IDs.

A graph is useful only if it is reproducible, public-safe and honest about the difference
between what a person wrote and what a rule guessed.

## Decision

The graph is a **derived representation** of the public export, not a second knowledge store.

- Build only from `build.records(root, audience='public')`. Never read `knowledge/` or private
  drafts, and never filter after building.
- Stable IDs: `oln:<node>:record:<id>`, `...:source:<src-id>`, `...:topic:<topic-id>`,
  `...:claim:<record-id>:<claim-id>`. Source identity is `model.source_id`; there is no second
  normalization function.
- **Structural edges** come from fields a person wrote: `references`, `cites`, `has-topic`,
  `asserts`, `evidence-supports|challenges|informs`, `investigates`, `supersedes` (when the
  field exists).
- **Suggestions** are separate objects, never edges: `origin: shared-features`,
  `status: suggested`, a score, reasons with feature frequency and weight, and a plain
  explanation. A shared feature must be uncommon (frequency at most `max(2, N // 10)`) for a
  pair to be suggested; a broad topic alone is not enough. A topic marked `generic: true` in
  `config/topics.json` never counts as the specific feature on its own; a shared source or a
  non-generic topic still does. Pairs already joined by a structural record-to-record edge are
  excluded. At most `SUGGESTION_LIMIT` (40) are kept.
- Output is deterministic JSON with a content fingerprint and no timestamp in the content:
  `site/graph/{manifest,nodes,edges,suggestions,metrics}.json`.
- Commands: `graph build`, `graph stats`, `graph suggest`, `graph path`. Paths are bounded,
  undirected for exploration, and mark an edge traversed in reverse.
- No database, graph library, AI provider, embeddings or GraphQL.
- `build` writes `site/graph/` from the same rows it renders; the standalone `graph build` can
  write elsewhere.

## Consequences

- The graph can be deleted and rebuilt from Git at any time; it is not canonical.
- The public graph cannot disclose a private record because it never sees one.
- Suggestions are reviewable and explainable, not assertions. A suggestion is not a finding.
- The current corpus produces six suggestions, including a genuine cross-domain one:
  `axe` and `oln-automated-checks-experiment` share axe-core.
- The 44 explicit references and the one typed relationship remain distinguishable from the
  candidate list.
- First corpus run: 336 nodes, 467 edges, 10 suggestions. The strong case is `axe` and
  `oln-automated-checks-experiment` sharing axe-core. The weak cases are a question and a link
  list sharing only the `HTML` topic, and the three sustainability records sharing only
  `sustainability`. They were initially kept because the explanation was honest. A later
  generic-topic tuning suppresses them; they remain the reason a suggestion is not a
  relationship.
- Tuning 2026-12-01: HTML, Sustainability, Testing and Procurement are marked `generic` in
  `config/topics.json`. They stay in the graph and in the reason list, but cannot justify a
  suggestion on their own. The 49-record corpus drops from 10 suggestions to 6, all useful.

## Limits

- The suggestion rule is a heuristic. It does not know that two records are about the same
  subject; it knows they share an uncommon source or topic.
- Claims and evidence are not yet suggestion features; skills are not linked to practices.
- There is no high-degree penalty, concept hierarchy or claim-level evidence coverage.
- Pairwise comparison is acceptable at 49 records and bounded by the rare-feature cutoff, but
  it is still O(n²).
- Record cards in the knowledge library show backlinks, shared sources and a separately
  labelled suggestion list. Topic and event pages stay focused on their own records. MCP exposes
  graph neighbors, bounded paths, shared sources and metrics. `/connections.html` lists the
  suggestions as candidates, and `/gaps.html` lists deterministic review opportunities. There is
  no concept explorer or review workflow for accepting or rejecting a suggestion.
- Only the public scope is built. Team and private graphs would need independently constructed
  outputs, not a filtered public one.

## Implementation

`core/graph.py`, `scripts/oln.py graph`, `tests/test_graph.py`, the related-knowledge section on
record cards in the knowledge library, `/connections.html`, `/gaps.html`, and the read-only MCP
tools `get_neighbors`, `find_paths`, `find_shared_sources` and `get_graph_metrics`. Topic and
event pages are unchanged.
