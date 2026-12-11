# Evidence revalidation

Evidence goes stale. A page changes, a section is removed, a dataset is republished or a site
disappears. OLN needs to notice that without treating a network blip as proof that a claim is
false, and without asking a model to decide whether a source changed.

`core/revalidation.py` and `python3 scripts/oln.py revalidate` implement a deterministic
comparison. The design adapts the recapture practice in the Research Archive Template; the code
is OLN's. See `docs/ATTRIBUTION.md` entry A1.

## What is compared

For each evidence item that is public, approved and attached to an approved public record:

| Field | Source |
|---|---|
| `url` | the evidence URL |
| `quote` | the passage the evidence relies on, if recorded |
| `locator` | section, page or other locator |
| `revision` | the source revision the evidence was read at |
| `content_hash` | SHA-256 of the last captured bytes, if recorded |
| `last_checked` | the last revalidation date |
| `retrieval_status` | `ok`, `temporarily-unavailable`, `permanently-unavailable`, `restricted` or `not-checked` |
| `revalidation` | the last deterministic result: state, date, method and note |

Unapproved evidence and private evidence are skipped by default. `--include-pending` adds pending
records and their evidence; private evidence is never included in the report.

## The states

| State | Meaning | What to do |
|---|---|---|
| `unchanged` | The content hash or HTTP 304 matches. | Nothing. |
| `evidence-intact` | The source changed, but the recorded quotation is still present. | Read the change; the claim usually stays. |
| `source-changed` | The source changed and no quotation was recorded. | Record a quotation, then re-check. |
| `passage-changed` | The quotation is gone but most of its words remain. | Review the claim against the new wording. |
| `passage-removed` | The quotation is no longer present. | Review the claim; find an archived copy or withdraw the evidence. |
| `source-unavailable` | Timeout, connection failure, 5xx, 408 or 429. | Retry later. **Do not invalidate the evidence.** |
| `source-gone` | HTTP 404 or 410. | Review the claim; an archived copy may preserve it. |
| `contradiction-found` | A person recorded new evidence that contradicts the claim. | Review both evidence items; keep both stances visible. |

A refusal (401, 403, 451) is `source-unavailable` with `retrieval_status: restricted`. It is not
evidence that the source changed or that the claim is false.

A changed source does not invalidate every claim attached to it. The report lists the affected
claims and an action; the evidence in the record is preserved. A reviewer decides, through the
normal staged-update path, whether to update the quotation, qualify the claim, add challenging
evidence or withdraw the evidence.

## Proportionate refresh

- One conditional request per distinct URL per run, with `If-None-Match` and
  `If-Modified-Since` from a local cache (`local/revalidation-cache.json`, gitignored).
- No retries, no User-Agent changes, no workaround for a refusal.
- An item is due when it has never been checked or its `last_checked` is at least 30 days old.
  `--force` checks everything; `--max N` bounds a run.
- The command writes `reports/evidence-revalidation-<date>.json`. That report is the review
  queue; it is not a publication and it never changes a record.

```sh
python3 scripts/oln.py revalidate --dry-run
python3 scripts/oln.py revalidate --record <record-id>
python3 scripts/oln.py revalidate --max 25
```

Running the command is a network action and is not part of the build, the tests or a scheduled
job. Respect robots directives, terms of use and access restrictions. If a source refuses, report
it; do not fetch it another way.

## What this does not do

- It does not decide whether a changed source still supports a claim. That is a review.
- It does not prove that a quotation is used correctly, only that it appears in the source.
- It does not detect new contradictory evidence by itself. That is research; when found, record it
  as a separate evidence item with `stance: challenges`.
- It does not replace the tracked-source monitor (`check-sources`), which watches project
  repositories at the source level. Revalidation works at the evidence level and uses the
  passage, not only the revision.
- It does not require an LLM. No model is called.

## Related design

- ADR 0004: evidence and verification are separate from publication approval.
- ADR 0009: claims and claim-level evidence.
- ADR 0024: evidence-centred retrieval never infers verification.
- ADR 0026: claim review and evidence revalidation.
