# 7. Federation starts as a file bundle, and import is a proposal

Date: 2026-11-30
Status: accepted

## Context

The node published a federation manifest with no peers, no importer and no way to preserve
provenance. That is preparation, not federation. The audit's smallest useful demonstration was
two independent local nodes exchanging one record while preserving provenance and independent
annotations.

## Decision

A bundle is a directory: a versioned manifest with a hash of its records, and the approved
public records themselves. The receiving node treats import as a proposal:

- integrity checked before anything is read (version and hash);
- schema, blocked-domain and contact rules applied to every record;
- imported records are `pending`, never approved, so import cannot publish;
- provenance is recorded in `origin` (node, record, revision, date);
- local ids are never overwritten and collisions are skipped;
- annotations are local only, and the originating text is not edited;
- unsubscribing deletes only that peer's records.

## Consequences

- Two nodes can demonstrate exchange without a server, credentials or a shared database.
- The bundle shape exercises the record schema and the manifest version, which is the point:
  it shows what an exchange actually needs.
- The pending-import rule means a peer's approved record is not automatically trusted here.
- `resources.json` gained a matching hash in the public manifest, so every deployment already
  publishes something a peer can verify.

## Limits

Discovery, subscription state, incremental sync, authentication and transitive provenance are
out of scope. Ids are global and collisions are skipped rather than namespaced. None of this
is a federation network; it is the smallest thing that can be shown to work.
