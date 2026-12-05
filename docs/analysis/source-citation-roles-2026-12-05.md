# Source and citation roles: what the schema already carries

Measured on 2026-12-05 against the 87 approved public records. The question is not what could be
invented, but which of the distinctions the retrieval amendment asks for are already recorded
and which would need a schema change.

## What exists

| Field | Where | Values | In use |
|---|---|---|---|
| `sources[].role` | ADR 0018 | `repository`, `api`, `mcp`, `data`, `documentation`, `skills` | **6 of 513 source references**, in 3 records (`api` 2, `data` 2, `repository` 2) |
| `evidence[].type` | record schema | `standard`, `research`, `primary-documentation`, `professional-assessment`, `lived-experience`, `practice-guidance`, `manual-at-test`, `automated-test`, `experiment` | 226 evidence entries, all typed |
| `evidence[].stance` | record schema | `supports`, `challenges`, `informs` | supports 219, informs 7, **challenges 0** |
| `sources[].position` | record schema | free text | 502 positions, each saying what the source is and what it supports |
| `evidence[].limitations` | record schema | free text | present on most entries |

Evidence types in the approved corpus: primary-documentation 190, standard 15, research 8,
automated-test 4, practice-guidance 3, professional-assessment 3, manual-at-test 2, experiment 1.

## The amendment's taxonomy, mapped

| Wanted distinction | Representable today | Note |
|---|---|---|
| Primary technical specification | `type: standard` | 15 entries |
| Source code repository | `sources[].role: repository` | works, but used twice |
| Peer-reviewed research | `type: research` | 8 entries; the type does not say whether it was peer reviewed — `limitations` usually does |
| Government documentation | `type: primary-documentation` | indistinguishable from an organisational site |
| Conference programme | `type: primary-documentation` | GDHF agenda data and posters are recorded this way; nothing marks them as a programme |
| Speaker biography | `type: primary-documentation` | speaker pages are cited as documentation |
| Organisational website | `type: primary-documentation` | the largest bucket, 190 |
| Personal observation | `type: lived-experience` | not used in the approved corpus |
| Secondary reporting | `type: research` or `primary-documentation` | no separate value |

| Wanted citation purpose | Representable today |
|---|---|
| Supports a claim | `stance: supports` |
| Challenges a claim | `stance: challenges` (unused publicly) |
| Establishes provenance | **no** — a relation's `status: documented` is close, but it is not a citation purpose |
| Supplies context | partly `stance: informs`, partly record-level evidence |
| Provides a research lead | **no** |
| Documents a technical implementation | `sources[].role` plus a position |

## What this means

1. **The purpose axis is mostly there.** `stance` covers supporting, challenging and informing.
   "Provenance" and "research lead" are not purposes the schema can state; both are closer to a
   record-level `relations` status or a note in `position`. Adding two `stance` values would
   change what every existing evidence row means, so it needs an ADR, not a field.
2. **The kind axis is coarse, not absent.** The nine `type` values cover most of the taxonomy,
   but `primary-documentation` absorbs specifications, government pages, organisational sites,
   conference programmes, speaker biographies and secondary reporting. That is why 190 of 226
   entries sit in one bucket.
3. **`sources[].role` is not a source-kind field.** ADR 0018 gave it to implementation surfaces —
   which repository, API or MCP server belongs to a project. It is used six times because most
   records do not describe a project with a surface, which is correct. It should not be reused as
   a kind, or the two meanings will collide.
4. **Nothing auto-grades.** The amendment's warning is already satisfied: no code assigns an
   evidence quality from a source type, and `verification` is a human field. The risk is
   ranking, not grading — a shared conference agenda raises a suggestion in the graph, and the
   path ranking added on 2026-12-05 weights a citation at 0.6 and a broad topic at 0.05, so a
   shared agenda is a weak signal rather than corroboration.

## Recommendation

- **Do not add a parallel `kind` field.** If the conference-programme and speaker-biography
  distinction matters for retrieval, add two values to the existing `evidence.type` enum with an
  ADR and a migration note; the 190 unmarked entries stay valid because the field is a type, not
  a classification that must be complete.
- **Use `position` for provenance and research leads.** It is free text, it is already filled for
  every source, and it is where a reader expects the argument about what a source establishes.
- **Keep `role` for surfaces.** Its sparseness is the design, not a gap.
- **The real gap is `challenges: 0`.** No amount of typing fixes that; it needs evidence.

## What was not done

No schema change, no enum change, no record edit. This is an assessment; each change above needs
a decision record.
