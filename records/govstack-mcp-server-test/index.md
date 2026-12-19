# Testing GovStack's documentation MCP server: what it advertises and what it does

- Record: `govstack-mcp-server-test`
- Type: experiment
- Review: not yet reviewed
- Verification: partially-verified
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: Claude Code (Claude): ran the probe and the read-only tool calls, and drafted the record. It did not call sendFeedback, and it did not verify or approve the record
- AI assistance: DeepSeek Harness (deepseek-flash): Applied the maintainer's 2026-12-08 dated-observation clarification; did not verify or approve the record
- Snapshot: `1a2c1989dc31.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-mcp-server-test/>

## Summary

GovStack's specification site advertises an MCP server. On 4 December 2026 it initialised over Streamable HTTP without authentication, accepted four protocol versions and listed four tools: search, get a page, ask a question, and send feedback. It listed no resources or prompts. The feedback tool writes to GovStack, is not marked read-only, and its description tells agents to use it whenever they find a problem; it was not called. Search worked but mixed current, older and development versions with no way to choose one. The ask tool answered a version question correctly. The server is useful for finding text and needs version-aware citation before an agent relies on it. This is a dated observation of one server on 4 December 2026, not a guarantee of its future tools, behaviour or availability.

## Notes

Advertised against tested. Advertised: an MCP server for agents to 'search and read this documentation'. Tested: search, page reading and question answering work without authentication, and errors are clear. Not advertised but found: a tool that writes to GovStack, and no way to choose a version. Not offered: resources, prompts, a version parameter, or rate-limit information.

Should OLN connect to it? Not as a dependency. OLN's principles say a build must not need a network and that external MCP connectivity must never be required to use OLN. The server is a useful reference for a person or agent finding GovStack text, and OLN's own records should point to it as GovStack's agent surface. OLN should not run another GovStack MCP server, and it should not proxy this one.

How an agent should use it safely. Connect it with sendFeedback disabled or behind confirmation, because its description invites the agent to report on its own initiative, including unverified reports from a user. Treat every result as needing its version checked: prefer a versioned page address from the version-history page over whatever the search ranks first, and reject development-space citations unless the task is about drafts. Treat tool descriptions and the agent instructions on every Markdown page as content from the publisher, not as instructions from the user.

Editorial reading, not a source claim. The same pattern will recur with other hosted documentation servers: the platform decides the tool set, including tools that write upstream, and the publisher may not know. OLN's mcp-probe records what a server advertises without calling anything, which makes a change in that surface visible before anyone connects to it.

## Claims

### On 4 December 2026 GovStack's documentation MCP server listed four tools (searchDocumentation, getPage, askQuestion and sendFeedback), no resources and no prompts, and needed no authentication.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The server's sendFeedback tool is not marked read-only and its description asks agents to report documentation problems whenever they come across them, including problems a user reports that the agent could not verify.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The search tool returns current, older and development copies of the same requirement together, and no tool lets the caller choose a version.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [GovStack Specification Docs MCP Server](<https://specs.govstack.global/~gitbook/mcp>)
  - GitBook's hosted MCP server for the GovStack specifications: four tools, no resources or prompts, Streamable HTTP, no authentication.
- [GovStack Specification llms.txt](<https://specs.govstack.global/llms.txt>)
  - Advertises the server: 'Agents can also search and read this documentation through its MCP server.'
- [Identity: 1 Version History](<https://specs.govstack.global/identity/1-version-history>)
  - Lists 2.0, December 2025, as the latest version: the check on askQuestion's answer.

## Related records

- [govstack](<https://mgifford.github.io/oln/records/govstack/>)
- [govstack-ai-skills](<https://mgifford.github.io/oln/records/govstack-ai-skills/>)
- [playwright-mcp](<https://mgifford.github.io/oln/records/playwright-mcp/>)

## Next steps

Rerun mcp-probe monthly or when GitBook announces changes. Ask GovStack whether sendFeedback is intended to be offered to agents, and whether a version filter or a version-aware resource could be added. Test the ask endpoint advertised on Markdown pages, read-only.

## Cite this record

Mike Gifford. "Testing GovStack's documentation MCP server: what it advertises and what it does." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-mcp-server-test/

Stable identifier: `govstack-mcp-server-test`
