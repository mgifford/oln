# 10. A source has a derived identity; the record keeps its own reading

Date: 2026-11-30
Status: accepted

## Context

Sources were embedded dictionaries keyed by URL string. The same document cited by two records
was two unrelated objects, so nothing could say "we both cite this source", and a peer bundle
could not match a source against a local one. The audit flagged this as the last structural gap
before federation could be meaningful.

## Decision

A source's identity is **derived, not stored**: `src-` plus the first ten hex characters of the
SHA-256 of the normalised URL (`scheme://host/path`, fragment dropped, trailing slash removed,
host lowercased). Two records citing the same document therefore share the id, while each keeps
its own `title` and `position`.

This publishes:

- `sources.json` — the catalogue: one entry per unique source with its titles and the records
  citing it;
- `/sources.html` — the same, readable;
- `id` on every source in `resources.json` and in peer bundles, with a `sources.json` alongside.

Import compares received source ids against the local catalogue and reports sources already
cited here, naming the local record.

## Consequences

- "We cite the same source" becomes checkable, at build time and between nodes.
- Record-level readings are preserved: the id says what the document is, not what this node
  thinks of it. Positions and titles stay per record.
- The catalogue exposes duplicate citations that were previously invisible. Today that is one:
  axe-core, cited by the resource record and by the experiment that ran it.
- No migration: ids are computed from the URL, so existing records gain them on the next build.

## Limits

- Identity is the URL, so a moved or renamed document becomes a new source. Redirects are not
  followed for identity.
- URLs that differ only in a meaningful query string are treated as different sources; URLs that
  differ only in a fragment are treated as the same.
- The catalogue has no revision or last-seen date; it describes this build of this node.
- Two different documents served from one URL cannot be distinguished.
