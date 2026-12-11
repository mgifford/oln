# MCP Dojo and OLN

MCP Dojo is Dan Goodwin's teaching and inspection client for the Model Context Protocol. It
makes a server's tools, resources, prompts, model context and raw JSON-RPC frames visible, and
replays appended event logs. OLN is a read-only knowledge server. The two projects are
complementary, not competing: MCP Dojo observes an interaction; OLN supplies reviewed knowledge
to it.

- MCP Dojo: <https://github.com/dcgoodwin2112/mcp-dojo>, hosted replay at
  <https://mcpdojo.dev/>
- OLN local MCP: `python3 scripts/oln_mcp.py --root .`
- OLN remote MCP: <https://oln-mcp.mike-gifford.workers.dev/mcp>
- Attribution: [`config/attribution.json`](../config/attribution.json), [`docs/ATTRIBUTION.md`](ATTRIBUTION.md)

## Revision and licensing

| | |
|---|---|
| MCP Dojo revision reviewed | `595d0c88f77e027da1ca1b53734164c775d72189` (2026-10-08) |
| Licence found | **None declared.** No `LICENSE` file; `package.json` has no `license` field and sets `"private": true` |
| Consequence | Public visibility is not permission to copy, adapt or redistribute. OLN has copied no MCP Dojo source, schema, component, test or documentation |
| OLN use | Documented interfaces, general architectural concepts and independently implemented interoperability |
| Verified | 2026-12-09 by reading the repository at the pinned revision |

If Dan adds a licence or gives written permission, a later change may reuse code with the
copyright, licence and upstream revision preserved in [`THIRD-PARTY-NOTICES.md`](../THIRD-PARTY-NOTICES.md)
and a `code-adapted`/`code-reused` entry in the register. That has not happened.

## Complementary responsibilities

| Project | Primary responsibility | Not its job |
|---|---|---|
| Research Archive | Sustained research and evidence verification | Hosting a public knowledge node |
| **OLN** | Federated knowledge discovery, evidence exchange and collective learning | Being an MCP inspector, chatbot, replay app or agent orchestrator |
| **MCP Dojo** | MCP interaction inspection, context visibility, recording and replay | Holding or curating the knowledge being researched |
| Accessibility Skills | Agent guidance and controlled accessibility evaluation | Judging OLN's evidence |
| ACCESSIBILITY.md | Canonical accessibility guidance and examples | Running a live research service |
| Open Scans | Deterministic website assessment | Editing or approving a record |
| OCC | Domain-specific open health knowledge and architecture | Evidence publication for all domains |

The boundary is deliberate. OLN does not ingest raw conversations, and MCP Dojo is not a
dependency of the build, the MCP server or the publication workflow.

## Connect MCP Dojo to OLN

MCP Dojo reads `profiles.config.json` in its own checkout. **Do not overwrite an existing
profile file.** Merge the two entries from
[`examples/mcp-dojo-profiles.json`](../examples/mcp-dojo-profiles.json), or use it as a
starting file in a separate checkout.

```json
{
  "profiles": [
    {
      "id": "oln-public",
      "name": "Open Learning Network - Public",
      "transport": {
        "kind": "streamable-http",
        "url": "${OLN_MCP_URL:-https://oln-mcp.mike-gifford.workers.dev/mcp}"
      },
      "protocolVersion": "2025-06-18",
      "auth": { "type": "none" }
    },
    {
      "id": "oln-local",
      "name": "Open Learning Network - Local",
      "transport": {
        "kind": "stdio",
        "command": "python3",
        "args": ["${OLN_ROOT}/scripts/oln_mcp.py", "--root", "${OLN_ROOT}"],
        "cwd": "${OLN_ROOT}"
      },
      "protocolVersion": "2025-06-18",
      "auth": { "type": "none" }
    }
  ]
}
```

Set `OLN_ROOT` to the absolute path of an OLN checkout. `OLN_MCP_URL` is optional; the
default is this node's configured endpoint, and it can be pointed at a local Worker
(`http://localhost:8787/mcp`) or another node's endpoint. No secret or token is needed: both OLN
servers are read-only and unauthenticated.

