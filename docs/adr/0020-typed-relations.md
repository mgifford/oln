# 20. Typed relations: how two things relate, how sure the node is, and for which version

Date: 2026-12-04
Status: proposed (owner review pending)

## Context

The owner asked OLN to map the GovStack ecosystem and its links to health standards and
software: which software implements which specification, which specification extends another,
where openEHR, FHIR or DHIS2 overlap with a GovStack building block. The request listed sixteen
relationship types and asked that every substantive relationship carry its evidence, the date
observed, a confidence or verification status, human or AI authorship, its review status and
the specification version it applies to. It also asked not to introduce a competing vocabulary
where OLN already had one.

OLN had four ways to connect things:

- `related`: an untyped link between two records, with no status and no evidence;
- `relationship`: one free-text value per record, from the disagreement vocabulary
  (agreement, contextual difference, contradiction and others), used once;
- `supersedes`: practice replacement, with a date and a note (ADR 0015);
- `sources[].role`: a project's own repository, API, MCP server, data, documentation or skills
  (ADR 0018).

None says "this software was tested against version 23Q4 of that specification, and here is
the evidence", and none separates a documented fact from a proposal or a model's guess. The
graph suggestions (ADR 0016) are candidates, not relationships, and must stay that way.

Principles touched: 5 (evidence-informed: a proposal is not a finding), 6 (visible
disagreement), 7 (open and portable), 2 (personal implementation first: the vocabulary is used
by the GovStack records the same day).

## Decision

A record may carry `relations`, a list of typed links from the record to another record
(`target`) or to an upstream identifier (`target_url` with a `target_label`).

| Field | Meaning |
|---|---|
| `type` | One of eleven types, below |
| `subject_url`, `subject_label` | Optional. What the relation is about, when it is not the record itself: a product version, a specification, a programme |
| `target` or `target_url` | Exactly one. Prefer the publisher's own versioned URL to an invented id |
| `status` | `documented`, `proposed` or `hypothesis` |
| `claim` | A claim in the same record. Required when `documented`, and the claim must have evidence with stance `supports` |
| `version` | The upstream version the relation applies to |
| `observed` | ISO date the relation was observed in the source |
| `drafted_by` | `person` or `model`: who first proposed it |
| `note` | Anything a reader needs to interpret it |

The eleven types: `implements`, `partially-implements`, `tested-against`, `deployed-in`,
`depends-on`, `extends`, `governed-by`, `complements`, `overlaps`, `conflicts-with`,
`aligns-with`. Their definitions live once, in `core/relations.py`, and the validator, the
graph manifest, the record card and the schema all read or mirror that table.

The rest of the requested vocabulary maps onto what exists:

| Requested | Expressed as |
|---|---|
| `related_to` | `related` |
| `supersedes` between OLN records | `supersedes` (ADR 0015) |
| `defines`; one upstream specification superseding another | a claim with evidence on the record that describes them |
| `exposes_mcp`, `exposes_api`, `provides_skill` | `sources[].role` (ADR 0018) |
| `maintained_by`, an organisation as such | the source's `position`. OLN has no organisation records |
| `potential_alignment` | `aligns-with` with status `proposed` or `hypothesis` |

Rules:

- **A relation is never stronger than its evidence.** `documented` requires a claim with
  supporting evidence; otherwise the validator refuses it. `proposed` and `hypothesis` are
  rendered under "not a finding" headings, after the documented ones.
- **Review is the record's.** A relation is published only when its record is public and
  approved, and changes only through a staged update. There is no per-relation approval.
- **Authorship is two-level.** `assisted_by` on the record says a model drafted text;
  `drafted_by` on the relation says whether the link itself was a person's or a model's idea.
- **The graph shows relations as edges** whose type is the relation type and whose `origin` is
  the status. A `target_url` becomes a source node. A pair joined by a relation is not offered
  again as a suggestion. `graph/manifest.json` describes every relation type.
- **A map record can name its subjects.** By default the record is the subject. A record that maps
  many upstream things, such as the GovStack building block map, gives each relation a
  `subject_url` and `subject_label` ("DHIS2 v41 tested against Digital Registries 23Q4"), so
  products and specifications stay distinct upstream identifiers without an OLN record for each.
  In the graph the edge starts at the subject's source node, and the holding record cites that
  node, so every edge can be traced to the record that asserts it.
- **Unknown types are errors**, unlike source roles, because every type becomes a graph edge
  type that readers of `edges.json` rely on. A node that needs another type adds it to the table
  in a reviewed change.

## Consequences

- "Which software implements Digital Registries, and on what evidence?" has a structured
  answer: the relation, its version, its date, and the claim whose evidence supports it.
- A model can propose links without them reading as facts: the status says so on the page, in
  `resources.json` and in the graph.
- The existing `relationship` field stays for whole-record disagreement types. The two
  vocabularies answer different questions and are documented side by side.
- `resources.json` gains a `relations` field; the MCP servers expose it through `get_record`
  and the graph tools without a tool change.

## Limits

- A subject is an address, not an entity: two records that name the same product at different
  addresses make two subjects. Prefer the address another OLN record already uses.
- No organisation records, so "maintained by" and "governed by a named committee" can only point
  at an upstream URL, not at an OLN entity.
- No per-relation review history. If relations become numerous on one record, that may be
  needed; it is not needed yet.
- Version strings are free text. GovStack's own URNs (`govstack:spec:bb:wallet`) and versioned
  URLs are preferred, but nothing enforces one scheme across communities.
- Relations are directed from the record that holds them. The record card of the target does not
  yet list incoming relations; the graph tools do.

## Implementation

`core/relations.py`, the `relations` property in `schemas/record.schema.json`, `validate`
(per record and across records), `core/graph.py` (`EDGE_TYPES`, edges, suggestion exclusion),
the record card in `core/build.py`, `tests/test_relations.py`, and an extended edge-type test in
`tests/test_graph.py`. MCP fixtures regenerated; both MCP test suites pass.
