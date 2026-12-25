# Research Archive Template (Dan Goodwin)

- Record: `research-archive-template`
- Type: project
- Review: human-reviewed
- Verification: unverified
- Learning views: domain, research, ai
- Captured: 2026-12-09
- Updated: 2026-12-09
- Licence: MIT (upstream software); each cited source keeps its own licence.
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record text from the cited upstream files; a person must review and approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/research-archive-template/>

## Summary

An independently maintained MIT-licensed research archive that captures sources, extracts quoted key points, has a second reader check them, promotes checked points to facts and validates reports against those facts. OLN adapted several of its practices with attribution; the projects remain independent.

## Notes

The Research Archive Template is a working archive for one sustained research effort. It keeps saved source copies, a facts sheet and a small command-line toolkit, then publishes a static site and a read-only MCP server.

OLN drew on its revalidation comparison, report-checking approach, known-answer evaluation shape, blind second-reader practice and research-round shape. OLN did not adopt the archive schema, the facts database, the saved-copy store, the site generator or the MCP implementation. See docs/ATTRIBUTION.md and docs/analysis/research-archive-comparison-2026-12-09.md.

This is a related project, not a partnership, sponsorship or endorsement. Dan Goodwin and Mike Gifford are colleagues at CivicActions working on complementary approaches; the projects remain independently maintained.

## Claims

### Dan Goodwin maintains the Research Archive Template and licenses it under MIT.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The template separates a source, its extracted key points and the facts a checked point can support.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Its method requires a different reader to check each point and forbids checking your own points under another name.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Its recapture tool compares a new copy with the copy held and marks points whose quotation is gone as stale.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Its report check compares report numbers and quotations against a facts sheet.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Its search evaluation uses known-answer questions, and an empty expectation means the search should return nothing.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OLN adapted the revalidation, report-checking, known-answer evaluation and blind-review practices, and records each adaptation in its attribution register.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [Research Archive Template repository](<https://github.com/dcgoodwin2112/research-archive-template>)
  - The project README describes the archive and its tools.
  - Revision: 540083ad27bf6714876650100b4e146f596f823e
- [Method](<https://github.com/dcgoodwin2112/research-archive-template/blob/540083ad27bf6714876650100b4e146f596f823e/METHOD.md>)
  - How research is done in the archive and what each file holds.
  - Revision: 540083ad27bf6714876650100b4e146f596f823e
- [Instructions for AI agents](<https://github.com/dcgoodwin2112/research-archive-template/blob/540083ad27bf6714876650100b4e146f596f823e/AGENTS.md>)
  - The query-first workflow, independent checking rules and untrusted-data boundary.
  - Revision: 540083ad27bf6714876650100b4e146f596f823e
- [recapture.py](<https://github.com/dcgoodwin2112/research-archive-template/blob/540083ad27bf6714876650100b4e146f596f823e/tools/recapture.py>)
  - Fetches a page again, keeps a changed copy and tests each quotation.
  - Revision: 540083ad27bf6714876650100b4e146f596f823e
- [check\_reports.py](<https://github.com/dcgoodwin2112/research-archive-template/blob/540083ad27bf6714876650100b4e146f596f823e/tools/check_reports.py>)
  - Checks report numbers and quotations against the facts sheet.
  - Revision: 540083ad27bf6714876650100b4e146f596f823e
- [eval\_search.py](<https://github.com/dcgoodwin2112/research-archive-template/blob/540083ad27bf6714876650100b4e146f596f823e/tools/eval_search.py>)
  - Measures search against known-answer questions.
  - Revision: 540083ad27bf6714876650100b4e146f596f823e
- [MIT licence](<https://github.com/dcgoodwin2112/research-archive-template/blob/540083ad27bf6714876650100b4e146f596f823e/LICENSE>)
  - MIT licence, copyright Dan Goodwin.
  - Revision: 540083ad27bf6714876650100b4e146f596f823e
- [Open Learning Network repository](<https://github.com/mgifford/oln>)
  - OLN repository: docs/ATTRIBUTION.md, docs/analysis/research-archive-comparison-2026-12-09.md and docs/ATTRIBUTED-LEARNING.md (2026-12-09 collaboration change).
  - Revision: working tree 2026-12-09 (resolves after merge)

## Related records

- [attributed-learning](<https://mgifford.github.io/oln/records/attributed-learning/>)

## Next steps

Review the attribution and comparison with Dan; run the selective import against a public example; agree whether a small export format is worth maintaining upstream.

## Cite this record

Mike Gifford. "Research Archive Template (Dan Goodwin)." Mike Gifford \| Open Learning Network, 2026-12-09. https://mgifford.github.io/oln/records/research-archive-template/

Stable identifier: `research-archive-template`
