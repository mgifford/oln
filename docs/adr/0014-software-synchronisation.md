# 14. Software updates are a release directory, not a git merge

Date: 2026-11-30
Status: accepted

## Context

The template made it possible to start a node, but not to maintain one. A node that adopted the
software had no way to receive fixes to `core/`, the schemas or the tests without either
pulling a fork (which risks bringing another community's knowledge) or copying files by hand.
Software synchronisation and knowledge federation must stay separate operations.

## Decision

The shared software is versioned (`VERSION`) and packaged as a **release directory**: the files
plus `release.json`, a manifest with the version and a SHA-256 per shared file.

```sh
python3 scripts/oln.py export-template --out ../oln-release     # produces a release
python3 scripts/oln.py software-status                           # version, local divergence
python3 scripts/oln.py software-update --from ../oln-release     # dry run
python3 scripts/oln.py software-update --from ../oln-release --apply
```

Rules:

- Only shared paths are written: `core/`, `scripts/`, `schemas/`, `tests/`, `examples/`, the
  three documentation files, workflows, issue form, licences, `.gitignore` and `VERSION`.
- Knowledge, configuration, governance, reports, media, local drafts, `README.md`, the charter,
  status and decision records are protected. A release that lists them is ignored for those
  paths, not obeyed.
- Every file is hash-checked before copying. A release with a mismatch or a missing file is
  refused as a whole.
- The default is a dry run. `--apply` writes, after copying any replaced file to
  `local/backup/<timestamp>/` (gitignored).
- Version is informational, not enforced: a node may skip releases or diverge deliberately.

## Consequences

- A node can take a software fix without importing anyone's knowledge, and can see exactly what
  it would replace before doing it.
- Intentional local divergence is visible: `software-status` lists shared files that differ from
  the recorded release.
- The release manifest doubles as an integrity check for the template.
- No migration framework: if a future release changes a schema, the adopter must read the
  release notes and migrate records themselves. This is acceptable while the schema is stable.

## Limits

- No automatic update, no update notification, no release feed.
- No merge of local changes: a modified shared file is overwritten (and backed up), not merged.
- A single release directory, not a version history, so rollback means keeping an older release.
- No package registry, signing or provenance beyond the hashes.
