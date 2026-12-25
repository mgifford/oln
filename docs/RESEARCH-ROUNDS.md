# Structured research rounds

A research round is a way to keep a sustained inquiry legible without adding an administrative
system. OLN already has the record types a round needs: `question`, `experiment`, `lesson`,
`evidence`, `disagreement` and typed `relations`. A round is an optional block on those records,
not a new record type and not a separate workflow.

The built site shows public rounds at `/rounds.html`. It also groups each round's records by
learning view and can include records that link to the round's question or to a record carrying
the block. Pending and private records are never included.

The shape adapts the research-round practice in the Research Archive Template (see
`docs/ATTRIBUTION.md` entry A5). The upstream tooling and note format are not copied.

## Optional block

Any record may carry `research_round`:

```json
{
  "research_round": {
    "name": "2026-12 terminology licensing",
    "question": "Which terminology content can a public health programme redistribute?",
    "scope": "Licences for SNOMED CT, ICD-11 and LOINC content.",
    "exclusions": ["Procurement terms", "Clinical safety"],
    "existing_knowledge": ["snomed-ct", "terminology-content-licensing"],
    "collaborators": ["Named collaborator or community"],
    "status": "active",
    "started": "2026-12-01"
  }
}
```

| Field | Content |
|---|---|
| `name` | A short round name, stable enough to search for. |
| `question` | The question record id or a one-sentence question. |
| `scope`, `exclusions` | What is in and out. Exclusions prevent later scope creep. |
| `existing_knowledge` | Record ids the round starts from. |
| `collaborators` | People or communities invited; a name is not an endorsement. |
| `status` | `open`, `active`, `complete` or `abandoned`. |
| `started`, `ended` | Dates. |

## The round in the existing types

| Round step | OLN record |
|---|---|
| Research question | A `question` record, `question_status: open` or `testing` |
| Scope, exclusions, existing knowledge | `research_round` on that question |
| Sources investigated | `sources[]` with a `position`, and evidence items |
| Claims examined | `claims[]` on the relevant records |
| Supporting and challenging evidence | Evidence items with `stance: supports` or `challenges` |
| Experiments or evaluations | An `experiment` record with hypothesis, method, expected, observed, result and limitations |
| Unresolved questions | More `question` records, linked with `related` or a `proposed` relation |
| Limitations | `limitations` and `verification_note` on the records |
| Lessons learned | A `lesson` record with `outcome` |
| Potential collaborators | `research_round.collaborators` |
| Recommended next steps | `next_steps` |

A round may produce several records. Link them with `related` or a typed relation; do not create a
container record that duplicates their content. If two people investigate the same question
independently, each keeps their own records and conclusions. A disagreement is a `disagreement`
record or a `challenged` claim review, not a merge of the two readings.

```mermaid
flowchart TD
    accTitle: Records used in a structured research round
    accDescr: A question anchors a round. Sources and claims feed experiments and evidence; evidence supports or challenges claims; the round ends in a lesson or a new question, and may link collaborators.
    Q[Question record] --> R[research_round block]
    R --> S[Sources and evidence]
    R --> C[Claims]
    S --> C
    C --> E[Experiment or evaluation]
    C --> L[Lesson]
    E --> L
    L --> N[Next steps or new question]
    R --> P[Collaborators]
```

**Text equivalent:** a question record anchors the round and carries the optional scope block.
The round records sources as evidence and the claims those sources bear on; evidence may support
or challenge a claim. An experiment or evaluation tests a claim, and a lesson records what was
learned and what remains. Next steps may open a new question, and collaborators are named on the
round rather than turned into a separate record.

## What is deliberately not required

- A contribution can be a single well-sourced record; it does not need a round.
- A round needs no batch name, template file or weekly report.
- The block is optional, so an existing record stays valid.
- A round is not published as a narrative conclusion. The site shows the records; the synthesis is
  a report or a lesson, and it must cite its evidence.

## Review and limitations

The block is content: it is public only with the record, and it changes through the normal review
path. A `name` is not proof that a collaboration exists; `collaborators` is a record of who was
invited, not an endorsement or an agreed partnership. An `active` round with no evidence is a
note, not a finding.
