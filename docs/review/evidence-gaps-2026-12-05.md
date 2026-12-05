# Evidence and lifecycle gaps — 2026-12-05

Deterministic scan of the 58 pending records. This is review preparation, not an approval.

## What the scan found

- **58 pending records**; all have at least one source.
- **0** pending records with claims but no evidence list.
- **0** pending records with evidence but no claims.
- **1 claim without a matching evidence entry**: `occ-terminology-architecture` /
  `occ-both-hypothesis`. The claim says the “both servers” position is an unverified hypothesis;
  the record may intentionally leave it without an evidence object. Do not add evidence just to
  fill the slot — decide whether it is an editorial hypothesis or a testable claim.
- **0** pending questions without `question_status`.
- **1 experiment missing its `question` field**: `govstack-mcp-server-test`. It has hypothesis,
  method, expected, observed and result, but does not point at a question. Decide whether to
  link it or leave it as a stand-alone experiment.

## What this does not mean

A record can have sources and no formal `claims`/`evidence` objects; not every statement is a
checkable claim. The scan only finds structural gaps. It cannot decide whether a source supports
a claim, whether a licence is settled or whether a conversation happened.

## Suggested handling

1. `occ-terminology-architecture`: decide whether `occ-both-hypothesis` is an editorial
   hypothesis. If it is, leave it without an evidence object and say so in `notes`; if it is
   testable, link the evidence that would test it.
2. `govstack-mcp-server-test`: decide whether it belongs to a research question. If yes, add the
   `question` id; if no, leave it and record why.
3. Do not bulk-add evidence objects to satisfy the scan.

## Reproduce

```sh
python3 - <<'PY'
import json, glob
rows=[json.load(open(p)) for p in glob.glob('knowledge/*.json')]
pend=[r for r in rows if r.get('review_status')=='pending']
print(len(pend))
# The full check is described in the review notes; validate the tree after any change.
PY
python3 scripts/oln.py validate
```
