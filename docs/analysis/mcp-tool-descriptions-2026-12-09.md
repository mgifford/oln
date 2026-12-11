# MCP tool descriptions as an experimental variable

Date: 2026-12-09. Status: **design and review; no agent experiment executed**. This is not a
finding that the current descriptions are worse or better.

MCP Dojo makes two variables easy to change without changing the server: the description text a
model sees, and which tools are in the model's context. That is a useful instrument. OLN's
canonical descriptions live once in [`schemas/mcp-tools.json`](../../schemas/mcp-tools.json);
the local and remote servers and the discovery files derive from them. An experiment can change
the text in a client, but the canonical contract must not fork.

## Current descriptions

| Tool | Current description (abridged) | Role |
|---|---|---|
| `search_records` | Search approved public records by text and optional filters; every term must match; ranked by title, summary, topic and notes. | Entry point for a known record/topic |
| `get_record` | Get one approved public record by id, with URL, citation and snapshot. | Detail after a search |
| `search_claims` | Search individual claims and their evidence; returns claim text, parent record, canonical claim URL, evidence with stance and review status. | Claim-level entry point |
| `get_claim_evidence` | Get one claim's evidence, separated into supporting, challenging and informing entries. | Detail after a claim search |
| `get_research_bundle` | Assemble one bounded bundle from one snapshot: records, claims, evidence, challenging evidence, sources, limits, questions, experiments, lessons, disagreements; `compact` trims it. | Multi-source research |
| `get_neighbors` | List graph neighbors of a record. | Relationship discovery |
| `find_paths` | Find simple paths between two records, bounded. | Relationship explanation |
| `find_shared_sources` | List sources a record shares with other records. | Provenance overlap |

The full text is in the contract. The descriptions are accurate but long. `search_records`,
`search_claims` and `get_research_bundle` all accept a query and can all be a first call, so a
model has to infer the intended granularity from prose.

## Hypothesis

> A description that says when to start with the bundle, what it returns, and which tool to use
> for deeper claim evidence will improve first-tool choice and reduce redundant calls without
> reducing evidence coverage.

This is a hypothesis for testing, not a conclusion.

## Alternative description tested in the design

```text
Start here for research questions requiring multiple sources,
claims or perspectives.

Returns bounded research context containing relevant records,
claims, evidence, disagreements, questions and limitations.

Use get_claim_evidence to examine individual claims more deeply.
Use graph exploration tools when relationships are relevant
to the question.
```

A shorter alternative for `search_records`:

```text
Find records by text when you already know the topic or name.
Use get_research_bundle for a multi-source research question,
search_claims for claim-level evidence, and list_records to browse.
```

These are experimental texts. They have **not** been applied to the canonical contract.

## Experimental conditions

| Condition | Description | Tool set |
|---|---|---|
| A | Current canonical descriptions | All 15 |
| B | Alternative bundle and search descriptions | All 15 |
| C | Task-appropriate reduced exposure: bundle, claims, claim evidence, record | 4 |
| D | Current descriptions plus explicit "start with the research bundle" instruction | All 15 |

Hold constant: model/provider/version, client version, system instructions other than the
manipulated line, task, starting context, OLN snapshot, context budget and time limit.

## Measures

- First tool chosen.
- Total calls; repeated calls with the same arguments.
- Full and compact result bytes/characters.
- Expected records and claims retrieved.
- Contradictory evidence retrieved.
- Citations that resolve to the expected record/claim.
- Unsupported claims and invented references.
- Recognition of insufficient or stale evidence.
- Completion time.

Do not optimize for fewer calls alone. A more thorough investigation can legitimately require
more evidence. Do not remove tools from the canonical contract merely because a reduced set
performs well in one run.

## Why it was not run

MCP Dojo is the natural instrument, but its hosted site is replay-only, live agent mode needs an
Anthropic API key, and its agent system prompt is DKAN-specific. No key was available, and a
per-profile system prompt is not implemented upstream. The full blocker is in
[`docs/MCP-EVALUATION.md`](../MCP-EVALUATION.md). No model was called, and no result is claimed.

## Decision

Leave the canonical descriptions unchanged. Revisit only with an executed, repeated experiment
that shows a change in tool choice without a loss of evidence coverage. If a change is
established, edit `schemas/mcp-tools.json` once, regenerate the MCP fixtures, and update both
servers and the discovery files together.
