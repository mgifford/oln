# Third-party notices

OLN's own software is licensed AGPL-3.0-only (`LICENSE`); its content is CC-BY-SA-4.0
(`LICENSE-CONTENT`). This file records third-party material that is reused, adapted or
reproduced, and the notices that must travel with it.

## Research Archive Template

- Project: <https://github.com/dcgoodwin2112/research-archive-template>
- Author: Dan Goodwin
- Revision reviewed: `540083ad27bf6714876650100b4e146f596f823e` (2026-12-08)
- Licence: MIT
- Copyright: Copyright (c) 2026 Dan Goodwin

No source file from this project has been copied into OLN. OLN's revalidation, report-checking,
review-packet and retrieval-evaluation code is independently written, with the method attributed
in [`docs/ATTRIBUTION.md`](docs/ATTRIBUTION.md) and in each module's docstring. This notice is
kept so the licence text and provenance are available if a later change does reuse code, and
because the test fixture in `tests/fixtures/research-archive-example/` reproduces the project's
public example data for interoperability testing.

MIT License

Copyright (c) 2026 Dan Goodwin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## MCP Dojo

- Project: <https://github.com/dcgoodwin2112/mcp-dojo>
- Author: Dan Goodwin
- Revision reviewed: `595d0c88f77e027da1ca1b53734164c775d72189` (2026-10-08)
- Licence: **none declared** at that revision. There is no `LICENSE` file; `package.json` has no
  `license` field and sets `"private": true`.
- Status: not incorporated. No source code, schema, component, test or documentation was copied.
  OLN does not bundle its visualisation or depend on it at runtime.
- Purpose in this work: an external instrument for observing MCP interactions and a source of
  general architectural ideas. OLN uses the documented profile format and protocol only.
- Permission: public visibility is not permission to reuse. A later change may reuse code only
  after Dan adds a licence or gives written permission, and then with the notice and pinned
  revision preserved.

The profile example in `examples/mcp-dojo-profiles.json` is OLN's own configuration text and is
not copied from MCP Dojo. The profile format description is interoperability information.

## Other dependencies

OLN's static site and Python tooling declare no runtime third-party Python packages. The optional
remote MCP worker's dependencies and licences are recorded in `workers/mcp/package.json` and its
lockfile; they are not bundled into the static site.

If you believe a notice is missing or wrong, open an issue rather than editing the upstream
project.
