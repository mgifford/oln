# PR summary: GovStack, Kill the Clipboard and the International Patient Summary

Prepared 2026-12-04. This file describes the branch `govstack-integration`. It is committed as
a review aid, not a knowledge record.

## Suggested title

Add the GovStack, Kill the Clipboard and International Patient Summary knowledge clusters

## Suggested PR body

### What this adds

The branch adds **27 pending knowledge records** in five knowledge commits, plus follow-up
commits for source tracking, a terminology clarification and these notes:

- **GovStack (25 records):** 12 resources, 11 questions, 2 disagreements, covering the
  lifecycle, governance, requirement model, DPI architecture, procurement, compliance
  evaluation, sandbox/simulation, institutional readiness, marketplace, open-source
  stewardship, health infrastructure and an eight-dimension evaluation framework.
- **Kill the Clipboard (1 resource):** the CMS-led US campaign for patient-controlled QR/SHL
  sharing of health summaries, with the pledge, the FHIR/IPS payload, reader paths, four
  implementations and the evidence limits.
- **International Patient Summary (1 resource):** the IPS standard family, the CEN conformance
  blocks, the HL7 FHIR implementation guide, the four requested sources and the evaluation gap.

Nothing is approved or published. Every new record is `pending`, `verification: unverified`,
and carries `assisted_by` for the AI drafting.

### Commits

| Commit | What it does |
|---|---|
| `13064ab` | Adds the 25 GovStack records, the `digital-public-infrastructure` and `evaluation` topics, three staged updates and the implementation report. |
| `553d826` | Reconciles the cluster with the upstream GovStack records: renames and narrows the two duplicate records and adds 22 typed relations. |
| `cccda93` | Adds the Kill the Clipboard record. |
| `c3210e4` | Adds the International Patient Summary record. |
| `4615316` | Stages the Pax sponsor status as an update to the approved GDHF exhibit record. |
| `c77d01d` | Adds 15 CMS, IPS and EWARS sources to source tracking. |
| `d665841` | Stages a clarification that the Indian School of Business is an institution in India. |
| final commit | Adds this PR summary and the EWARS research todo. |

### Staged updates

Five updates from this change are staged in `knowledge/updates/`, all `pending`:

- `procurement-ditap` — link the DITAP record to the GovStack procurement record.
- `oln-automated-checks-experiment` — link to the compliance evaluation and evidence question.
- `wsg` — link to the accessibility/sustainability question and the evaluation framework.
- `gdhf-2026-exhibit-leads` — record that PAX is listed as a GDHF 2026 Content Sponsor.
- `gdhf-2026-ai-commons-day-two` — clarify that the Indian School of Business is a business school
  in India, not a reference to Indigenous peoples of the United States.

Three further updates are upstream: `fhir-openehr-shared-vocabulary`, `gdhf-2026-open-models-panel`
and `health-open-health-stack`. They are already on `origin/main` and are not part of this diff.

### Source tracking

`config/sources.json` gains 15 entries:

- **CMS:** the pledge page, the provider guide, the Interoperability Framework and the
  MIT-licensed QR reader repository.
- **IPS:** the HL7 FHIR IG continuous build, the IPS coordination site, FprEN 17269 and the
  Canadian value white paper.
- **EWARS:** the WHO EWARS page, the Bangladesh/DHIS2 integration story, EWARS-csd, the DHIS2
  connector, the CHAP EWARS model, the UNHCR operational guide and the Rohingya review.

The new entries show as `not checked` until `check-sources` runs. The PDF entries use a content
hash over the first 256 KiB, so a change later in a large PDF may not be detected.

### Reconciliation with existing work

`origin/main` already had six GovStack records, typed relations (ADR 0020) and upstream
inventories (ADR 0021). This branch does not overwrite or delete any of them:

- `govstack-overview` was renamed **`govstack-lifecycle`** and narrowed to the eleven-stage
  lifecycle and feedback analysis. The upstream `govstack` record remains the entry point.
- `govstack-standards-governance` was renamed **`govstack-working-groups`** and narrowed to the
  working groups, roles and decision records. The upstream
  `govstack-specification-governance` remains the authority record.
- No upstream record was edited or deleted. The only rebase conflict was
  `config/topics.json`; upstream `gender` was preserved and the two new topics were added.
- The health records are new; they link to the existing DPI-H, DPG, health-standards-map and
  cross-border records rather than duplicating them.

### Records, by review priority

**Review first — the two health records**

- `health-kill-the-clipboard` — check what CMS means by "verified" identity, and whether the
  four implementations support the summary. The record separates the QR (SHL pointer), the
  payload (FHIR/IPS) and the campaign.
- `health-international-patient-summary` — check the version caveat: the HL7 IG link is the
  continuous build for 2.0.1 (STU 2), and the EU PDF is FprEN 17269:2019, a final draft. The
  published EN and a published IG release should replace or confirm them before approval.

**GovStack resources (12)**

