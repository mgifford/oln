# 24. Evidence-centred retrieval: address claims, return evidence, never infer verification

Date: 2026-12-05
Status: proposed (owner review pending)

## Context

The node holds more than its tools expose. The schema has supported claims, stance-carrying
evidence, typed relations with a status, reconciliation, questions, experiments, lessons and
supersession for some time. What a client can reach is a record and its neighbours.

The inventory (`docs/analysis/claim-evidence-inventory-2026-12-05.md`) found:

- 165 claims in the 87 approved public records, and **no address for any of them**: no id in
  the HTML, no anchor, no claim-level URL, so no citation can point at a claim.
- 223 evidence entries in approved records, of which **91 are public and approved**. Nothing
  tells a caller which claim has support and which does not.
- **Zero approved evidence with `stance: challenges`.** The library currently shows support
  without counter-evidence.
- 66 typed relations, none in the public export. They exist only in the derived graph.
- Questions, experiments and lessons have no page of their own.

The obvious fix — a search endpoint over claims — would still fail if it inherited the parent
record's `review_status` or `verification`. A claim is not verified because the record holding it
was approved. Two failure modes have to be designed out, not tested for later.

Principles touched: 5 (evidence-informed: a claim's support is its own), 6 (visible
disagreement), 7 (open and portable: static files, no new service), 9 (proportionate: reuse the
export and the graph).

## Decision

1. **A claim is addressed by (node, record, claim).** The identifier is the graph's existing
   `oln:<node>:claim:<record>:<claim-id>`. A record page gains an `id="claim-<claim-id>"` anchor
   per claim, and the claim URL is the record URL plus that fragment. No new identifier scheme
   and no new record type.
2. **A generated claim index is the retrieval source.** `site/claims.json` is built from the
   approved public export, deterministically, with one entry per claim carrying the parent
   record, the claim text, its evidence (url, type, stance, summary, limitations, revision,
   review status), and the claim URL. It is a second index over the same data, not a second
   schema.
3. **Two tools, additive to the existing twelve.** `search_claims` searches claim text and its
   evidence, returning bounded, ranked results with canonical claim and record URLs.
   `get_claim_evidence` returns one claim's evidence, separating supporting, challenging and
   informing entries, and naming the record-level evidence that is not attached to it. Neither
   tool is a rewrite of `search_records`.
4. **Verification is not inherited.** A claim's result states the claim's own evidence review
   status and never the parent record's `verification`. Where evidence is missing, incomplete or
   unreviewed, the result says so explicitly rather than omitting the field.
5. **Disagreement stays vocabulary the node already has.** The `relationship` values and the
   `relations` status carry it; an inferred conflict is a `proposed` relation, and a resolved
   one is `accepted-divergence`. Retrieval surfaces the pair and each source's position; it does
   not decide.
6. **A research bundle is assembled from those parts, not generated.** `get_research_bundle`
   collects records, claims, evidence, disagreements, questions, experiments and lessons within
   caller-set limits and depth, from one snapshot, and returns structured data. No narrative, no
   model call.
7. **Local and remote parity is a contract requirement.** Tools, limits and output shape live in
   `schemas/mcp-tools.json`; both servers load it and both are checked against the same fixtures.
   A tool that exists on one side only is a defect, not a stage.
8. **No new infrastructure.** No graph database, vector store, embedding service or model in the
   retrieval path. If the claim index proves too large for a static file, the answer is
   pagination, not a service.

## Consequences

- Record pages gain anchors; the site build and its HTML tests change. Existing record URLs stay
  valid.
- `site/claims.json` is a new exported file and needs the same snapshot id as `resources.json`
  so a bundle assembled across both can detect an incompatible snapshot.
- The contract grows from twelve tools to fourteen, then fifteen with the bundle. Fixtures,
  `tests/mcp_fixtures.py`, the worker tests and `docs/MCP.md` must move together.
- `search_records` keeps its behaviour. Acronym expansion, spelling normalisation and
  matched-passage explanations are incremental changes to it, each with a regression test.
- The 0-challenge finding is not fixed by any of this. It needs evidence, which is a review and
  research task.

## Rejected

- A claim permalink as a separate page per claim: thousands of near-empty pages, and the
  fragment is stable already.
- Inheriting the record's verification on a claim: convenient and wrong.
- Returning a model-written answer from the bundle: the node cannot verify its own summary.
- Adding a graph database to answer path queries the graph files already answer.
