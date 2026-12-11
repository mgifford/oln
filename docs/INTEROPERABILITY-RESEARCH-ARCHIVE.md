# Research Archive interoperability (prototype)

OLN can learn from a Research Archive installation without merging the projects, adopting its
schema, or importing an entire archive. This page records the smallest useful experiment:
select a few public records, map them to OLN proposals, preserve the original identifiers and
verification vocabulary, and require OLN review before anything is published.

The adapter is `core/ra_import.py`; the command is `import-research-archive`. It reads a local
checkout and never writes to it.

## Mapping, validated against the schemas

| Research Archive | OLN | What survives | What does not |
|---|---|---|---|
| Source (`sources.jsonl`) | `resource` record with one source URL and `position` | title, URL, publisher, date, credibility note, type, verification wording (under `upstream.status`) | The archive's theme vocabulary is not translated into OLN topics. |
| Key point (`points.jsonl`) | `claim` plus `evidence` | point text, exact quotation, locator, extraction and check notes, source revision and capture hash | A point's `status: checked` is **not** translated to `confirmed`; the claim is `unreviewed`. |
| Fact (`facts.jsonl`) | Claim candidate with the promoting point's quotation as evidence | fact text, caveat, as-of, source ids, recheck date | OLN does not add a facts database; a fact is not a new record type. |
| Question (`questions.jsonl`) | `question` record | question, why it matters, what would settle it, answer, status | `dropped` becomes OLN `abandoned`. |
| Conflict (`conflicts.jsonl`) | `disagreement` record with `relationship: normative-disagreement` | what the points disagree about, status and resolution | A `not-a-conflict` upstream result is preserved in the notes; it is not silently dropped. |
| Research round | `research_round` block on a question or experiment | scope, exclusions, collaborators | No round record type; no note file copy. |
| Verification log | `review.note`, `review_history`, `upstream.status` | the original checker words and result | No claim is marked verified by the import. |
| Recaptured source | Evidence revalidation state | URL, hash, date, quote | The importer does not fetch or recapture; that is `revalidate`. |

The mapping is a proposal, not a claim that the vocabularies mean the same thing. The archive's
`verified` describes the record against a saved copy; it does not say the source is right, and it
is not OLN's `verified`. That is why `upstream.status` keeps the original words and every imported
claim starts `unreviewed`.

## The experiment

```sh
python3 scripts/oln.py import-research-archive /path/to/research-archive \
  --source plain-writing-act --point p001 --point p002 --fact f001 \
  --question q001 --conflict c001
```

The run:

- imports only the ids named on the command line;
- requires a point's source to be selected with `--source` (no hidden dependency pulling);
- creates `pending`, `public` records with `upstream` provenance (project, URL, pinned revision,
  MIT licence, original ids, content hash);
- preserves the exact quotation and the capture hash in the evidence;
- keeps a conflict as a disagreement, including a `not-a-conflict` resolution;
- reports duplicates and changed upstream records instead of overwriting them;
- runs identically twice (except `captured_at`), and leaves the archive unchanged.

Tests use the public example data copied to
`tests/fixtures/research-archive-example/` with its revision and licence in the fixture README.
They cover selection, duplicate detection, changed records, determinism, private/undefined
fields and validation of the resulting pending records.

## Why not import the JSONL directly as OLN records

The archive's internal files are the right source of truth for the archive and the wrong
interface for another project. They encode assumptions OLN does not share: a single source copy,
a point id namespace, a facts sheet, a verification level. Coupling OLN to them would make every
upstream internal change an OLN breakage.

A small export format would be better. A candidate, offered for discussion rather than imposed:

```json
{
  "format": "research-archive-export/1",
  "archive": {"name": "...", "revision": "...", "license": "..."},
  "generated": "2026-12-09",
  "selection": ["source-id", "p001", "f001", "q001", "c001"],
  "records": [
    {"kind": "source", "id": "...", "fields": {}},
    {"kind": "point", "id": "p001", "source_id": "...", "fields": {}},
    {"kind": "fact", "id": "f001", "fields": {}},
    {"kind": "question", "id": "q001", "fields": {}},
    {"kind": "conflict", "id": "c001", "fields": {}}
  ]
}
```

The export should state the archive revision and licence, carry its verification vocabulary
unchanged, and make the selection explicit. It should not include saved source copies by default.
Whether such a format is worth maintaining is a question for Dan, not a decision OLN can make.

## Limits

- The prototype maps five record kinds. Requirements, commitments and the tracker are not
  imported; OLN has no equivalent, and inventing one is out of scope.
- The importer trusts the archive's public JSONL shape. It validates selected ids and URL safety,
  not every upstream field.
- The licence of the source **content** is separate from the MIT licence of the archive software.
  OLN does not republish the source text; it records a short quotation with a link, and a reviewer
  must check the source's own terms before publication.
- The adapter is not wired into the build or a scheduled job. It is an on-demand experiment.
- Nothing has been proposed, opened or submitted upstream. See
  `docs/INTEROPERABILITY-RESEARCH-ARCHIVE.md` and the unpublished note for Mike to share with Dan.
