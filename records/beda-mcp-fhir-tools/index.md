# MCP FHIR Tools (Beda Software)

- Record: `beda-mcp-fhir-tools`
- Type: project
- Review: human-reviewed
- Verification: unverified
- Learning views: domain, research, ai
- Captured: 2026-12-05
- Updated: 2026-12-05
- Licence: Apache-2.0
- AI assistance: DeepSeek Harness (deepseek-flash): read the repository and package READMEs and drafted this pending record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/beda-mcp-fhir-tools/>

## Summary

MCP FHIR Tools is an Apache-2.0 collection of Model Context Protocol servers for FHIR data, published under Beda Software with a CSIRO copyright notice. It contains three packages: fhir-tools for resource validation and UUID generation, au-fhir-tools for fictional Australian healthcare identifiers, and tx-tools for FHIR terminology code lookup. The README documents stdio and SSE modes.

## Notes

What the repository says. The README describes a collection of tools for working with FHIR data, designed for use with large language models through the Model Context Protocol. It lists three packages: fhir-tools (FHIR resource validation and UUID generation), au-fhir-tools (Australian-specific identifiers) and tx-tools (terminology lookup). The package READMEs give Claude Desktop and Goose configuration examples; the repository supports a stdio command and an SSE web server. The root README carries a CSIRO copyright notice and Apache-2.0 licence.

The Australian identifier tools. The au-fhir-tools README says it generates valid but fictional HPI-I, HPI-O, IHI, Medicare and DVA numbers that pass checksum validation. That is useful for testing and dangerous outside it: generated identifiers must never be presented as real patient or provider identifiers.

The terminology tool. tx-tools looks up clinical codes from text descriptions through a FHIR terminology server. Its README gives a default server of https://tx.ontoserver.csiro.au/fhir and allows TX\_SERVER to point elsewhere. The record does not establish which server or value sets a user would have permission to query.

What was not done. The repository was not cloned, the servers were not started and no tool was called. The README's existence is not evidence that a package is maintained, complete or safe. The CSIRO copyright and the Beda Software organisation suggest a relationship with CSIRO/Sparked that should be asked about, not inferred.

Editorial reading, not a source claim. This is directly relevant to OLN's own MCP and FHIR work: it is a worked example of exposing validation, identifier and terminology operations as tools rather than as prose. It also illustrates the risk of an identifier generator being mistaken for a source of real identifiers.

## Claims

### MCP FHIR Tools is a collection of Model Context Protocol servers for working with FHIR data, with three packages: fhir-tools, au-fhir-tools and tx-tools.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### fhir-tools validates FHIR resources and generates UUIDs; au-fhir-tools generates fictional Australian healthcare identifiers; tx-tools looks up terminology codes through a FHIR terminology server.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The repository is Apache-2.0 and its root README carries a CSIRO copyright notice.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The repository documents stdio and SSE server modes.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [beda-software/mcp-fhir-tools](<https://github.com/beda-software/mcp-fhir-tools>)
  - Repository metadata: 'A collection of tools for working with FHIR data, designed to be used with Large Language Models via the Model Context Protocol'; Apache-2.0; created 3 October 2025; last pushed 23 November 2026.
  - Revision: metadata and main README read 2026-12-05
- [fhir-tools README](<https://github.com/beda-software/mcp-fhir-tools/blob/main/fhir-tools/README.md>)
  - Describes FHIR resource validation against the official FHIR validator and UUID v4 generation, with stdio and SSE usage.
  - Revision: main branch, read 2026-12-05
- [au-fhir-tools README](<https://github.com/beda-software/mcp-fhir-tools/blob/main/au-fhir-tools/README.md>)
  - Describes generators for fictional Australian HPI-I, HPI-O, IHI, Medicare and DVA identifiers that pass checksum validation.
  - Revision: main branch, read 2026-12-05
- [tx-tools README](<https://github.com/beda-software/mcp-fhir-tools/blob/main/tx-tools/README.md>)
  - Describes clinical code lookup through a FHIR terminology server; default TX\_SERVER is https://tx.ontoserver.csiro.au/fhir.
  - Revision: main branch, read 2026-12-05

## Related records

- [beda-software](<https://mgifford.github.io/oln/records/beda-software/>)
- [gdhf-2026-conversations](<https://mgifford.github.io/oln/records/gdhf-2026-conversations/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)
- [sparked-csiro](<https://mgifford.github.io/oln/records/sparked-csiro/>)
- [snomed-ct](<https://mgifford.github.io/oln/records/snomed-ct/>)

## Next steps

Clone the repository and run its tests; start the stdio server and call each tool with a known FHIR resource; check which terminology server and value sets are authorised; confirm the CSIRO/Beda Software relationship and current maintenance; never use generated identifiers as real patient or provider identifiers.

## Cite this record

Mike Gifford. "MCP FHIR Tools (Beda Software)." Mike Gifford \| Open Learning Network, 2026-12-05. https://mgifford.github.io/oln/records/beda-mcp-fhir-tools/

Stable identifier: `beda-mcp-fhir-tools`
