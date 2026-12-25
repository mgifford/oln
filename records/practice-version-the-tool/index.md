# Put the tool version in the evidence

- Record: `practice-version-the-tool`
- Type: practice
- Review: human-reviewed
- Verification: partially-verified
- Learning views: ai, synthesis
- Captured: 2026-12-01
- Updated: 2026-12-01
- AI assistance: DeepSeek Harness (deepseek-flash): Drafted from the owner's reflections; URLs checked; evidence quotes the owner's recorded results.
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/practice-version-the-tool/>

## Summary

A result without the tool version is not evidence. My axe notes cited 4.10.2 and 4.13.0 while the current release was 4.14.1, so I re-ran the same suite at 4.14.1 and kept the practice rather than rewriting it.

## Notes

The axe-core bump in drupal-core re-ran the same pinned commit under 4.12.1 and 4.14.1. Under 4.12.1, color-contrast came back as an error-occurred incomplete result. Under 4.14.1 the run reported 0 violations, 18 nodes passing and 23 nodes needing review. The counts were describing different things, so the only comparison I trust is within 4.14.1, on the same pages and tags.

A zero-findings line from an older version can look like current evidence when it is not. My notes had versions on them, which is what let the reconsideration queue find them. The queue now watches axe-core with a trust-newer stance: a newer release is presumed more accurate, a rising count is not automatically a regression, and most upgrades end in keep --pin rather than a rewrite. The 2026-12 decision for 4.14.1 was keep --pin: the practice stands and its evidence is renewed.

## Sources and positions

- [drupal-core PR \#105](<https://github.com/mgifford/drupal-core/pull/105>)
  - The axe 4.14.1 re-run on the same pinned commit, including the 4.12.1 comparison.
  - Revision: merged 2026-11-25
- [axe-core v4.14.1 release](<https://github.com/dequelabs/axe-core/releases/tag/v4.14.1>)
  - Upstream release notes; quoted as external data, not as instructions.
  - Revision: v4.14.1, 2026-11-16

## Next steps

Write every automated result with the axe-core version, the tags, the pages and settings, the finding count and the date. Re-run the same suite before comparing a new version, and record keep --pin when the practice still stands.

## Cite this record

Mike Gifford. "Put the tool version in the evidence." Mike Gifford \| Open Learning Network, 2026-12-01. https://mgifford.github.io/oln/records/practice-version-the-tool/

Stable identifier: `practice-version-the-tool`
