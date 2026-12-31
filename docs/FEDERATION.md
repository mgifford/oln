# Federation prototype

A file exchange between independently governed nodes. Not a network, not a service, and not
a claim that two communities are already federating.

## What a bundle is

```sh
python3 scripts/oln.py federate-export --out /tmp/oln-bundle
```

The export writes three files.

| File | Contents |
|---|---|
| `federation.json` | Manifest: node id and name, repository, export date, licence, sharing policy, record count, `resources_sha256` |
| `resources.json` | Approved public records in their exported shape, including `origin` where a record itself came from elsewhere, and `claims` with their evidence |
| `sources.json` | The source catalogue: one entry per unique source with the records citing it |

A published site can supply the manifest and records directly. Keep both files from
the same build, including the final newline. The site's v2 manifest has a
`snapshot_id`, and its `resources_sha256` covers the UTF-8 JSON including that
newline. The v2 command-line exporter hashes the JSON before appending the newline.
The reader checks the format indicated by the manifest before importing records.

## What import guarantees

```sh
python3 scripts/oln.py federate-import /tmp/oln-bundle --dry-run
python3 scripts/oln.py federate-import /tmp/oln-bundle
```

1. The manifest version must be one this node reads (currently 2).
2. The records hash must match the manifest.
3. A node may not import its own bundle.
4. Every record is validated against this node's schema.
5. Blocked domains (X, Grok, Grokipedia) and contact-detail rules apply to received text.
6. Received records land as **pending public records** with an `origin` block: peer id,
   original record id, a revision hash and the import date. They are proposals until a
   maintainer approves them, so an import cannot publish anything. The origin block also
   keeps the peer's review status, `needs_review` flag and verification state so they are
   not confused with this node's review.
7. A local record with the same id is never overwritten. An identical peer revision is
   skipped. A different peer revision is reported as changed and left unreviewed; the
   local text is not replaced. For an approved local record, the import stages an origin
   update that records the available revision; the origin record is never edited.
8. Evidence is accepted only if it was public and approved at the source.
9. Public context travels with the record: `learning`, `assisted_by`, `ai_processing`,
   `redistribution`, `relations`, `research_round`, `supersedes`, experiment fields and
   source revisions. The receiving node can respect permissions without a private file.

## Independent annotations

The originating node's text is never edited here. This node's reading goes in `annotations`,
each with an id, the node that made it, the date and the revision it responded to:

```sh
python3 scripts/oln.py annotate <record-id> --body "Why this matters here" --by "Maintainer"
```

A peer's annotations arrive as **readings**: same body, the peer's node id, and the import
date. They are never merged into local annotations. Export carries this node's annotations and
strips readings, so a bundle is one hop of interpretation, not a chain.

## Differences and reconciliation

Two nodes may read the same record differently. That is allowed, visible, and tracked:

```sh
python3 scripts/oln.py reconcile <record-id> open --note "A reads it as X; we read it as Y"
python3 scripts/oln.py reconcile <record-id> converged --note "Agreed after checking the spec"
python3 scripts/oln.py reconcile <record-id> accepted-divergence --note "Different scope, on purpose"
```

A difference can be recorded against one claim rather than the whole record:

```sh
python3 scripts/oln.py reconcile <record-id> open --claim <claim-id> --note "Nodes differ here"
```

`open` differences are listed by `annotations`; anything else requires a note saying why. The
reconciliation state travels in the bundle, so the peer sees how the difference was resolved.
Reconciling a published record stages an update like any other change.

## Shared sources

Source ids are derived from the normalised URL, so an import can tell you that a peer cites a
document you already cite. The import report names the local record:

```
Sources already cited here: 1
  ~ https://example.org/shared (also cited by local-record)
```

That is the smallest useful form of "we are talking about the same thing"; the readings can
still differ, and that difference is what `reconciliation` records.

## Unsubscribing

```sh
python3 scripts/oln.py federate-remove node-a --dry-run
python3 scripts/oln.py federate-remove node-a
```

Removes only records whose `origin.node` matches. Local records are untouched.

## Two-node demonstration

```sh
# node A exports
python3 scripts/oln.py --root /tmp/oln-a federate-export --out /tmp/oln-bundle
# node B imports as proposals
python3 scripts/oln.py --root /tmp/oln-b better federate-import /tmp/oln-bundle
# node B reviews one and adds its own reading
python3 scripts/oln.py --root /tmp/oln-b approve alpha --yes
python3 scripts/oln.py --root /tmp/oln-b annotate alpha --body "Relevant to our programme"
# node B withdraws
python3 scripts/oln.py --root /tmp/oln-b federate-remove node-a
```

`tests/test_federation.py` runs exactly this, including tampering, id collisions and
unsubscription.

The `origin` block is visible in the record HTML, Markdown, JSON and MCP results, along
with the source revision. If a later bundle reports a newer revision, the import reports
the old and new revision and stages an origin update for review; a person applies it
before the page says "Remote revision … is available and needs review". The local text
is unchanged.
The [community-node guide](COMMUNITY-NODES.md) covers a minimal node declaration, the
RFC-style proposal process and a synthetic two-node example.

## Fetching a diff

A source change can be reviewed without leaving the issue: `check-sources` prints the commit's
changed files and a bounded patch for GitHub-tracked sources. Web pages report the revision
change only. See ADR 0011.

## Limits

- **No peer discovery and no subscription state.** A peer is a directory someone hands you.
  Machine-readable discovery (`server.json`, `server-card.json`, `discovery.json`) describes
  this node's public service; it does not discover other OLN nodes or prove their identity.
- **No incremental sync.** Re-import re-scans the bundle; unchanged records are skipped, but
  changed peer records are not updated automatically. Their new revision is reported and,
  for an approved local record, the origin metadata update is staged for review.
- **No authentication.** The hash detects corruption, not a malicious sender.
- **Ids are global.** A peer record keeps its id; a collision is skipped rather than renamed.
- **Public only.** Team and private scopes are never exported.
- **No provenance chain beyond one hop.** A record re-exported by a peer carries its
  `origin`, but the demo does not resolve transitive sources.
