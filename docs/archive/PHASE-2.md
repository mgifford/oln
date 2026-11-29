# Phase 2: source monitoring

Status as of 2026-11-29. Deterministic detection first; no AI, no imports, no automatic
edits to knowledge records.

## What is implemented

| Capability | Where | Evidence |
|---|---|---|
| Registry with type, topic, trust, licence and cadence per source | `config/sources.json` | 17 entries |
| Registry validation (unique id, safe URL, known type) | `core/sources.py` | `tests/test_sources.py` |
| Deterministic revision per source type | `core/sources.py` | 11 repository commits, 2 web ETags |
| Detected state kept separately from reviewed state | `reports/source-state.json` | 13 sources, baseline reviewed |
| `check-sources` refresh, with `--dry-run` | `core/cli.py` | exits 1 when anything needs review |
| `review-source` records the reviewed revision, reviewer, date and the records it affects | `core/cli.py` | 17 baseline reviews, each linked to a record |
| `changes` reports divergence offline | `core/cli.py` | exits 0 when clean |
| Weekly workflow that opens one issue and closes it on recovery | `.github/workflows/source-check.yml` | manual dispatch |

Observed at the latest run: 17 sources checked, 0 errors — 5 tracked at repository level,
9 at file level and 3 by ETag. All 17 are reviewed and each names the record it would change.

### Repository or file

A repository revision changes on any push. A busy repository therefore reports noise:
`drupal-core-lab` produced a change within three minutes of the first baseline, and it would
do so most days. Nine sources are now tracked at file level instead:

| Tracked file | Why that file |
|---|---|
| `ACCESSIBILITY.md/examples/TRUSTED_SOURCES.yaml` | The canonical source registry |
| `accessibility-skills/docs/OPERATING_MODEL.md` | The sync model this node mirrors |
| `agent-skills/skills/frontend-a11y/SKILL.md` | The skill the disabled-controls research question cites |
| `zivtech/.../a11y-test/SKILL.md` | The testing method this node references |
| `drupal-core-lab/reports/issues/FOCUS.md` | The focus ranking, not every commit |
| `open-scans`, `vital-core` READMEs | The project's own statement of what it is |
| `axe-core/CHANGELOG.md` | Releases, not commits |
| `playwright-mcp/README.md` | Documented capabilities |

File revision is the latest commit that touched the path (`commits?path=...&per_page=1`),
not the contents API: the contents API returns whole files and failed outright on
`axe-core`'s CHANGELOG for exceeding the read limit.

## How a revision is decided

| Source type | Revision |
|---|---|
| `github-repo` | SHA of the latest commit, with its commit date |
| `github-file` | SHA of the latest commit touching that path |
| `web` | `ETag`, else a content hash of the first 256 KB with `Last-Modified` noted |
| `feed` | content hash of the feed body |

The hash fallback means a page that changes only in a footer will still register as changed.
That is deliberate: a false "changed" costs one review, a false "unchanged" hides a real
change.

## What is deliberately not implemented

- **No ingestion.** A changed source produces a review task. Nothing is fetched into a
  record, quoted, or summarised.
- **No AI enrichment.** The provider layer is Phase 3 work and does not exist.
- **No per-branch awareness.** A commit to any branch counts as a revision for the path.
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

## Linking a change to the record it would affect

A review now names the records that depend on the source:

```sh
python3 scripts/oln.py review-source accessibility-trusted-sources \
  --record accessibility-md --note "Registry changed; record checked"
```

`reports/source-state.json` keeps `affects`, and the change report names both ends:

```
changed  accessibility-trusted-sources: 9902b661 -> 25a35462   affects accessibility-md (ACCESSIBILITY.md)
```

`review-source` refuses a record id that does not exist, so the link cannot point at nothing.

## Next slice

1. Point `github-file` entries at the few files that actually matter (for example
   `ACCESSIBILITY.md`'s trusted-sources registry) so a repository's unrelated activity does
   not create noise.
2. When a change is reviewed, open the affected record for editing rather than only naming
   it: the link exists, the editing step is still manual.
3. Only then consider enrichment: a changed source with no human review must never become a
   published claim.
