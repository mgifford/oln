# Interoperability assessment

What OLN should reuse, reference, integrate, or deliberately not duplicate.
Verified on 2026-11-29 against live repositories; every project listed exists and none
is archived. Licences are the repository's stated SPDX identifier.

| Project | What it is | Licence | Last push | OLN stance |
|---|---|---|---|---|
| [ACCESSIBILITY.md](https://github.com/mgifford/ACCESSIBILITY.md) | Agent guidance format; hosts the canonical trusted-sources registry | MIT | 2026-11-15 | Integrate (canonical corpus) |
| [accessibility-skills](https://github.com/mgifford/accessibility-skills) | Role skills plus the cross-repo sync/review model | AGPL-3.0 | 2026-11-12 | Reference the model, do not fork the code |
| [upstream-first](https://github.com/mgifford/upstream-first) | Skill for fixing upstream rather than working around it | MIT | 2026-10-30 | Reuse |
| [agent-skills (Mike Mai)](https://github.com/mikemai2awesome/agent-skills) | Frontend/platform skills with native-first a11y guidance | MIT | 2026-11-11 | Reference |
| [zivtech/accessibility-skills](https://github.com/zivtech/accessibility-skills) | Audit, testing, screen-reader review and draft-ACR skills | GPL-3.0 | 2026-11-27 | Reference; do not duplicate |
| [open-scans](https://github.com/mgifford/open-scans) | Multi-engine scanner with published comparison reports | AGPL-3.0 | 2026-11-27 | Integrate as a service |
| [vital-core](https://github.com/mgifford/vital-core) | Recurring website quality monitoring | AGPL-3.0 | 2026-11-27 | Integrate as a service |
| [drupal-core-lab](https://github.com/mgifford/drupal-core-lab) | Reproducible before/after Drupal environments | GPL-3.0 | 2026-11-29 | Reference; out of OLN scope |
| [record-a-goose-sighting](https://github.com/mgifford/record-a-goose-sighting) | Deliberately broken site for training | MIT | 2026-11-28 | Reference as an external fixture |
| [wcag-spine](https://github.com/mgifford/wcag-spine) | WCAG 2.2 AA split by automated vs manual testing | AGPL-3.0 | 2026-11-28 | Reference and link |
| [FASTER](https://github.com/mgifford/FASTER) | Experimental evidence-assisted review | AGPL-3.0 | 2026-11-26 | Reference |
| [axe-core](https://github.com/dequelabs/axe-core) | Automated accessibility rule engine | MPL-2.0 | 2026-11-25 | Integrate as a dependency |
| [playwright-mcp](https://github.com/microsoft/playwright-mcp) | Browser automation exposed to agents | Apache-2.0 | 2026-11-27 | Integrate |
| [karakeep](https://github.com/karakeep-app/karakeep) | Self-hosted bookmark app with AI tagging | AGPL-3.0 | 2026-11-28 | Reference only |
| [linkwarden](https://github.com/linkwarden/linkwarden) | Self-hosted collaborative bookmark manager | AGPL-3.0 | 2026-11-26 | Reference only |
| [linkding](https://github.com/sissbruecker/linkding) | Minimal self-hosted bookmark manager | MIT | 2026-11-13 | Reference only |

## Reuse in practice

The bookmark apps above are a **handoff**, not a dependency. `export-bookmarks` writes the
Netscape bookmarks format that Linkding, Linkwarden, Shaarli and browsers import, with each
source's position and the records that cite it:

```sh
python3 scripts/oln.py export-bookmarks --out bookmarks.html
```

OLN keeps review, claims and evidence; the library keeps capture, tagging and archiving. The
other direction also exists: `import-bookmarks` reads any Netscape export into **private
drafts**, skipping sources already recorded or already drafted, so a library can be the inbox.

```sh
python3 scripts/oln.py import-bookmarks ~/Downloads/bookmarks.html --topic indigenous-health
```

There is no API integration and nothing is published by the import — a library is the inbox,
not the publisher.

## Concrete artefacts worth reusing

1. **`ACCESSIBILITY.md/examples/TRUSTED_SOURCES.yaml`** (MIT) is already a machine-readable
   registry with ownership, authority, jurisdiction, licence, review date and AI-use
   restrictions per source. OLN should consume it rather than maintain a second registry.
   The individual source licences — not the MIT licence of the container repository —
   govern the sources it describes.
2. **`accessibility-skills` sync model** (`docs/OPERATING_MODEL.md`, `docs/SYNC_WORKFLOW.md`,
   `skills/*/SYNC.md`, `scripts/sync-check.sh`): "synchronization means reviewed alignment",
   with a recorded canonical source and reviewed commit per skill. OLN's source monitoring
   should copy this vocabulary and the reviewed-revision discipline, not its AGPL code.
3. **axe-core and playwright-mcp** as dependencies. MPL-2.0 is file-level copyleft: modify
   axe source files and those files must be published; Apache-2.0 requires carrying its
   `NOTICE` and grants a patent licence.

## Deliberately not duplicated

- **A second trusted-sources registry.** A competing copy is the documented failure mode
  in `accessibility-skills`: duplicate registries drift and disagree.
- **A WCAG 2.2 or ACT-rule corpus.** The standard text belongs to W3C; OLN cites and links.
- **A skill catalogue or sync-metadata engine.** Two skills repositories already cover
  role skills and reviewed alignment.
- **An axe/Playwright engine or a bookmark-store backend.** Use the existing tools; fork
  only to fix them upstream.

## Redistribution cautions

Code licences clear the code, not the payload. The registry may be redistributed under MIT
while the sources it lists remain under their own terms. Guides that quote W3C or ACT text,
third-party screenshots or logos cannot be re-hosted merely because the containing
repository is permissive. `record-a-goose-sighting` is MIT but deliberately contains
failures and may bundle third-party assets: reference it by URL, never mirror it. Skills
derived from AGPL-3.0 `accessibility-skills` would make OLN a derivative work, so OLN links
to them instead.

## What this means for OLN

1. Records should carry `licence`, `redistribution` and `ai_processing` fields from the
   start, so a later importer cannot default to "allowed".
2. Source monitoring should record a reviewed revision separately from a detected revision,
   following the `SYNC.md` pattern.
3. Evidence should be referenced by URL and version, never copied into the repository.
