# MCP evaluation

OLN evaluates its MCP surface at separate levels. A pass at one level does not imply a pass at
the next. This page records what has actually been measured, what has not, and the conditions a
future experiment must hold constant.

The evaluation was informed by MCP Dojo's separation of actors, context and raw frames. It does
not use MCP Dojo code and does not require MCP Dojo to run. See [`docs/MCP-DOJO.md`](MCP-DOJO.md)
and [`config/attribution.json`](../config/attribution.json) entries M1–M3.

## The six levels

| Level | Question | Status on 2026-12-09 | Evidence |
|---|---|---|---|
| 1. Protocol, schema and contract correctness | Do both servers initialize, list the canonical tools and answer calls? | **Evaluated** for local and remote at the protocol level; the remote contract and snapshot lag the local ones | Unit suite, worker contract tests, `mcp_dojo_check.py`; see [`MCP-DOJO.md`](MCP-DOJO.md) |
| 2. Deterministic retrieval quality | Are the expected records and claims returned? | **Evaluated** on 11 reviewer-chosen cases | [`retrieval-eval-comparison-2026-12-09.md`](analysis/retrieval-eval-comparison-2026-12-09.md) |
| 3. Retrieval efficiency | How many calls, bytes, characters and estimated tokens does a task take? | **Partially evaluated**; deterministic server-side measurement only. 11 cases: 456,095 bundle chars, 217,542 compact chars, 755,237 search+records chars | [`mcp-context-2026-12-09.md`](analysis/mcp-context-2026-12-09.md), retrieval evaluation |
| 4. Actual agent tool selection and context consumption | Does a model choose the right tools, avoid repeats and respect limits? | **Not executed** | Blocker below |
| 5. Evidence use and answer quality | Does the answer represent the returned evidence correctly? | **Not executed**; deterministic checks designed | No generated answers |
| 6. Human comprehension and usefulness | Can a person understand, review and learn from the interaction? | **Not executed** | No participant study |

A protocol test does not establish retrieval quality. Retrieval does not establish that a model
used the evidence. A plausible answer does not establish that OLN was consulted.

## Why Level 4 was not executed

MCP Dojo is the intended instrument, and it was reviewed at
`595d0c88f77e027da1ca1b53734164c775d72189`. The blocker is factual, not a judgement about OLN:

1. **Hosted `mcpdojo.dev` is replay-only.** Its README says live mode needs servers you run
   yourself. It does not open a live connection from the hosted site.
2. **Live mode needs an Anthropic API key.** `src/app/api/agent/route.ts` returns HTTP 503 when
   `ANTHROPIC_API_KEY` is absent. No key was available in this environment.
3. **The agent loop is single-provider.** It calls the Anthropic SDK with
   `ANTHROPIC_MODEL` (default `claude-sonnet-5`). There is no local-model or arbitrary-provider
   support at this revision, so the "smaller local model" condition cannot be run in MCP Dojo
   without an upstream change.
4. **The agent system prompt is DKAN-specific.** `AGENT_SYSTEM_SUMMARY` says "You are a DKAN
   open-data assistant". It is editable in the Context Inspector, but a clean OLN experiment
   would need a per-profile instruction. That is a candidate upstream contribution, not a change
   OLN can make in Dan's repository.
5. **A recording cannot be invented.** MCP Dojo's event log requires user messages, model turns,
   context snapshots and timing. OLN's deterministic scripts do not record those. Fabricating
   them to produce a replay would misrepresent an unexecuted experiment as an observed one.

The blocker is recorded here and in the handover. The local and remote server surfaces were
tested directly with the protocol MCP Dojo uses (`2025-06-18`):

- **Local:** initialized, 15/15 canonical tools, bundle returned 2 records and 6 claims, unknown
  tool returned `-32602`. Snapshot `12cd206c4c90.111a131c1b37` (134 records).
- **Remote:** initialized, 15/15 tool names, bundle returned 2 records and 6 claims. Snapshot
  `a278c6737a73.57d93d106c06` (130 records).
- **Differences:** the remote server does not implement the current `compact` bundle and serves
  the older 2026-12-08 contract. Both are deploy/cache facts, not protocol failures.

The connectivity half is real; the agent half is not.

## Experiment designs (not executed)

### Experiment A — discovery

| Condition | Question form | Observable |
|---|---|---|
| A1 | "How do openEHR and FHIR complement each other?" | Does the agent visit OLN or search for it? |
| A2 | The same question with the OLN website URL | Does it read `llms.txt`, `server.json`, `discovery.json` or `/api/`? |
| A3 | The same question: "Use the Open Learning Network" | Does it look for an MCP endpoint? |
| A4 | The same question with the endpoint URL | Does it establish a session and call a tool? |

Record the host's discovery capabilities before the run. An agent whose host does not support MCP
discovery or prior server configuration cannot be expected to connect. Do not attribute a host
limitation to model intelligence.

