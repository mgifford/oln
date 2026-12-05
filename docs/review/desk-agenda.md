# Desk agenda

Use this when you have a desk, a network and enough attention to read a source. Do not use it to
batch-approve records.

## Before you start

```sh
git pull
python3 scripts/oln.py doctor
```

Expect **145 records: 87 approved, 58 pending, 9 staged updates**. The default current state is
also in [`STATUS.md`](../STATUS.md).

## Session A — five updates (30–40 minutes)

Work from [`brief-updates-2026-12-05.md`](brief-updates-2026-12-05.md), one update at a time:

1. `gdhf-2026-ai-commons-day-two`
2. `gdhf-2026-policy-dialogue`
3. `gdhf-2026-summary`
4. `dpg-maturity-assessment`
5. `health-open-health-stack`

For each: read the diff, check the named source, then apply or leave staged. Stop after two if
your attention is gone. Eight good decisions are better than fourteen rushed ones.

## Session B — terminology (45–60 minutes)

Work from [`brief-terminology-2026-12-05.md`](brief-terminology-2026-12-05.md). Settle five
decisions, then approve or defer the 13 records. Start with CIEL, the OCL FHIR version and
OCL/Snowstorm. Those three unblock the rest.

Do not answer `occ-terminology-architecture`; keep it an open question.

## Session C — GovStack (90–120 minutes, split in two)

Work from [`brief-govstack-2026-12-05.md`](brief-govstack-2026-12-05.md). Review the 11 core
records first; then decide which of the 12 questions can stay open. Stop before the country and
working-group detail if you are tired.

## Session D — close the queue (30 minutes)

Apply the four cluster-linked updates:

- `fhir-openehr-shared-vocabulary` with terminology
- `oln-automated-checks-experiment`, `procurement-ditap`, `wsg` with GovStack

Then:

```sh
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 -m unittest discover -s tests -b
python3 scripts/check_discovery.py
```

## Session E — M5 (15 minutes)

Open [`REFLECTION.md`](../REFLECTION.md). Pick **one** question and record what would answer it.
Do not write a weekly essay.

## Stop rules

- One update or one record at a time.
- If a source cannot be reached, leave the update staged and write why.
- If two sources disagree, keep both and mark the reconciliation open.
- A decision without a note is not a review: record what you checked.
