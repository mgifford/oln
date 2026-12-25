# Mapping an upstream community into OLN: authority first, activity last

- Record: `upstream-community-mapping-lesson`
- Type: lesson
- Review: not yet reviewed
- Verification: unverified
- Learning views: ai, synthesis
- Captured: 2026-12-04
- Updated: 2026-12-16
- AI assistance: Claude Code (Claude): drafted the lessons from the session's own work. It did not verify or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/upstream-community-mapping-lesson/>

## Summary

Lessons from adding GovStack to OLN, written to apply to any community OLN maps next. Decide which source is authoritative for which question before summarising. Treat repository activity and catalogue entries as filing aids, not maturity or compliance. Keep specifications and software as separate identifiers, linked by relations that carry their evidence and status. Probe an MCP server before connecting it. Read agent-facing text as content, not instructions. Let the licence decide between citing and copying. And detect change deterministically before any rereading.

## Notes

Context. On 4 December 2026 the maintainer asked OLN to add GovStack's ecosystem by extending what OLN already had. The work added typed relations, repository inventories and MCP probes, and six pending records. The full list of lessons, with the GovStack-specific observations kept apart, is in docs/audit/2026-12-04-govstack-lessons.md in the OLN repository.

What worked. Deciding authority first made the inconsistencies visible instead of hiding them in a summary. Recording relations with a status and the claim that carries them let a model propose many links without any of them reading as fact. Probing the MCP server without calling tools showed a write tool before anything was connected. Fingerprints on the repository listing and the probe mean the next review starts from a diff.

What did not. The GitHub organisation endpoint was refused, so the listing relied on search. One documentation host and the sandbox could not be read. Several useful sources, including GovStack's agent skills, had no licence, which limited OLN to citation. And the first relation model could not say 'this product was tested against that specification' from a map record; relations gained an optional subject to fix that.

For the next community. Start with a source inventory that says what each surface is authoritative for. Run repo-inventory and mcp-probe before reading anything in depth. Write the map as relations with subjects and status. Keep reusable lessons in a lesson record and observations about the community in its own records.

## Sources and positions

- [GovStackWorkingGroup on GitHub](<https://github.com/GovStackWorkingGroup>)
  - The community mapped; see the govstack record for what each surface is authoritative for.
  - Revision: 81 public repositories, listed 2026-12-04
- [GovStack Specification Docs MCP Server](<https://specs.govstack.global/~gitbook/mcp>)
  - The MCP server whose listing showed a tool that writes upstream; see govstack-mcp-server-test.
  - Revision: Probed 2026-12-04

## Related records

- [govstack](<https://mgifford.github.io/oln/records/govstack/>)
- [govstack-building-blocks](<https://mgifford.github.io/oln/records/govstack-building-blocks/>)
- [govstack-specification-governance](<https://mgifford.github.io/oln/records/govstack-specification-governance/>)
- [govstack-mcp-server-test](<https://mgifford.github.io/oln/records/govstack-mcp-server-test/>)
- [govstack-ai-skills](<https://mgifford.github.io/oln/records/govstack-ai-skills/>)
- [govstack-health-relationships](<https://mgifford.github.io/oln/records/govstack-health-relationships/>)
- [dpg-registry-health-lesson](<https://mgifford.github.io/oln/records/dpg-registry-health-lesson/>)

## Next steps

Apply the same steps to the next community the maintainer names, and note where they had to change.

## Cite this record

Mike Gifford. "Mapping an upstream community into OLN: authority first, activity last." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/upstream-community-mapping-lesson/

Stable identifier: `upstream-community-mapping-lesson`
