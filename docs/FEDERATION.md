# Federation prototype

A file exchange between independently governed nodes. Not a network, not a service, and not
a claim that two communities are already federating.

## What a bundle is

```sh
python3 scripts/oln.py federate-export --out /tmp/oln-bundle
```

That writes two files:

| File | Contents |
|---|---|
| `federation.json` | Manifest: node id and name, repository, export date, licence, sharing policy, record count, `resources_sha256` |
| `resources.json` | Approved public records in their exported shape, including `origin` where a record itself came from elsewhere |

The manifest's hash covers `resources.json` exactly, so a bundle that has been edited in
transit is refused rather than imported.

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
   maintainer approves them, so an import cannot publish anything.
7. A local record with the same id is never overwritten. An identical peer revision is
   skipped; a different peer revision is skipped with a note that it needs manual review.
8. Evidence is accepted only if it was public and approved at the source.

## Independent annotations

The originating node's text is never edited here. This node's reading goes in `annotations`:

```sh
python3 scripts/oln.py annotate <record-id> --body "Why this matters here" --by "Maintainer"
```

Annotations on an approved record are staged for review like any other published change.
Annotations received from a peer are deliberately **not** imported: they belong to that node,
and merging them would blur whose reading is whose.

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

## Limits

- **No discovery and no subscription state.** A peer is a directory someone hands you.
- **No incremental sync.** Re-import re-scans the bundle; unchanged records are skipped, but
  changed peer records are not updated automatically.
- **No authentication.** The hash detects corruption, not a malicious sender.
- **Ids are global.** A peer record keeps its id; a collision is skipped rather than renamed.
- **Public only.** Team and private scopes are never exported.
- **No provenance chain beyond one hop.** A record re-exported by a peer carries its
  `origin`, but the demo does not resolve transitive sources.
