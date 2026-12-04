# Using OLN guidance sheets with Fabric

A page to point Fabric users at. It explains what this node publishes, how to try one sheet as a
Fabric pattern, and what is not tested.

Fabric is a prompt library and command-line tool: patterns live in directories, each with a
`system.md`, and its custom-patterns directory takes precedence over the built-in set. It is MIT
licensed, by Daniel Miessler and contributors: <https://github.com/danielmiessler/Fabric>.

OLN is a review-gated knowledge node. It publishes **guidance sheets**: reviewed notes about
skills that other projects maintain. A sheet is not a skill package and nothing in it is
installed or executed.

## What a sheet contains

For each approved `skill` record, the build writes a Markdown sheet and a page:

- the upstream project, its licence, and the revision the guidance was read at;
- that source's own position, quoted separately from any other source;
- public, approved evidence only;
- the record's content licence and a link back to the record.

The index is at <https://mgifford.github.io/oln/skills/index.json>, with one Markdown file per
collection under `/skills/<id>.md`. Example: `accessibility-skills`, `mai-skills`,
`zivtech-skills`.

## Try one as a pattern

Use a custom patterns directory, so a later `fabric --updatepatterns` cannot overwrite it:

```sh
mkdir -p ~/my-custom-patterns/oln-accessibility-skills
curl -fsSL https://mgifford.github.io/oln/skills/accessibility-skills.md \
  -o ~/my-custom-patterns/oln-accessibility-skills/system.md
fabric --listpatterns
fabric --pattern oln-accessibility-skills "your input"
```

`--listpatterns` is the first check and needs no model call. From a local clone, copy
`site/skills/<id>.md` instead of fetching the published file.

## What is not tested

This path is documented, not tested against a real Fabric install by this node's maintainers
(as of 2026-12-04). In particular:

- whether Fabric renders the sheet's Markdown headings usefully as a system prompt;
- whether a sheet's length is sensible for your model;
- whether copying it into `~/.config/fabric/patterns/` instead of a custom directory behaves the
  same.

`fabric --listpatterns` proves discovery without spending a model call. If you try the rest and
it misbehaves, an issue on <https://github.com/mgifford/oln/issues> is welcome.

## Why a sheet is not a pattern

| Fabric pattern | OLN sheet |
|---|---|
| A prompt to run | A reviewed note about someone else's skill |
| Written for a model | Written for a person first, readable without AI |
| No per-pattern provenance | Upstream URL, licence and pinned revision |
| Is the thing you use | Tells you what the thing claims, and where to get it |

The overlap is small and deliberate. Fabric was the source of two conventions this node
adapted: **render, don't install** (export what another tool needs rather than require that tool
to join), and **local override with upstream precedence** (a custom directory that an update
cannot clobber). Nothing is copied; the attribution is in ADR 0017.

## Provenance and licences

- The sheet itself is CC-BY-SA-4.0, this node's content licence.
- The upstream skill keeps its own licence, named on the sheet. They can differ: one collection
  is GPL-3.0 at the repository and Apache-2.0 per file.
- The revision on the sheet is the commit the guidance was read at. It is not verification and
  it is not a claim that a person read the skill; the record says which.
- Nothing here writes to a Fabric configuration or installs anything.

## Where to read more

- [Skill guidance index](https://mgifford.github.io/oln/skills/index.json)
- [ADR 0017: skill guidance sheets](../docs/adr/0017-skill-guidance-sheets.md)
- [Technical guide: Fabric interop](../docs/TECHNICAL.md)
- [Review procedure for a skill record](../docs/SKILL-REVIEW.md)
- [How this node uses AI](../docs/AI-GOVERNANCE.md)
