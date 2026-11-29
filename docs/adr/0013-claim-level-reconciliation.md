# 13. A difference can be recorded against one claim

Date: 2026-11-30
Status: accepted

## Context

Reconciliation was record-level. With claims introduced, two nodes could agree on the record's
direction and still differ about one assertion inside it. The record-level state forced a
choice between saying nothing and implying the whole record was disputed.

## Decision

A claim may carry its own `reconciliation`: `open`, `converged` or `accepted-divergence`, with
a note required once settled. The record-level reconciliation remains for differences that
concern the record as a whole.

```sh
python3 scripts/oln.py reconcile <record-id> open --claim <claim-id> --note "Nodes differ here"
python3 scripts/oln.py reconcile <record-id> converged --note "Record-level difference settled"
```

The site shows the difference inside the claim it belongs to. Reconciliation of a published
record is staged like any other change.

## Consequences

- A disagreement can be precise: this claim, not the whole record.
- The same validation rules apply at both levels, through one helper, so a settled difference
  cannot be recorded without a reason.
- Claim-level state travels with the record in a bundle, because claims do.

## Limits

- Readings are still per record, so a received reading cannot be attached to a specific claim.
- There is no negotiation or counter-proposal, and no history of a claim's reconciliation.
- A claim's reconciliation does not reopen when the sources behind it change.
