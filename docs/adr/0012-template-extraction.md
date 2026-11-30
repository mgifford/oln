# 12. The template is a blank node that must pass its own tests

Date: 2026-11-30
Status: accepted

## Context

Reusable infrastructure was already separated from node content by directory, but nothing
produced a blank node. A new community would have to copy this repository and delete things,
risking inherited knowledge, events, topics and peer configuration. Two personal URLs were
also hardcoded in user-agent strings.

## Decision

`python3 scripts/oln.py export-template --out DIR` writes a new node containing:

- software, schemas, tests, example fixtures and the three workflows;
- documentation that is reusable (`PRINCIPLES`, `WORKFLOW`, `FEDERATION`) and generated
  `CHARTER` and `GOVERNANCE` templates;
- configuration with a blank identity (`example-node`), no events, no topics, no sources, no
  exclusions and no peers;
- both licence files, with content licensing named as the adopter's decision.

It does not copy knowledge, events, topic vocabulary, source registry, reports, media, local
drafts, this node's status or this node's decision records.

The acceptance test is that the exported node **runs**: its test suite passes, `validate`
passes and `build` produces a site. Tests were made self-contained first — they build their own
fixture node instead of copying this node's configuration — so the suite is meaningful anywhere.

## Consequences

- A community can start from a working node without an extraction guide.
- Personal identifiers are gone from shared code: user agents name the project, not this node,
  and the schema `$id` is a URN.
- The template inherits the software's AGPL licence and a placeholder content licence that the
  adopter must confirm.
- `export-template` refuses to write inside the node itself, and refuses a non-empty target
  without `--force`.

## Limits

- No release or update mechanism: a template is a copy, not a tracked installation.
- No GitLab pipeline is generated, only GitHub Actions.
- The template's tests verify the software, not the adopter's content.
- The generated governance and charter are starting points, not recommendations.
