# 9. Claims are identified inside a record, and evidence attaches to one

Date: 2026-11-30
Status: accepted

## Context

The record summary was the only place a claim could live. Evidence attached to the record, so
a record with two distinct assertions could not say which evidence supported which. Two
examples made the gap concrete:

- `drupal-accessibility` states both a target (WCAG 2.2 AA, ATAG 2.0) and a caveat (a target
  is not a site outcome). Both pieces of evidence pointed at the whole record.
- `health-interoperability` describes two specifications; each specification's evidence
  supported "the record" rather than the specification it defined.

## Decision

A record may carry `claims`: identified assertions with an id and text. Evidence gains an
optional `claim` field naming the claim it bears on. Evidence with no claim supports the record
as a whole and is rendered under "Other evidence".

Claims are embedded, not separate files. The record summary stays the overall claim.

## Consequences

- The site renders each claim with its own evidence, so a reader can see what supports what
  rather than one undifferentiated list.
- A dangling claim reference is a validation error, so evidence cannot point at nothing.
- Claims travel in federation bundles: a peer receives the assertions with the record.
- Reconciliation stays per record. Claim-level disagreement is not modelled yet, and this ADR
  does not pretend otherwise.
- The record summary and the claims can drift apart; nothing enforces that the summary is the
  union of the claims.

## Limits

- A claim has no revision history of its own; editing it follows the record's update path.
- Claim ids are only unique within a record, so they cannot be cited across records.
- There is no status per claim; support and challenge are read from evidence stances.
