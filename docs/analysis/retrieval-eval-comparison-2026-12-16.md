# Retrieval evaluation comparison, 2026-12-16

Deterministic local MCP retrieval. No model generated or graded an answer. The existing
known-answer suite was run against the same process and configuration before and after the
external-collection change; the new collection suite was then run separately.

## Existing suite: same queries, before and after

| Measure | 2026-12-09 after | 2026-12-16 after |
|---|---:|---:|
| Cases | 11 | 11 |
| Recall@K | 1.000 | 1.000 |
| Precision@K | 0.382 | 0.382 |
| MRR | 0.886 | 0.886 |
| Claim recall | 1.000 | 1.000 |
| Citation accuracy | 1.000 | 1.000 |
| Unsupported detection | 1.000 | 1.000 |
| Context bytes (full bundle) | 456,125 | 416,891 |
| Context bytes (compact) | 217,688 | 199,505 |
| Total latency | 731.8 ms | 1,103.1 ms |

Raw reports: [`reports/retrieval-eval-after-2026-12-09.json`](../../reports/retrieval-eval-after-2026-12-09.json)
and [`reports/retrieval-eval-after-2026-12-16.json`](../../reports/retrieval-eval-after-2026-12-16.json).
Rendered: [`retrieval-eval-after-2026-12-16.md`](retrieval-eval-after-2026-12-16.md).

The retrieval metrics are unchanged. The approved corpus and the machine also changed between
the two runs, so the context-size and latency differences are not attributed to this change.
No record count is used as a quality measure.

## New external-collection suite

Six deterministic cases: one collection-filtered query, one collection-filtered negative,
two cross-domain queries and two negative cases (nonexistent session, malicious instruction).

| Measure | Value |
|---|---:|
| Cases | 6 |
| Recall@K | 1.000 |
| Precision@K | 0.667 |
| MRR | 0.805 |
| Unsupported detection | 1.000 |
| Context bytes (full bundle) | 151,152 |
| Context bytes (compact) | 69,410 |
| Total latency | 672.2 ms |

Raw report: [`reports/retrieval-eval-collections-2026-12-16.json`](../../reports/retrieval-eval-collections-2026-12-16.json).
Rendered: [`retrieval-eval-collections-2026-12-16.md`](retrieval-eval-collections-2026-12-16.md).
Suite: [`config/retrieval-eval-2026-12-16.json`](../../config/retrieval-eval-2026-12-16.json).

The collection filter returned only records associated with the collection. The pending GDHF
session, standards and question records are not yet in the approved public snapshot, so this
suite measures the collection mechanism and the existing approved corpus, not the new pending
content. Negative cases returned no records.

## Limits

- Expected records were chosen by the reviewer, not derived from the question automatically.
- Finding an expected record is a coverage proxy, not proof that its evidence answers the
  question.
- This is deterministic retrieval only. No LLM answer evaluation was run.
- The full `check-reports` run still has pre-existing errors in older reports; the two new
  synthesis reports pass `check-reports` individually with zero errors and zero warnings.
