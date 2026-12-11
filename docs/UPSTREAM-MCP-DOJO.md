# Potential contributions to MCP Dojo

Prepared for Mike's review. **Nothing here has been opened, commented on or submitted.** MCP Dojo
has no declared licence at the reviewed revision, so this document proposes changes to Dan's
project without copying his code. Each item names the evidence for it and the smallest useful
scope. Dan decides whether any of it is wanted.

Revision reviewed: `595d0c88f77e027da1ca1b53734164c775d72189` (2026-10-08).

## 1. Per-profile agent system instruction

**Problem.** `src/lib/live.ts` hardcodes `AGENT_SYSTEM_SUMMARY` as "You are a DKAN open-data
assistant...". Connecting a different server (OLN, OCC) inherits DKAN's role and citation rule.
The Context Inspector can edit the system prompt after connecting, but that is a manual step and
is easy to miss in a demonstration.

**Proposal.** Add an optional `agent.system` (or `instructions`) field to a profile in
`profiles.config.json`, defaulting to the current text. Show it in the Context Inspector as the
per-profile baseline; an edit still logs `context.updated`.

**Why it matters.** A clean OLN agent experiment needs OLN-specific instructions held constant
across conditions. Without it, an experiment measures the DKAN prompt as much as the server.

**Scope.** Profile schema, one default, context inspector label, tests for interpolation and a
missing value. No new event type.

**Evidence.** `src/lib/live.ts` line ~53; `src/lib/profile-config.ts`; the OLN experiment design
in `docs/MCP-EVALUATION.md`.

## 2. Accessible replay and sequence controls

**Problem.** The replay controls and sequence diagram are visual. The README documents keyboard
shortcuts, but it does not establish focus management, status announcements or an equivalent text
view.

**Proposal.** Review and, if needed, add:

- accessible names and visible focus for play/pause/step/speed;
- a polite status announcement when the cursor moves or playback ends;
- a text/table view of the sequence alongside the diagram;
- `prefers-reduced-motion` handling and a no-animation path;
- a text summary of the context-growth bars.

**Scope.** Presentational components; no change to the event schema. A proper audit should come
first (axe/Open Scans, keyboard walk, screen reader), because this list is code-level observation,
not a finding.

**Evidence.** `docs/MCP-DOJO.md` accessibility observations; `src/lib/replay.ts`;
`src/components/ContextInspector.tsx`; `README.md` keyboard section.

## 3. Clearer distinction between "no evidence" and "tool error"

**Problem.** A retrieval tool can return a successful empty result, a permission denial, a
JSON-RPC error and a transport failure. MCP Dojo's error channels are a strength; an OLN
demonstration would benefit from a short visible sentence for "the server answered, but the corpus
has no supported answer".

**Proposal.** In the result card, label an empty structured result as "successful, no matching
evidence" rather than styling it like a failure or a success. Keep the raw frame visible.

**Scope.** Result-card copy and a test for the four channels. No protocol change.

**Evidence.** OLN's `unsupported` benchmark cases and `docs/MCP-EVALUATION.md` Level 5.

## 4. A documented profile example for a read-only public server

**Problem.** The shipped profile is DKAN-specific. A reader who wants to try a public,
unauthenticated server has to infer the shape.

**Proposal.** Add a small `profiles.example.json` or a README section with an `auth: none`
Streamable HTTP profile and a stdio profile, using a generic public server. OLN's
`examples/mcp-dojo-profiles.json` is a candidate, but Dan may prefer a different example.

**Scope.** Documentation and a test that the example parses. No runtime dependency on OLN.

## 5. Recording exchange format

**Problem.** An OLN investigation transcript cannot currently become a faithful MCP Dojo log
because it lacks user, model, context and timing events. Fabricating them would be dishonest.

**Proposal (only if Dan wants it).** A small documented export format with the fields MCP Dojo
actually needs, and an importer that rejects missing or inconsistent events. OLN would not couple
to MCP Dojo's internal JSON. The Research Archive interoperability note proposes a similar idea
for a different project; that is a pattern, not a commitment.

**Scope.** Large; needs a real second producer and a licence/permission decision. Do not start
without Dan's agreement.

## 6. Local-model support

**Problem.** The agent route uses the Anthropic SDK only. Experiment C (smaller local model)
cannot run in MCP Dojo as it stands.

**Proposal.** Not a patch from OLN. Record the gap; if Dan wants it, an adapter interface with a
provider-neutral request/response shape would be the upstream decision. OLN will not build a
general-purpose agent client.

## 7. Accessibility evaluation with OLN partners

**Proposal.** Run Open Scans or axe on the hosted replay, then a keyboard and screen-reader pass.
Report findings to Dan rather than patching his repository. Accessibility Skills and
ACCESSIBILITY.md are the method sources; this is a candidate collaboration, not an OLN-only
change.

## Order of preference

1. Per-profile system instruction (unblocks a real OLN experiment).
2. Accessible replay/sequence review (high value, low coupling).
3. Empty-result/error wording (small, useful).
4. Profile example (documentation).
5. Recording exchange (only with Dan's agreement and a licence).
6. Local-model support (Dan's architectural decision).
7. Accessibility evaluation (needs a person and a browser).

## What OLN will not do

- Copy MCP Dojo code, schema, components, tests or documentation without a licence or permission.
- Open an issue, comment or pull request without Mike's explicit approval.
- Present a proposed change as agreed or merged.
- Make MCP Dojo a dependency of OLN's build, server or publication.
