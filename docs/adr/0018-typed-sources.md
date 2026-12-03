# 18. A source may be a surface: repository, API, MCP, data, documentation, skills

Date: 2026-12-03
Status: accepted

## Context

The library holds projects, resources and skill collections. A reader increasingly asks two
questions that the records could not answer reliably: does this project have a Git repository
that belongs to it, and does it expose an API or an MCP server?

Both facts were only implicit. `sources` are citations: each has a URL, a position and
optionally a revision. A GitHub URL in that list might be the project's own code home, a
dependency, or a single licence file someone read. `health-open-health-stack` cites both
`ohs-foundation/kotlin-fhir` and a `LICENSE` file from `fhir-gateway`; nothing distinguishes
them. The same is true of API and MCP mentions in a summary: a sentence is not a link.

The skill inventory (2026-12-02) made the gap concrete from the other direction: a collection
publishes skills, but the record of the collection did not say where the collection lives as a
surface, only which pages were read.

## Decision

A source may carry an optional `role`:

| Role | Means |
|---|---|
| `repository` | The project's **own** code repository. Never a dependency, never a cited file. |
| `api` | A public API endpoint, or the page documenting it. |
| `mcp` | An MCP server, or the page documenting its tools and transport. |
| `data` | A dataset or download the project publishes. |
| `documentation` | The project's handbook or reference docs. |
| `skills` | A directory or repository where the project publishes agent skills. |

- No role means a citation, exactly as before. Existing records are unchanged and valid.
- A role is still a source: it needs a `position`, so "has an MCP server" is a sourced
  statement, not an inference from a summary. The position is the reviewer's, not a model's.
- `repository` deliberately means the project's own code home. The command report does not
  guess ownership from a GitHub URL; a person decides which repository is the project's.
- Validation warns on a role outside the six; it does not error, so a node can extend the
  vocabulary deliberately.
- `build` exports the role in `resources.json` and renders it as a label on the record card.
- `python3 scripts/oln.py surfaces` reports coverage: which records name which surfaces, and
  which projects or skill records name none. It fetches nothing and infers nothing.
- The data is edited only through staged updates, like any other change to an approved record.

## Consequences

- The surfaces report is honest about the starting state: at 2026-12-03, seven approved
  projects (an eighth is still pending) name no `repository` role and three skill records name
  no `skills` role. Those are review tasks.
- A `repository` role does not mean the repository is active, healthy or maintained. It means
  the record points at it, with a position, at a revision if one is pinned.
- An `api` or `mcp` role does not mean the endpoint was exercised. Existence is a claim from
  the source; testing it would be evidence, and belongs in `evidence` with a method.
- The skill inventory report and the surfaces report answer different questions: the inventory
  lists what a collection publishes; the surfaces report lists what a record says the project
  exposes.
- No new store, no second catalogue, no scraping. The source list remains the one place a URL
  and its meaning live.

## Limits

- There is no organisation field. Ownership is expressed in the role's position and the
  source title, not enforced.
- A project may be a program, a standard or a community rather than a codebase; `repository`
  is then simply absent, which the report shows rather than hides.
- The report covers approved public records only, like every derived artifact.
- The `skills` role points at a collection, not at individual skills. Per-skill detail is the
  inventory's job.
