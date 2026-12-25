# MCP Dojo (Dan Goodwin)

- Record: `mcp-dojo`
- Type: project
- Review: human-reviewed
- Verification: unverified
- Learning views: domain, research, ai
- Captured: 2026-12-09
- Updated: 2026-12-09
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record text from the cited upstream files; a person must review and approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/mcp-dojo/>

## Summary

An independently maintained MCP teaching and inspection client. It makes tools, resources, prompts, model context and raw JSON-RPC frames visible, and replays append-only event logs. OLN learned from its evaluation framing without copying its code, and can connect to it through a documented profile.

## Notes

MCP Dojo is Dan Goodwin's practice space for the Model Context Protocol. It shows the three primitives, separates user, model, application and server actions, exposes the exact model context and context growth, and replays a validated event log.

OLN used MCP Dojo as an external instrument and as a source of general architectural ideas: actor separation, the log as the rendering source, context visibility, tool descriptions as experimental variables, and error channels. No MCP Dojo code, schema, component, test or documentation was copied. At the reviewed revision there is no LICENSE file and package.json has no licence field and sets "private": true; public visibility is not permission to reuse. A later change may reuse code only with a licence or written permission, preserved notices and an attribution-register entry.

The projects are complementary: OLN supplies reviewed knowledge; MCP Dojo inspects and replays an interaction. They remain independently maintained. This record does not imply CivicActions sponsorship, a partnership or Dan Goodwin's endorsement of OLN.

## Claims

### MCP Dojo is an independently maintained MCP teaching and inspection client by Dan Goodwin.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/README.md>): The README describes the project and its purpose.
  - Limitation: Read at the pinned revision. MCP Dojo has no declared licence at this revision; no code was reused.
  - Quotation: “A practice space for the Model Context Protocol — connect to a server, explore its tools, resources, and prompts hands-on, and watch every exchange.”

### Its append-only event log is the source of truth for the timeline, replay, capability diff and raw frames.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/README.md>): The README names the event log as the single source of truth.
  - Limitation: Read at the pinned revision. MCP Dojo has no declared licence at this revision; no code was reused.
  - Quotation: “The append-only \*\*event log is the single source of truth\*\* — timeline, replay, capability diff, and the raw-frames drawer are pure renderings of it.”

### Its event log separates user, model, application and server actions.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/src/lib/events.ts>): The schema declares exactly four actors.
  - Limitation: Read at the pinned revision. MCP Dojo has no declared licence at this revision; no code was reused.
  - Quotation: “export const ActorSchema = z.enum(\["user", "model", "app", "server"\]);”

### It exposes system instructions, tool definitions, conversation history, attached resources and per-call context growth.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/README.md>): The README describes the visible context parts and the growth meter.
  - Limitation: Read at the pinned revision. MCP Dojo has no declared licence at this revision; no code was reused.
  - Quotation: “the exact payload the next model call will send, read live from the agent loop — system prompt (attached data visually delimited), full conversation array, tool definitions, ~token estimates, and a context-growth meter”

### The hosted MCP Dojo is replay-only; live mode needs a local install and an Anthropic API key.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/README.md>): The README says the hosted experience is replay-only and live mode is local.
  - Limitation: Read at the pinned revision. MCP Dojo has no declared licence at this revision; no code was reused.
  - Quotation: “Live mode needs servers you run yourself, so it's local-only.”
- Supports — [primary-documentation](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/src/app/api/agent/route.ts>): The agent route refuses to run without an Anthropic key.
  - Limitation: Read at the pinned revision. MCP Dojo has no declared licence at this revision; no code was reused.
  - Quotation: “ANTHROPIC\_API\_KEY is not set in .env.local — agent mode is disabled.”

### No LICENSE file or package licence field was found at the reviewed revision, so public visibility does not grant permission to reuse its code.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/package.json>): The package is private and declares no licence field.
  - Limitation: Read at the pinned revision. MCP Dojo has no declared licence at this revision; no code was reused.
  - Quotation: “"private": true”

### OLN's read-only MCP server, claim-level retrieval and research bundle existed before this review and are not derived from MCP Dojo.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [MCP Dojo repository](<https://github.com/dcgoodwin2112/mcp-dojo>)
  - The project README describes the inspection, agent and replay modes.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [MCP Dojo README](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/README.md>)
  - The event log, profile format, context inspector, replay and hosted/local distinction.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [MCP Dojo agent guide](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/AGENTS.md>)
  - Invariants, architecture map and verification workflow.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [Event schema v2](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/src/lib/events.ts>)
  - Append-only schema, actors, gapless sequence and non-decreasing time.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [Context growth meter](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/src/lib/context-meter.ts>)
  - One point per context.snapshot with character counts.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [Profile configuration](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/src/lib/profile-config.ts>)
  - Streamable HTTP and stdio profiles, env interpolation, auth rules.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [MCP proxy route](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/src/app/api/mcp/route.ts>)
  - Server-side auth, forwarding and raw frame capture.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [Agent route](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/src/app/api/agent/route.ts>)
  - One Anthropic call per request; requires ANTHROPIC\_API\_KEY.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [Package metadata](<https://github.com/dcgoodwin2112/mcp-dojo/blob/595d0c88f77e027da1ca1b53734164c775d72189/package.json>)
  - Private package with no license field at this revision.
  - Revision: 595d0c88f77e027da1ca1b53734164c775d72189
- [OLN MCP Dojo connection guide](<https://github.com/mgifford/oln/blob/main/docs/MCP-DOJO.md>)
  - Profiles, hosted/local distinction, executed checks and reciprocal candidates.
  - Revision: working tree at 2026-12-09
- [OLN MCP evaluation levels](<https://github.com/mgifford/oln/blob/main/docs/MCP-EVALUATION.md>)
  - What was measured at each level and why agent behaviour was not executed.
  - Revision: working tree at 2026-12-09

## Related records

- [attributed-learning](<https://mgifford.github.io/oln/records/attributed-learning/>)
- [research-archive-template](<https://mgifford.github.io/oln/records/research-archive-template/>)

## Next steps

Review the no-licence finding with Dan. If permission or a licence is added, record it before any code reuse. Run a controlled agent experiment when an MCP Dojo live session with an OLN system prompt and a model key is available. Offer the profile example and an accessibility evaluation upstream.

## Cite this record

Mike Gifford. "MCP Dojo (Dan Goodwin)." Mike Gifford \| Open Learning Network, 2026-12-09. https://mgifford.github.io/oln/records/mcp-dojo/

Stable identifier: `mcp-dojo`
