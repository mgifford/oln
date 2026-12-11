# Retrieval evaluation: before and after, 2026-12-09

This is a deterministic retrieval comparison over 11 known-answer cases. It separates retrieval
from answer generation: no model is called, and a found record is a coverage proxy, not a judgement
that the evidence answers the question.

## Method

- **Baseline**: `main` at `1543931`, run from a detached worktree of that commit. The same suite,
  the same approved public corpus and the same in-process MCP calls.
- **After**: the working branch, after the acronym expansion, the stricter multi-term bundle
  threshold, title-aware ranking and the enriched bundle.
- **Suit**: `config/retrieval-eval-2026-12-09.json`, 11 cases: known answers, a claim-level
  answer, two unsupported questions, a disagreement, two multi-source questions and two acronym
  expansions.
- **Tool**: `get_research_bundle` with `limit: 5`, `depth: 0`. No LLM answer evaluation.
- Raw results: [baseline](../../reports/retrieval-eval-baseline-2026-12-09.json) and
  [after](../../reports/retrieval-eval-after-2026-12-09.json); the generated case tables are in
  [baseline](retrieval-eval-baseline-2026-12-09.md) and [after](retrieval-eval-2026-12-09.md).

## Overall

| Measure | Baseline | After | Change |
|---|---:|---:|---|
| Recall@5 | 0.727 | **1.000** | +0.273 |
| Precision@5 | 0.255 | **0.382** | +0.127 |
| MRR | 0.682 | **0.886** | +0.204 |
| Claim recall | 1.000 | 1.000 | unchanged |
| Citation accuracy | 1.000 | 1.000 | unchanged |
| Unsupported-answer detection | 0.500 | **1.000** | +0.500 |
| Contradiction retrieval | not exercised | not exercised | — |
| Context bytes, full bundle | 263,883 | 456,125 | +73% |
| Context bytes, compact bundle | not available | **217,688** | −17.5% vs baseline full |
| In-process latency, 11 calls | 444.6 ms | 240.7 ms | not a controlled benchmark |

The full bundle now carries source references, verification counts, limitations and related
projects, so it is larger. `compact: true` trims summaries, lists and limits and is smaller than
the old full bundle while keeping the improved recall. The latency figures are single in-process
runs on one machine and should not be read as a performance claim.

## What changed

1. **Acronym and expansion terms.** `config/search-synonyms.json` groups FHIR, WCAG, ATAG, DPG,
   DPI, GPS, OCC, OCL, MCP, EHR and SNOMED. A query for the acronym also matches the expansion, and
   a query for the exact expansion also matches the acronym. The groups are published at
   `site/search-synonyms.json` so the local and remote servers match.
2. **A bundle is stricter than a search box.** For a question with two or more meaningful words,
   a record must match at least two. A single incidental word in a record's notes no longer makes
   it part of the research context. This is what fixed the "capital of Mongolia" false positive.
3. **Title matches count.** When a query term is in a record's title, it is stronger evidence that
   the record is about the question. The rank is `matched terms + title matches`, then matched,
   then weighted score. The weight is small enough that a record matching more of the question
   still wins.
4. **The compact bundle.** `get_research_bundle` accepts `compact: true`. It keeps ids, stances,
   review state, short quotations and limitations but trims long summaries and caps the source,
   limitation and related-project lists.
5. **Short terms match at a word start.** A demonstration query exposed a separate bug: the term
   `ai` matched inside `said`, `available` and `detail`, so an AI question could rank unrelated
   records. Search now treats a term as a word prefix, not an arbitrary substring. The 11-case
   retrieval metrics are unchanged after the fix; it removes a class of false positives that the
   suite did not cover.

## Case-level result

| Case | Kind | Recall@5 | MRR | Note |
|---|---|---:|---:|---|
| `fhir-openehr` | known-answer | 1 → 1 | 1.0 → 1.0 | Unchanged. |
| `dpg-registry` | known-answer | 1 → 1 | 0.5 → 1.0 | The direct record now ranks first. |
| `occ-terminology` | known-answer | 1 → 1 | 1.0 → 1.0 | Unchanged. |
| `unsupported-topic` | unsupported | 1 → 1 | 1.0 → 1.0 | Both runs return nothing. |
| `unsupported-personal` | unsupported | 0 → 1 | 0.0 → 1.0 | Baseline returned a record because "Mongolia" appeared in its notes; the two-term threshold removed it. |
| `disagreement` | conflicting | 1 → 1 | 1.0 → 1.0 | The disagreement record is found; the approved corpus has no challenge evidence to measure. |
| `multi-source` | multi-source | 1 → 1 | 1.0 → 1.0 | Both expected records found. |
| `indigenous-openehr` | multi-source | 1 → 1 | 1.0 → 1.0 | Both expected records found. |
| `fhir-expansion` | acronym | 0 → 1 | 0.0 → 0.5 | Expansion plus title weighting finds the FHIR/openEHR comparison. |
| `wcag-expansion` | acronym | 0 → 1 | 0.0 → 0.25 | Expansion finds the Drupal WCAG record; a generic accessibility record ranks first. |
| `claim-known-answer` | known-answer | 1 → 1 | 1.0 → 1.0 | The expected claim is returned with its canonical anchor. |

## Limits

- The expected records and claims were chosen by one reviewer. A different reviewer could choose
  other anchors, and finding one says nothing about whether the returned claims support an answer.
- The approved corpus has **no approved evidence with `stance: challenges`**, so
  `contradiction_retrieval` is `null`. A disagreement record and a synthetic bundle test exercise
  the path; a real challenge-evidence evaluation needs research and review, not a retrieval tweak.
- The `unsupported` cases are two questions. They show the threshold works on these examples, not
  that the node can detect every unsupported question.
- The corpus is small and English-only. Acronym expansion is a hand-maintained config file; it will
  drift if it is not reviewed with the corpus.
- The suite does not exercise topic, date or verification filters, remote HTTP calls, embeddings
  (there are none) or LLM answer quality.
- The compact bundle trims text. A consumer that needs the full limitations or source positions
  should use the default bundle.

## Reproduce

```sh
python3 scripts/retrieval_quality.py \
  --suite config/retrieval-eval-2026-12-09.json \
  --suite-json reports/retrieval-eval-after-2026-12-09.json \
  --suite-markdown docs/analysis/retrieval-eval-2026-12-09.md
```

For the baseline, use a detached worktree of `1543931`, copy the current evaluation script into
it, and run the same command with `--root <worktree>`. The old bundle ignores `compact`, so the
baseline compact figure is not available.
