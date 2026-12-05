# Claim, evidence and learning capabilities: what exists and what is reachable

Measured on 2026-12-05 against `main` plus the uncommitted graph work. Counts are a dated
reading, not expected values. The question this answers is not "what does the schema allow" but
"what can a reader, an agent or a person using a screen reader actually reach today".

## 1. What the corpus holds

| Capability | In the schema | Present in the corpus |
|---|---|---|
| Claims | `claims[]` with `id`, `text`, optional `reconciliation` | 375 claims; 165 in the 87 approved public records, across 39 records |
| Evidence that supports | `evidence[].stance: supports` | 216 entries in approved records |
| Evidence that challenges | `stance: challenges` | **0 in approved public records** (3 exist, all in pending records) |
| Evidence that informs | `stance: informs` | 7 |
| Evidence attached to a claim vs a record | `evidence[].claim` | 213 claim-linked, 10 record-level |
| Review status per evidence item | `evidence[].review_status` | 223 entries in approved records; 91 public **and** approved |
| Independent source positions | `sources[].position` | 502 source references across approved records |
| Typed relations | `relations[]` with status documented/proposed/hypothesis | 66 (18 documented, 46 proposed, 2 hypothesis), **all in pending records** |
| Claim reconciliation | `claims[].reconciliation.status` | 0 used |
| Research questions | `type: question`, `question_status` | 20 (18 open, 1 testing, 1 answered) |
| Experiments | `type: experiment`, expected/observed/method/limitations/result | 2 |
| Lessons | `type: lesson` | 5 |
| Disagreement beyond one record | `type: disagreement`, `relationship` | 2 `normative-disagreement` (both pending) |
| Supersession | `supersedes[]` | 0 |
| Publication approval and verification | `review_status`, `verification` | 87 approved; 17 partially verified, 70 unverified |

Two numbers deserve care because they look contradictory and are not:

- **2 approved claims have no evidence at all.**
- **101 approved claims have no evidence that is itself public and approved.** Most of the
  remaining 163 rest on evidence that is recorded but still `pending`, so a public reader sees
  the claim without the support behind it. This is the review queue showing through, not a
  missing capability.

The absence of any approved `challenges` evidence is the most significant gap in the corpus. The
one challenge relationship that exists is pending, so the public library currently presents
support and no counter-evidence.

## 2. Where each capability is reachable

| Capability | Static JSON (`resources.json`, `/records/<id>/index.json`) | HTML | Local MCP | Remote MCP |
|---|---|---|---|---|
| Record, summary, notes | yes | yes | `get_record` | `get_record` |
| Claims | yes | "Claims" section | inside `get_record` only | inside `get_record` only |
| Stable claim anchor | **no** | **no** — claims render without `id` or anchor | **no** | **no** |
| Evidence with stance | yes | inline under each claim | inside `get_record` only | inside `get_record` only |
| Evidence limitations and revision | yes | limitations yes, revision no | inside `get_record` | inside `get_record` |
| Source positions | yes | yes | `get_source` | `get_source` |
| Typed relations (`relations`) | **no** — dropped from the export | **no** | **no tool**; graph files only | **no tool** |
| Graph claim and evidence edges | `graph/nodes.json`, `graph/edges.json` | not rendered | `get_neighbors`, `find_paths` | same |
| Reconciliation | yes | **no** | no tool | no tool |
| Questions | yes | **no dedicated page** | `list_records?type=question` | same |
| Experiments | yes | **no dedicated page** | `list_records?type=experiment` | same |
| Lessons | yes | **no dedicated page** | `list_records?type=lesson` | same |
| Disagreement | `relationship` only, once | `/disagreements.html` | no tool | no tool |
| Supersession | yes | **no** | no tool | no tool |

Read together: **claims and evidence are inside the record, and there is no way to search,
cite or fetch them at claim level.** An agent must download a whole record to find one
assertion; a person can read the claim but cannot link to it; and typed relations exist only in
the derived graph, not in the data an MCP client receives.

## 3. What is present but not discoverable

1. **Claim identity stops at the page.** Claim ids exist in the records and in graph node ids
   (`oln:<node>:claim:<record>:<claim>`), but the rendered page carries no anchor, so no claim
   has a permalink. A citation can only point at the record.
2. **Typed relations are invisible to clients.** `relations` is not in the public export. The
   graph holds the edges, but no tool returns them for a record, so "what does this implement,
   depend on or conflict with" is answerable only by reading the graph files.
3. **Evidence review status is not surfaced per claim.** `get_record` returns the entries, but
   nothing tells a caller that only 91 of 223 are public and approved, or which claim is affected.
4. **Questions, experiments and lessons have no index page.** They are records among 87, and the
   site has `/disagreements.html` and `/connections.html` but no learning view.
5. **Reconciliation and supersession are unused.** The fields exist; nothing in the corpus uses
   them, so disagreement is currently expressed by two pending records and one `relationship`
   value per record.
6. **Skills have no evidence link.** The three skill records cite sources, but nothing ties a
   skill's guidance to a claim, experiment or lesson.

## 4. What this implies for the retrieval work

- The data needed for claim-level retrieval is already exported; what is missing is an address
  (a stable claim id plus anchor), an index and a tool, not a new schema.
- Evidence can be returned per claim from `evidence[].claim` without inference. The 10
  record-level entries must stay record-level rather than being spread across claims.
- "Verified" must not be inherited: `verification` is a record-level field, and evidence has its
  own `review_status`. A claim's status has to be derived from its own evidence, and stated as
  unavailable where there is none.
- Typed relations should be added to the public export or to a tool, not only to the graph, if
  clients are to see them.
- The 0-challenge finding is a content problem, not a retrieval one. No retrieval change should
  mask it.
