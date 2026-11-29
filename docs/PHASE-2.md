# Phase 2: source monitoring

Status as of 2026-11-29. Deterministic detection first; no AI, no imports, no automatic
edits to knowledge records.

## What is implemented

| Capability | Where | Evidence |
|---|---|---|
| Registry with type, topic, trust, licence and cadence per source | `config/sources.json` | 13 entries |
| Registry validation (unique id, safe URL, known type) | `core/sources.py` | `tests/test_sources.py` |
| Deterministic revision per source type | `core/sources.py` | 11 repository commits, 2 web ETags |
| Detected state kept separately from reviewed state | `reports/source-state.json` | 13 sources, baseline reviewed |
| `check-sources` refresh, with `--dry-run` | `core/cli.py` | exits 1 when anything needs review |
| `review-source` records the reviewed revision, reviewer and date | `core/cli.py` | 13 baseline reviews recorded |
| `changes` reports divergence offline | `core/cli.py` | exits 0 when clean |
| Weekly workflow that opens one issue and closes it on recovery | `.github/workflows/source-check.yml` | manual dispatch |

Observed at the first run: 13 sources checked, 13 new, 0 errors — 11 resolved to a commit
SHA through the GitHub API, 2 to an ETag. All 13 were then reviewed as a baseline.

## How a revision is decided

| Source type | Revision |
|---|---|
| `github-repo` | SHA of the latest commit, with its commit date |
| `github-file` | blob SHA from the contents API |
| `web` | `ETag`, else a content hash of the first 256 KB with `Last-Modified` noted |
| `feed` | content hash of the feed body |

The hash fallback means a page that changes only in a footer will still register as changed.
That is deliberate: a false "changed" costs one review, a false "unchanged" hides a real
change.

## What is deliberately not implemented

- **No ingestion.** A changed source produces a review task. Nothing is fetched into a
  record, quoted, or summarised.
- **No AI enrichment.** The provider layer is Phase 3 work and does not exist.
- **No per-file monitoring inside a repository.** A repository revision changes whenever any
  branch is pushed, so a busy repository will always look changed. Monitoring a specific
  file (`github-file`) is available but not yet used for any entry.
- **No transitive peers.** `config/network.json` remains unused.
- **No licence re-check.** The registry holds the licence recorded at review time; a licence
  change is only visible if a human looks at the repository.

## Limitations

- GitHub API calls are unauthenticated locally (60 per hour) and authenticated in CI. A
  rate-limited run reports errors rather than false changes.
- `review-source` refuses a detection older than today, because reviewing yesterday's
  revision while a newer one exists would record a review that never happened. This caught
  a real case: `drupal-core-lab` gained a commit between the baseline and the first review.
- `web` sources cannot distinguish a cosmetic change from a substantive one. That judgement
  stays with the reviewer.
- State lives in `reports/source-state.json` and is committed, so a revision change is a
  reviewable diff. It is machine-written; do not hand-edit it.

## Next slice

1. Point `github-file` entries at the few files that actually matter (for example
   `ACCESSIBILITY.md`'s trusted-sources registry) so a repository's unrelated activity does
   not create noise.
2. When a change is reviewed, allow the reviewer to link the record that should be updated,
   so "changed source" and "record to revise" are one step.
3. Only then consider enrichment: a changed source with no human review must never become a
   published claim.
