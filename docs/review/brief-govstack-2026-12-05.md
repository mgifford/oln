# One-page brief: GovStack cluster

Thirty-one pending records; 11 core records and 12 questions. Full detail is in
[the GovStack packet](govstack-2026-12-05.md).

## The five decisions

1. **Compliance evidence.** `govstack-compliance-evaluation` carries the merged PR #46 evidence:
   54 rows, 32 products, two models. **Recommendation:** approve only after checking the counts
   and the limitations; keep “self-assessment” and “unresolved migration” explicit.
2. **Accessibility conflict.** Requirements say RECOMMENDED WCAG 2.1 AA; the playbook says “must”
   WCAG 2.2 AA. **Recommendation:** keep the disagreement and quote both instruments. Do not
   reconcile them into a single requirement.
3. **Marketplace.** **Recommendation:** approve only if GovMarket is described as discovery, not
   endorsement, procurement or conformance.
4. **Health boundary.** **Recommendation:** approve the core health-infrastructure and
   DPI-architecture records, but leave `govstack-health-relationships` as an open question. Keep
   horizontal GovStack capabilities separate from FHIR/openEHR and clinical software.
5. **Evaluation framework.** The eight-object framework is an OLN proposal. **Recommendation:**
   either move it to a separate OLN method record or label it clearly as a proposal; do not
   present it as a GovStack-published framework.

## Review order

`govstack` → `govstack-building-blocks` → specification framework/governance → compliance →
accessibility → marketplace → health/DPI → evaluation framework → supporting records →
questions.

The 12 questions can stay questions. They need a status and, where possible, an owner; they do
not need an answer to be approved.