The profile format was checked against MCP Dojo at the revision above: `streamable-http`,
`stdio`, `auth: none`, `${ENV_VAR}` interpolation and `protocolVersion` are supported. The
stdio profile deliberately uses `auth: none`; MCP Dojo rejects a stdio profile with another
auth type.

### Hosted versus local

- **Hosted `mcpdojo.dev` is replay-only.** It bundles recordings and opens logs saved locally;
  it does not make live connections. Do not expect it to connect to OLN from the public site.
- **Live mode is local.** Run MCP Dojo in its own checkout (`npm install`, `npm run dev`) and
  open the local URL. Live agent mode also needs `ANTHROPIC_API_KEY` in `.env.local`.
- **No automatic profile fetch.** MCP Dojo does not read OLN's configuration. The example is a
  manual, documented profile; OLN does not publish the MCP Dojo file.

### Security

Do not weaken CORS, authentication, browser-origin restrictions or other controls to make a
connection work. OLN's remote Worker is an explicit read-only endpoint. MCP Dojo's proxy holds
credentials and mints tokens server-side; OLN requires none. If a connection fails, record the
error and fix the configuration, not the security boundary.

## What was executed

| Check | Result (2026-12-09) |
|---|---|
| Profile JSON validates against MCP Dojo's `profile-config` parser | **Passed** at the pinned revision: both ids, transports, `2025-06-18`, auth `none`; report `reports/mcp-dojo-profile-validation-2026-12-09.json` |
| Local stdio initialize, `tools/list`, bundle call, unknown-tool error | **Passed.** Server `oln` 0.7.0; protocol `2025-06-18`; 15/15 canonical tools; bundle returned 2 records and 6 claims; unknown tool returned `-32602` |
| Remote Streamable HTTP initialize, `tools/list`, bundle call | **Passed at the protocol level.** Server `oln` 0.7.0; protocol `2025-06-18`; 15/15 names; bundle returned 2 records and 6 claims |
| Local and remote content are the same snapshot | **No.** Local snapshot `12cd206c4c90.111a131c1b37` (134 records); remote `a278c6737a73.57d93d106c06` (130 records). The remote site/Worker has not been redeployed since the approval and new records |
| Remote server implements the current `compact` bundle | **No.** The remote bundle has no `compact` field; it is serving the 2026-12-08 contract. Local returns `compact: true` |
| OLN's existing remote verification (`workers/mcp/scripts/verify.mjs`) | **Passed** on 2026-12-09 against the remote: 15 tools, protocol `2025-06-18`, 130-record snapshot. The script does not check the new `compact` argument or the changed `get_research_bundle` description, so it does not establish contract parity |
| MCP Dojo live agent session against OLN | **Not executed.** Hosted is replay-only; local live mode needs an Anthropic key, and MCP Dojo's agent system prompt is DKAN-specific. See [`docs/MCP-EVALUATION.md`](MCP-EVALUATION.md) |

The protocol result is real: both transports initialize, list the same 15 tool names and return a
bundle. The content and contract differences are equally real. They are an undeployed site and
Worker, not a client incompatibility. Report: `reports/mcp-dojo-interop-2026-12-09.json`.

A protocol test is not an agent test. A successful initialize or tool call does not show that a
model chose the tool, used the evidence, or answered correctly.

## What OLN learned

MCP Dojo's useful architectural ideas, recorded as `idea` entries in the attribution register:

- **Actor separation.** User, model, application and server actions are distinct. OLN's
  evaluation model names them and does not collapse a tool call into an answer.
- **The log is the rendering source.** A timeline, sequence diagram and raw frames are views of
  one append-only record. OLN uses the same principle for provenance in its own reports but does
  not implement a competing event log.
- **Context is visible.** System instructions, tool definitions, history, resources and results
  are different contributions to context. OLN measures the parts it can observe and labels
  token estimates as estimates.
- **Descriptions are prompts.** Tool descriptions and visibility are experimental variables,
  not neutral documentation.
