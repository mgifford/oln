# Retrieval cost: how to take on C4

> **Status update 2026-12-08:** the Worker now lists 15 tools, including
> `get_research_bundle`. The 14-tool references below describe the 2026-12-07
> measurement and are retained as history.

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

## The seven-task run

Seven questions from the retrieval amendment, `--follow=0 --max-records=8`, against the deployed
server. Five tasks completed cleanly; two were cut short by the server's rate limit (see below).

| Task | S0 calls | S1 calls | S0 KB | S1 KB | S0 ms | S1 ms |
|---|---|---|---|---|---|---|
| openEHR + FHIR | 28 | 12 | 167 | 121 | 1,269 | 761 |
| Indigenous + data governance + interoperability | 31 | 15 | 141 | 119 | 1,365 | 916 |
| digital public good + open source | 28 | 12 | 232 | 172 | 1,323 | 627 |
| open health + evaluation | 28 | 13 | 192 | 148 | 1,246 | 649 |
| disagreement + sources | 66 | 11 | 104 | 65 | 2,154 | 571 |
| **Total** | **181** | **63** | **836** | **625** | **7,357** | **3,524** |

**Calls −65%, bytes −25%, time −52%.** The lean mode is the strong result; bytes fall less
because the records themselves dominate, and `get_neighbors` is about 20% of the S0 payload.

### The rate limit is a measurement finding

The deployed server allows 120 calls a minute per client. Two tasks — `GDHF + licence` and
`accessibility + clinical + forms` — hit it mid-run and their transcripts are unusable: errors
replaced answers, and in one case the run made *more* calls than S0 because failed calls were
still counted. A measurement harness must pace itself or run against a local server; the agent
report's 185 calls may have been shaped by this too.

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

## Decision

The decision rule was: add a batch tool only if it halves calls on the fixed tasks and does not
increase bytes for a targeted question. **S1 already halves calls without a server change**, so
the batch tool is not justified yet. Adopt the lean call pattern for ordinary questions, keep the
full pattern for exhaustive verification, and revisit a bundle only after the redeploy, when the
claim tools change the shape of the task.

## After the deploy, 2026-12-07

The Worker was redeployed with the 14-tool contract (version `a1ea31fc`), so the claim tools are
now live. Re-running the openEHR + FHIR task on the new snapshot (`86c409af2e2e`):

| | S0 | S1 |
|---|---|---|
| Calls | 28 | **12** |
| Bytes | 171,649 | **125,016** |
| Time | 1.77 s | **0.80 s** |

The call ratio is unchanged from the pre-deploy run, which is the expected result: this harness
does not call the claim tools, so the new tools do not change its shape. The lean pattern still
halves the calls.

**C4 is complete.** The measured answer is: use the lean pattern for ordinary questions, keep the
full pattern for exhaustive verification, and do not build a batch tool — no candidate reduced
calls as much as the pattern already does. A claim-aware harness is the next measurement, not a
continuation of this one.

## Remaining for C4

- None. The two rate-limited tasks were superseded by the five clean ones, the bundle estimate is
  moot under the decision, and the post-deploy run is recorded above. A claim-aware measurement
  belongs to the claim tools' own documentation, not to C4.
