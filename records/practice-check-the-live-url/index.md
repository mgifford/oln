# Check the live URL, not just the build

- Record: `practice-check-the-live-url`
- Type: practice
- Review: human-reviewed
- Verification: partially-verified
- Learning views: ai, synthesis
- Captured: 2026-12-01
- Updated: 2026-12-01
- AI assistance: DeepSeek Harness (deepseek-flash): Drafted from the owner's reflection; URLs checked; evidence quotes the owner's recorded results.
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/practice-check-the-live-url/>

## Summary

My accessibility script claimed 19 pages, but the splash page it named was never scanned: the root URL redirects to /en/. I now assert the landed path and check live URLs, because a page count can hide a page that was never visited.

## Notes

The DI.DAY post-merge review ran axe in Firefox and Chromium and got 0 findings across 19 pages at 6 settings, and the build was clean. Instrumenting the script's own navigation showed that requesting / redirects to /en/, so the splash page was never scanned even though it was counted. Checking the live URLs found a sitemap and robots.txt 404, a duplicated splash title, and missing per-page descriptions that the build checks did not see.

The follow-up work asserted the landed path, including a German locale run where the redirect does not happen, and built the sitemap from the page collection rather than assuming it. The lesson was not to trust the count in my own report.

## Sources and positions

- [DiDay commit cd744ae](<https://github.com/mgifford/DiDay/commit/cd744aec30a8f48698fe02fe1022a00a381bcb9b>)
  - The reviewed merge state for the 2026-11-01 post-merge review.
  - Revision: cd744ae
- [DI.DAY live site](<https://diday.ca/en/>)
  - The live bilingual site where the splash redirect and missing discovery files were observed.

## Next steps

Log the landed path for every page in the run and make an unexpected redirect or a missing live URL fail the check instead of passing silently.

## Cite this record

Mike Gifford. "Check the live URL, not just the build." Mike Gifford \| Open Learning Network, 2026-12-01. https://mgifford.github.io/oln/records/practice-check-the-live-url/

Stable identifier: `practice-check-the-live-url`