- **Errors have channels.** A transport failure, JSON-RPC error, in-band tool error and model
  error are different things. OLN classifies its own errors and does not claim an `isError`
  result is a protocol failure.

No MCP Dojo code, event schema, component, test or documentation was copied.

## Recording an OLN interaction

MCP Dojo uses an append-only event log with gapless sequence numbers, non-decreasing event time,
actor attribution, raw JSON-RPC frames, model turns and context snapshots. OLN's existing
investigation scripts do **not** record enough of that to produce a faithful MCP Dojo replay:
they record server calls, not user messages, model turns, context snapshots or wall-clock
timing. Fabricating those events to fit the format would be dishonest.

See [`docs/MCP-RECORDINGS.md`](MCP-RECORDINGS.md) for the provenance and publication rules. A
minimal adapter is investigated there; it is not implemented because the demonstrated need is
not yet met and the format is not licensed for reuse.

## Reciprocal contributions to MCP Dojo

Candidates, not agreed work. Nothing has been opened, commented on or submitted.

1. `oln-public` and `oln-local` profile examples (this document).
2. OCC profiles and demonstrations.
3. Annotated evidence/provenance and conflicting-evidence demonstrations.
4. An insufficient-evidence demonstration where the honest answer is "OLN cannot establish this".
5. A full-versus-compact bundle context-efficiency comparison.
6. Accessibility evaluation using Open Scans, Accessibility Skills and manual testing.
7. Accessible sequence-diagram and replay controls, reduced-motion support, clearer error
   communication.
8. A per-profile agent system instruction, so a non-DKAN server does not inherit the DKAN
   assistant prompt.
9. A documented recording exchange format, if Dan wants one, instead of OLN coupling to MCP
   Dojo's internal event schema.

The accessibility observations are in [Accessibility observations](#accessibility-observations)
below. They are a starting point for a proper evaluation, not a conformance claim about MCP Dojo.
The candidate changes, with rationale and scope, are in
[`docs/UPSTREAM-MCP-DOJO.md`](UPSTREAM-MCP-DOJO.md).

## Accessibility observations

These are code-level observations from the reviewed revision. They have **not** been verified in
a browser or with assistive technology, and they are not findings about conformance.

- MCP Dojo documents keyboard shortcuts (`p`, `Esc`, `space`, `←/→`, `Home`, `End`, `/`) and a
  native `<dialog>` help panel. A keyboard and screen-reader pass would establish whether focus
  is managed, whether the dialog traps focus correctly, and whether shortcuts are discoverable.
- The sequence diagram is a visual rendering of the log. It needs an equivalent text/table view
  that does not depend on the SVG, and a reduced-motion path for replay.
- Replay controls (play/pause/step/speed) need accessible names, visible focus and status
  announcements when the cursor moves or playback ends.
- The context-growth meter uses stacked bars. Its values need a text summary and a table; colour
  alone must not carry the distinction between system, messages and tools.
- Error states are colour-coded by channel. The text label must carry the same meaning.
- The hosted replay experience should be usable without animation and at 200%/400% zoom.

A proper evaluation would run Open Scans or axe, then a keyboard walk and a screen-reader pass,
then report issues to Dan rather than patching his repository.

## Commands

```sh
# Local and remote interoperability check (writes a report)
python3 scripts/mcp_dojo_check.py --local-root . \
  --remote https://oln-mcp.mike-gifford.workers.dev \
  --out reports/mcp-dojo-interop-2026-12-09.json

# Existing remote verification with the official MCP client
cd workers/mcp && node scripts/verify.mjs https://oln-mcp.mike-gifford.workers.dev

# Existing deterministic retrieval and context measurements
python3 scripts/retrieval_quality.py --suite config/retrieval-eval-2026-12-09.json \
  --suite-json reports/retrieval-eval-after-2026-12-09.json \
  --suite-markdown docs/analysis/retrieval-eval-2026-12-09.md
python3 scripts/mcp_context_measure.py
```

`mcp_dojo_check.py` makes real network requests to the remote endpoint and starts a local stdio
server. It is not part of the build or the test suite; run it deliberately.
