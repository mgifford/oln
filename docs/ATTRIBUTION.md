# Attribution and provenance

OLN learns from independently maintained projects. When an idea, a method or code comes from
someone else, the record says so, names the revision, and keeps the licence. Attribution is a
design constraint, not a credit line added at the end.

The authoritative list is [`config/attribution.json`](../config/attribution.json). This page
explains the policy and how to read the register. Third-party licence text is in
[`THIRD-PARTY-NOTICES.md`](../THIRD-PARTY-NOTICES.md).

## The categories

| Category | Meaning | What is required |
|---|---|---|
| `idea` | An approach suggested by reading another project; OLN's design and code are its own. | Name the upstream file and revision; say what was inspired and what was not copied. |
| `methodology-adapted` | A documented practice reshaped for OLN's model. | Name the upstream method, the OLN implementation, the differences and the limitations. |
| `code-adapted` | Upstream code changed for OLN. | Keep the copyright and licence notice in the file; record the original file and revision; add the adaptation comment. |
| `code-reused` | Upstream code used with little or no change. | Keep the notice, record the revision, and add the dependency or vendored file to the notices. |
| `independent` | OLN functionality that existed before the review or was designed independently. | Must **not** be attributed to the other project, even when the two look similar. |
| `reciprocal` | A candidate contribution back upstream. | Describe the proposal; do not imply it is agreed, opened or merged. |

A single collaboration can have entries in several categories. The Research Archive Template
has three `idea` entries, four `methodology-adapted` entries, one `reciprocal` entry covering
several candidate contributions, and one `independent` entry that explicitly protects OLN's own
prior work. MCP Dojo has three `idea` entries, one `reciprocal` entry and one `independent` entry;
it has no `methodology-adapted`, `code-adapted` or `code-reused` entry because no licence or
permission to reuse its code exists at the reviewed revision.

## What was verified

| | |
|---|---|
| Upstream | [Research Archive Template](https://github.com/dcgoodwin2112/research-archive-template) |
| Author | Dan Goodwin |
| Revision reviewed | `540083ad27bf6714876650100b4e146f596f823e` (2026-12-08) |
| Licence | MIT, [LICENSE at that revision](https://github.com/dcgoodwin2112/research-archive-template/blob/540083ad27bf6714876650100b4e146f596f823e/LICENSE) |
| Copyright | Copyright (c) 2026 Dan Goodwin |
| Verified | 2026-12-09 by reading the licence file at the pinned revision |

The licence permits use, modification, publication and sublicensing provided the copyright and
permission notice are retained. The full notice is reproduced in
[`THIRD-PARTY-NOTICES.md`](../THIRD-PARTY-NOTICES.md).

| | |
|---|---|
| Second upstream | [MCP Dojo](https://github.com/dcgoodwin2112/mcp-dojo) |
| Author | Dan Goodwin |
| Revision reviewed | `595d0c88f77e027da1ca1b53734164c775d72189` (2026-10-08) |
| Licence | **None declared.** No `LICENSE` file; `package.json` has no licence field and sets `"private": true` |
| Consequence | No MCP Dojo code, schema, component, test or documentation has been copied. Only documented interfaces and general concepts are used |

### Projects with no declared licence

Public source code is not automatically reusable. MCP Dojo is a useful instrument and a source of
architectural ideas, but without a licence or written permission OLN may not copy, adapt or
redistribute its code. OLN therefore:

- reads and cites the public repository;
- uses only the documented profile format and protocol;
- implements its own measurements, checks and documentation;
- records `idea` and `reciprocal` entries, never `code-*`;
- records the licence status at each revision.

If Dan adds a licence or gives written permission, a later change may add a `code-adapted` or
`code-reused` entry and preserve the notice. That has not happened.

## Code reuse in this collaboration

**No upstream code file was copied into OLN.** The revalidation, report-checking, review-packet,
retrieval-evaluation and MCP-evaluation implementations are OLN code. Their design borrows from
practices Dan documented in Research Archive and MCP Dojo; the register records that debt, and the
module docstrings say so. This is a factual statement, not a claim that the similarities are
trivial: a method can be valuable without its source file being copied, and the attribution must
be just as clear. MCP Dojo is additionally not licensed for reuse, so the boundary is also a
legal one.

If a later change does copy or adapt a file, the change must also:

1. add the entry to `config/attribution.json` with `code_reused` or `code_adapted`;
2. keep the upstream copyright and MIT notice in the file or in `THIRD-PARTY-NOTICES.md`;
3. include the comment block below with the real revision;
4. add a test that fails when the notice or revision is missing.

```python
# Adapted from Research Archive Template by Dan Goodwin.
# https://github.com/dcgoodwin2112/research-archive-template
# Upstream revision: 540083ad27bf6714876650100b4e146f596f823e
# Original license: MIT
# Adapted for OLN's federated evidence and publication model.
```

Git co-author trailers are not used: Dan did not author these OLN commits. Acknowledging a
method is not the same as claiming a person wrote the change.

## What the register does not mean

- It does not imply that Dan Goodwin, CivicActions or the Research Archive Template endorses
  OLN, its content or this collaboration.
- It does not imply a partnership, funding relationship or official sponsorship. The projects
  remain independently maintained.
- It does not transfer responsibility for OLN's claims to the upstream project. A method can be
  sound and an OLN application of it still be wrong.
- It does not make an upstream verification status an OLN verification status. Imported records
  keep the original wording under `upstream.status` and remain unreviewed in OLN until a person
  reviews them.

## Reviewing an entry

When changing an adaptation:

1. Re-read the upstream file at the revision in the register; if the revision moved, review the
   diff before updating the pin.
2. Check that the description of the adaptation still matches the code.
3. Check the licence and the notices are still present.
4. Update the `verified_at` date and the `revision` together.
5. Run `python3 -m unittest tests.test_attribution`.

The register is deliberately small. It is not a bibliography: sources a record cites belong in
that record's `sources` with a `position`, not here.