`govstack-lifecycle`, `govstack-working-groups`, `govstack-specification-framework`,
`govstack-dpi-architecture`, `govstack-procurement`, `govstack-compliance-evaluation`,
`govstack-sandbox-simulation`, `govstack-institutional-readiness`, `govstack-marketplace`,
`govstack-open-source-stewardship`, `govstack-health-infrastructure`,
`govstack-evaluation-framework`.

**GovStack questions (11)**

Requirements traceability, compliance evidence, interchangeability, adapter conformance,
upstream contribution, DPG readiness transfer, accessibility/sustainability, health-standards
division, shared testing infrastructure, standards feedback, total cost of ownership.

**GovStack disagreements (2)**

- `govstack-compliance-model-disagreement`: Level 1/2 thresholds versus the 100% REQUIRED rule.
- `govstack-accessibility-requirement-disagreement`: WCAG 2.1 AA RECOMMENDED versus the
  playbook's WCAG 2.2 AA "must".

Both keep `reconciliation.status = open`; neither silently chooses a winner.

### Evidence and provenance

- 93 claims and 93 evidence items across the 27 records.
- 36 typed relations (4 `documented`, 32 `proposed`) using the ADR 0020 vocabulary.
- 77 unique source URLs, 163 source references; 62 URLs were not previously cited in the
  repository and 15 were reused.
- New GovStack sources include the specifications, framework repository and decision records,
  compliance and testing pages, the marketplace and service-company assessment, the playbook,
  the DPI and maturity chapters, and the service patterns.
- New health sources include the CMS launch release, pledge page, provider guide and
  interoperability framework; the CMS open-source SHL reader; the SHL protocol; the SMART
  Health Cards framework; the HL7 IPS IG; the IPS coordination site; FprEN 17269:2019; the
  Canadian CHIEF white paper; and the peer-reviewed QR case report.

### What reviewers should decide

1. **Companions or fold.** Keep `govstack-lifecycle` and `govstack-working-groups` as narrowed
   companions, or fold their unique material into `govstack` and
   `govstack-specification-governance`?
2. **Health question overlap.** Merge `govstack-health-standards-division-question` with
   `govstack-health-relationships`, or keep both with the `overlaps` relation?
3. **Documented relations.** Confirm the four `documented` relations: FHIR and openEHR in
   `govstack-health-infrastructure`, and FHIR and SHL in `health-kill-the-clipboard`. The rest
   are proposals.
4. **The two conflicts.** Keep them open until GovStack answers, or record accepted divergence?
5. **Health version caveats.** Confirm the published EN 17269 and a published HL7 IG release
   before approving the IPS record.

### Validation

```sh
python3 -m unittest discover -s tests -b   # 438 tests, OK
python3 scripts/oln.py validate            # 126 records, 0 errors, 1 pre-existing warning
python3 scripts/oln.py build               # site/ built; 85 public records
python3 scripts/oln.py preview             # preview/ built; 126 records, 41 pending
python3 scripts/oln.py doctor              # 126 records; 8 staged updates
```

The one warning is a pre-existing terminology warning in
`knowledge/gdhf-2026-ai-commons-day-two.json` (`indian`), unrelated to this branch.

MCP: no tool or API changes. Pending records remain invisible to the public endpoint; `GovStack`
and `Kill the Clipboard` return no public records until approved. The branch was checked with
the local MCP server; no new MCP surface is introduced.

### Risks and limitations

- The GovStack cluster is desk research. No implementation was tested, no compliance report or
  SRS was obtained, and no government official was interviewed.
- The two health records depend on public pages and two PDFs. The HL7 IG is a continuous build
  and the CEN document is a final draft; the record says so.
- The Kill the Clipboard evidence is preliminary, and the Canadian white paper is an industry
  white paper, not a peer-reviewed evaluation.
- No vendor is named or evaluated; nothing here is an endorsement.
- No approval or verification is included. The branch is pushed for review; nothing is published.
- The new tracked sources have not been fetched yet; their revisions are not reviewed.

### Checklist

- [ ] Review the two health records first.
- [ ] Decide the companion-record question.
- [ ] Decide the health-question merge.
- [ ] Confirm the four documented relations.
- [ ] Confirm or replace the IPS version sources.
- [ ] Keep the two disagreements open or record accepted divergence.
- [ ] Run the validation commands above.
- [ ] Review the new tracked sources when `check-sources` is run.
- [ ] Approve only after a person checks sources, licences and sharing.

## Files changed

- `config/topics.json` — two topics added; upstream `gender` preserved.
- `config/sources.json` — 15 CMS, IPS and EWARS sources added.
- 25 `knowledge/govstack-*.json` records.
- `knowledge/health-kill-the-clipboard.json`.
- `knowledge/health-international-patient-summary.json`.
- `knowledge/updates/procurement-ditap.json`,
  `knowledge/updates/oln-automated-checks-experiment.json`, `knowledge/updates/wsg.json`,
  `knowledge/updates/gdhf-2026-exhibit-leads.json`,
  `knowledge/updates/gdhf-2026-ai-commons-day-two.json`.
- `reports/govstack-integration-2026-12-04.md` — the implementation report (a review aid, not a
  knowledge record; can be dropped from the PR if the repository prefers not to keep it).
