# Interaction recordings and provenance

An MCP interaction recording is evidence of what happened in one session. It is not a
publication, not a knowledge record and not proof that the current server or model will
reproduce the result. A replay shows an earlier interaction.

OLN does not add a second event-log standard. If a recording is kept, it is kept in the
producer's format (for example an MCP Dojo log saved by the user) and referenced from an OLN
experiment or lesson. Raw conversation histories are not ingested into `knowledge/` by default.

## What a recording must identify

| Field | Why |
|---|---|
| Research question | The task the recording is evidence about |
| MCP server identity and version | Which server answered |
| OLN knowledge snapshot and Git revision | Which corpus and code were used |
| Model, provider and client version | Which actor produced the answer |
| Recording date | When it happened |
| Evaluation methodology and level | What the recording can and cannot support |
| Recording reference (URL, private path or attachment id) | Where to find it |
| Relevant findings and review status | Whether a person reviewed it |
| Limitations | What the recording does not show |
| Nature | `original`, `redacted`, `reconstructed` or `synthetic` |

A **reconstructed** recording is built from logs after the fact and says so. A **synthetic**
recording is authored to teach a pattern and must never be presented as an observed session.

## MCP Dojo's log, as observed

MCP Dojo's event schema at the reviewed revision is append-only and validated at write time.
An imported log is a JSON object with `version: 2`, a `sessionId`, `recordedAt` and `events`.
The first event must be `session.started` at `t: 0`; `seq` must be gapless from 1; `t` must be
non-decreasing. Events carry an actor (`user`, `model`, `app`, `server`), a wall-clock time and
a session id. Types include session lifecycle, MCP initialization, capability lists, turns, user
and model text, tool calls and results, resource reads, prompts, context snapshots, raw JSON-RPC
frames, errors and annotations.

The importer bounds a file at 10 MB and 10,000 events. The recording is the source of truth for
the timeline, replay, capability diff and raw-frames drawer.

This description is recorded for interoperability and review. OLN has **not** copied the schema
or its implementation, and it does not validate against it as a dependency. MCP Dojo has no
declared licence at the reviewed revision.

## Why there is no OLN recording adapter yet

OLN's investigation scripts record server calls, byte counts and timings. They do not record
user messages, model turns, context snapshots, tool definitions sent to a model or wall-clock
event ordering. A faithful MCP Dojo log cannot be produced from them.

Producing one would require inventing model events and timing. That would violate the rule that
a manually constructed demonstration is not an executed evaluation. The adapter is therefore
**not implemented**. The conditions under which it would be useful are:

1. a real agent session recorded by a client, with its own event log;
2. permission or a licence that allows working with the format;
3. a demonstrated need to move a recording between tools, rather than reading it where it was
   produced.

If those conditions are met, a minimal adapter would:

- accept only a documented, versioned input and validate it before writing;
- preserve event order, request ids, server identity, snapshot and provenance metadata;
- preserve actual observations and reject missing required fields;
- support deterministic redaction and a redaction log;
- reject malformed, oversized or ambiguous input;
- never synthesise a model event, a protocol exchange or a timing measurement;
- label the result `original`, `redacted` or `reconstructed`;
- remain optional and outside the OLN build.

Prefer an upstream importer or a small documented exchange format over an OLN-specific fork.
A candidate exchange format is discussed in
[`docs/INTEROPERABILITY-RESEARCH-ARCHIVE.md`](INTEROPERABILITY-RESEARCH-ARCHIVE.md), but that is
for the Research Archive, not a claim that MCP Dojo should adopt it.

## Publication review

Recordings can contain far more sensitive material than a knowledge record. Do not assume that
credential redaction makes a whole recording safe. Before a recording is published, a person
must:

1. validate its structure against the producer's schema;
2. inventory every event type and check for unexpected types;
3. search for credentials, authorization headers, cookies and tokens;
4. review raw protocol frames, including headers;
5. review system instructions, user messages and attached resources;
6. search for personal information, client/organisation detail, private references and local
   filesystem paths;
7. verify that every quoted source may be redistributed under its own terms;
8. record every material redaction and its reason;
9. obtain explicit human publication approval.

Store recordings privately by default (`local/` is gitignored). A recording intended for public
use starts from public OLN data and a deliberately constructed question. Do not collect ordinary
visitors' conversations or model context. Do not add persistent production logging to support a
demonstration.

## Negative tests

When a recording workflow is implemented, tests must fail on:

- a private path, token or session identifier in a public export;
- a private record or evidence item in a bundle;
- a recording whose events are out of order or whose `seq` is not gapless;
- a reconstructed recording presented as original;
- an annotation or system instruction that contains private client material;
- an oversized or malformed import.

Until then, OLN's existing privacy tests cover the public record, claims, graph and MCP surfaces;
they do not certify an external recording.

## Publication rights

MCP Dojo has no declared licence at the reviewed revision. A recording of an OLN session is OLN
content and may be published with OLN's content licence if it contains no third-party material
that cannot be redistributed. A recording of MCP Dojo's interface is not automatically OLN's to
publish. Ask Dan before publishing a screenshot, a recording or a derived fixture that includes
his application.