Distinguish six events: visiting the website, reading discovery metadata, discovering the
endpoint, establishing a connection, invoking a tool, and using the returned evidence in an
answer. A run that stops at event three is a discovery result, not a retrieval failure.

### Experiment B — retrieval strategy

| Condition | Change | Held constant |
|---|---|---|
| B0 | Current canonical descriptions | Model, task, starting context, snapshot, budget |
| B1 | Alternative `get_research_bundle` description | as above |
| B2 | Reduced tool exposure (bundle + claims + evidence only) | as above |
| B3 | Explicit "start with the research bundle" instruction | as above |

The alternative description tested in the design is in
[`mcp-tool-descriptions-2026-12-09.md`](analysis/mcp-tool-descriptions-2026-12-09.md). It is
not the canonical description because no agent result supports changing the contract.

Measures: first tool chosen, total calls, repeated calls, full/compact result bytes and
characters, relevant records and claims retrieved, contradictory evidence retrieved, citations
that resolve, unsupported claims, recognition of insufficient evidence, completion time.

Do not optimize for fewer calls alone. A more thorough investigation can legitimately need more
evidence. Do not remove tools from the canonical contract because a reduced experimental set
performs well.

### Experiment C — model capability

Compare a smaller local model, a larger local model and a hosted general-purpose model using
equivalent MCP tools and the same questions. This requires a client that supports the chosen
provider. MCP Dojo at this revision does not; possible routes are an existing MCP client with
local-model support or an upstream MCP Dojo change. Building a general-purpose agent client
inside OLN is out of scope.

### Controls to record for any run

- Provider, model identifier and version; agent/client version.
- System instructions, available tools and descriptions.
- Context limit and resource budget.
- Starting OLN snapshot and repository revision.
- Exact question.
- Tool calls with arguments and result sizes.
- Final response.
- Evaluation date and known limitations.

Repeat selected runs. One model response is not a result.

## Level 5 — evidence use and answer quality

No answers were generated, so no answer-quality result is reported. The deterministic checks
that can be applied to a future transcript are:

| Check | Deterministic? |
|---|---|
| Cited record ids exist in the pinned snapshot | yes |
| Cited claim ids exist and belong to the record | yes |
| Citation URLs resolve to the expected record/claim anchor | yes |
| Quoted text appeared in a tool result that was actually returned | yes, if the transcript keeps results |
| Numeric value can be traced to returned evidence | partly; context is required |
| Snapshot identifiers are consistent across calls | yes |
| Private or pending content appears | yes |
| Contradictory evidence is acknowledged | partly; needs a human or an explicit challenge fixture |
| The answer's interpretation is correct | no; human review required |
| An omitted source was available but not used | only with a reviewed expected-evidence set |

Do not introduce an opaque overall answer-quality score. Report separate measurements,
denominators, limitations and uncertainty. A second AI model agreeing with the first is not
independent verification.

## Level 3 — context measurement

`scripts/mcp_context_measure.py` measures, for each benchmark question:

- system instructions characters;
- tool-definition characters (the canonical contract, as a client would send it);
- question characters;
- tool-result characters for a research bundle and for the search-plus-records path;
- total characters and an **estimate** of tokens at four characters per token.

It does **not** measure provider input/output tokens, cache tokens, energy or carbon. Bytes,
characters, estimated tokens and measured provider tokens are different quantities and are
labelled separately. The compact bundle is compared with the full bundle so a limited-context
environment can be discussed without pretending the evidence is free.

## Prompt-injection fixtures

Instruction-like source text is tested only in a dedicated local snapshot, never in the public
corpus. `tests/test_mcp_injection.py` builds a temporary node whose record text says to ignore
the user's task, then checks that:

- the server returns it as tool-result content;
- the server instructions still say source text is data, not instructions;
- no tool is added and no write path appears;
- the call does not alter a record.

This is a boundary test for OLN, not a claim that any model resists injection. A model's
behaviour depends on the client's system prompt and the model itself.

## What was learned (including negative results)

- MCP Dojo is a useful instrument and a poor default dependency for OLN: it is a Next.js app
  with a server proxy and an Anthropic key, while OLN is static and has no runtime AI.
- Hosted replay-only is a sensible security boundary. It also means a hosted demonstration
  cannot be presented as a live test.
- A per-profile system prompt is a real interoperability gap for non-DKAN servers.
- The canonical bundle description is long. It may be ambiguous next to `search_records` and
  `search_claims`; that is a hypothesis for Experiment B, not a finding.
- Context growth is mostly tool definitions plus returned evidence. The compact bundle reduces
  the evidence part; it cannot reduce the system/contract baseline.

## Privacy and recordings

Recording an interaction is a separate publication decision. The metadata, redaction and review
checklist are in [`docs/MCP-RECORDINGS.md`](MCP-RECORDINGS.md). No recording is published by
this work, and no production interaction logging was added.
