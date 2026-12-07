# Retrieval cost: how to take on C4

C4 asks for a measurement against the 185-call exploration baseline: which calls are needed for
exhaustive verification versus ordinary question answering, whether a batch tool would reduce
round trips and context, and what it costs. This is the method and a first data point, not the
full report.

## The first measurement

`investigate.mjs` against the deployed server, 3 terms (`openEHR`, `FHIR`, `interoperability`),
`--follow=0 --max-records=20`, once as it runs today (S0) and once with the new `--lean` mode
(S1), which skips `get_neighbors` and `find_shared_sources`:

| | S0 full | S1 lean | Change |
|---|---|---|---|
| MCP calls | 67 | **27** | −60% |
| Bytes (content only) | 463,873 | **332,129** | −28% |
| Wall clock | 3.02 s | **1.30 s** | −57% |
| Records read | 20 | 20 | same |
| Neighbour sets | 20 | 0 | |
| Shared-source sets | 20 | 0 | |

Bytes by tool in S0: `get_record` 264,341, `get_neighbors` 122,869, `search_records` 62,417,
`find_shared_sources` 8,875, `find_paths` 4,394, `get_graph_metrics` 977.

So **three calls per record** — read it, list its neighbours, list its shared sources — and the
neighbour lists alone are a quarter of the payload. The 185-call report is the same shape at a
larger term count; it is not doing anything different per record.

## What C4 should measure

1. **A fixed task set.** The seven questions in the retrieval amendment, each with a fixed term
   list and fixed options, so runs are comparable. No model in the loop; the transcript is the
   measurement.
2. **Calls, bytes and latency per task**, not just totals. Bytes are the proxy for context
   consumption; the current scripts record calls and per-tool milliseconds but not response
   bytes, so that is the first change: count `content[0].text` length per call and sum by tool.
3. **Three strategies on the same tasks:**
   - **S0, current:** search → get_record → get_neighbors → find_shared_sources per record →
     paths → metrics.
   - **S1, lean:** search → get_record only for records the answer actually cites; neighbours and
     shared sources only where a question is ambiguous. This needs no server change and is
     probably what an ordinary question needs.
   - **S2, bundle (hypothetical):** one call returning N named records with claims and evidence,
     bounded and paginated. Estimate its size from the existing data; do not build it first.
4. **Local and remote**, because the remote adds a cache and a network round trip; the difference
   is part of the cost.
5. **A decision rule, written before the runs:** add a batch tool only if S2 cuts calls by at
   least half on the fixed tasks and does not increase bytes for a targeted question. Otherwise
   document a per-task call budget and stop.
6. **Record the result** in `reports/retrieval-cost-2026-12-07.json` and a short markdown
   summary, with the snapshot id, so the numbers are tied to a published state.

## What the first run already suggests

- **The per-record triple is the cost.** Dropping `get_neighbors` and `find_shared_sources` for
  records that are not being followed would take a 20-record task from 67 calls to about 24 with
  no server change. That is S1, and it is free.
- **A bundle is plausible but unproven.** 20 `get_record` calls could become one bounded call,
  taking 27 to roughly 9. Whether the bytes fall as well depends on whether the bundle returns
  claims and evidence the caller would not have fetched; that is what the estimate must show.
- **The baseline is not a target.** 185 calls is a description of the current harness at a larger
  term count, not a budget. The measure is calls per answered question.

## What C4 will not measure

- Answer quality. That is the separate retrieval-quality work in ADR 0024, and it needs judged
  results, not call counts.
- The claim tools. The deployed server still runs the 12-tool build, so `search_claims` and
  `get_claim_evidence` cannot be included until Track D redeploys. The leaner claim path may
  change the numbers substantially, which is another reason to run C4 again after the deploy.

## Next action

Add byte accounting to `investigate.mjs`, define the seven tasks, and run S0 and S1 locally and
remotely. One session of work; no schema or server change.
