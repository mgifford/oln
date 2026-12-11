# Checking a report against its evidence

A report can be well written and still cite the wrong number, quote a passage that no evidence
contains, or present an unreviewed claim as verified. `python3 scripts/oln.py check-reports`
performs mechanical checks and leaves meaning to a reviewer.

The approach adapts the report-checking practice in the Research Archive Template (see
`docs/ATTRIBUTION.md` entry A2). OLN checks claims and evidence rather than a separate facts
sheet, because OLN does not have a facts database and should not grow one.

## Citation syntax

| Form | Meaning |
|---|---|
| `[record-id]` | the record and its public claims and evidence |
| `[record-id#claim-id]` | one claim and the evidence attached to it |
| `[record-id, other#claim]` | several citations, comma-separated |

The identifiers are the published record id and the local claim id. A claim's canonical citation
is the record URL plus `#claim-<claim-id>`; the checker accepts the short form and reports a
missing record or claim as an error.

## What is checked

Per paragraph, excluding headings, fenced code and `<!-- nolint -->` paragraphs:

| Check | Severity |
|---|---|
| The cited record exists and is public. | error |
| The cited claim exists in that record. | error |
| A quotation of four or more words appears in the cited claim, its evidence or the record. | error |
| A figure of two or more digits, a decimal or a percentage appears in the cited scope. | error |
| A quotation matches private evidence, or a private record is cited. | error |
| A paragraph has no citation. | warning |
| A claim with challenging evidence is cited without mentioning the challenge. | warning |
| A claim rests on evidence revalidated as changed, removed or unavailable. | warning |
| A paragraph uses "verified" language for a claim whose own review is not `confirmed`. | warning |

Numbers in headings, code, URLs and document identifiers (`WCAG 2.2`, `Public Law 111-274`,
`Section 508`, `M-11-15`) are not treated as measurements. A date written `2026-12-09` is
compared as one value.

```sh
python3 scripts/oln.py check-reports reports/example.md
python3 scripts/oln.py check-reports --strict
python3 scripts/oln.py check-reports --json
```

Exit status is 1 when there is an error, or when `--strict` is set and there is a warning.

## What it cannot show

- A correct number attached to the wrong claim passes.
- A correct quotation used to support the opposite conclusion passes.
- Single-digit figures and paraphrases ("about half") are not checked.
- An omitted contradiction that the report never cites is not visible to a mechanical check;
  the bundle and the disagreement index are the places to look for it.
- The check does not establish the semantic truth of a report. It removes easy failures so a
  reviewer can concentrate on meaning.

The checker is not run by the build: existing reports are not retroactively certified, and a
maintainer decides when to enforce it on a report set.
