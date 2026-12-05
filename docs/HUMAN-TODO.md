# Human TODO

Things only a person can do. An agent may generate a worksheet, run the commands and draft
wording; it must not tick these items, supply evidence, or approve an update. The procedure is
in `docs/SKILL-REVIEW.md`.

Open: **3 skill reviews**, the surface typing in item 4, the GovStack records in item 5, and the Open Contracting resources in item 6. Last written 2026-12-05.

Reviewing without a network, for example on a flight: `docs/REVIEW-ON-FLIGHT.md`.

## How an item closes

1. Run `python3 scripts/oln.py skill-review --record <id>`.
2. Read the upstream at the pinned revision, not the default branch.
3. Either stage the wording you would change, or record that you read it and found nothing to
   change.
4. Run `python3 scripts/oln.py validate` and `python3 scripts/oln.py updates`.

There is no field for "read, no change" yet (it is one of the open questions in
`docs/SKILL-REVIEW.md`). Until there is, a review that finds nothing to change is closed by a
commit message or a note on the pull request, not by the tool.

---

## 1. Review `accessibility-skills`

**Pinned at** `3f7adea` (2026-11-12), `mgifford/accessibility-skills`, AGPL-3.0.
**Record says:** “Topic-specific agent skills with reviewed upstream synchronization.” The
`position` still reads “Source reference; description requires maintainer review.”

**What the repository contains at that commit:** 31 directories under `skills/` and 33
`SKILL.md` files, including `ai-workflows/critic` and `ai-workflows/planner`; `evals/` (66
entries), `responses/` (55), `roles/` (40), `perspectives/` (15), `tests/` (8); `docs/`
including `OPERATING_MODEL.md`, `SYNC_WORKFLOW.md`, `ROLE-CURATION_GUIDE.md`,
`ARCHITECTURE.md`, `AI_AUDIT_GUIDE.md`, `LEARNINGS.md`; root `ACCESSIBILITY.md`, `AGENTS.md`,
`README.md`, `LICENSE`.

**Read first** (at the pin, not `main`):
- [Repository tree](https://github.com/mgifford/accessibility-skills/tree/3f7adea8127056fbff1e00ba6784acf39cf9cd81)
- [`docs/OPERATING_MODEL.md`](https://github.com/mgifford/accessibility-skills/blob/3f7adea8127056fbff1e00ba6784acf39cf9cd81/docs/OPERATING_MODEL.md)
- [`docs/SYNC_WORKFLOW.md`](https://github.com/mgifford/accessibility-skills/blob/3f7adea8127056fbff1e00ba6784acf39cf9cd81/docs/SYNC_WORKFLOW.md)
- [`README.md`](https://github.com/mgifford/accessibility-skills/blob/3f7adea8127056fbff1e00ba6784acf39cf9cd81/README.md)

**Decide:**
- Does the summary describe **the skills**, or the **synchronisation model**? “Reviewed upstream
  synchronization” names a process; the record may be pointing at `SYNC_WORKFLOW.md` rather
  than at the 31 skills.
- If the process is the subject, should the record's source become
  `docs/SYNC_WORKFLOW.md` at this revision, with the repo URL kept as the collection?
- Is “topic-specific” accurate for 31 skills across `roles/` and `perspectives/`? If not, what
  is the one-line replacement?
- Is AGPL-3.0 confirmed by `LICENSE` at this commit, as `config/sources.json` claims?

**Close with:**
```sh
python3 scripts/oln.py skill-review --record accessibility-skills
# after reading, stage the wording you would change
python3 scripts/oln.py updates
```

## 2. Review `mai-skills`

**Pinned at** `5ca6fcf` (2026-11-11), `mikemai2awesome/agent-skills`, MIT.
**Record says:** “Native-first frontend and platform-specific coding guidance; adapt to project
context.”

**What the repository contains at that commit:** `skills/` only, with 10 skills —
`brightcove-player`, `format-storybook`, `frontend-a11y`, `frontend-conventions`,
`frontend-design-2010s`, `grill-my-design`, `ios-a11y`, `more-css`, `socratic-provocateur`,
`tiny-css`. There is no repository-level `docs/`, but 9 of the 10 skills carry an
`evals/evals.json` and 5 carry `references/` (for example `frontend-a11y/references/*.md`).
Root: `README.md`, `ACCESSIBILITY.md`, `LICENSE`.

**Read first:**
- [Repository tree](https://github.com/mikemai2awesome/agent-skills/tree/5ca6fcf3a2d8a181ad597825dc799a250ccae7cd)
- [`README.md`](https://github.com/mikemai2awesome/agent-skills/blob/5ca6fcf3a2d8a181ad597825dc799a250ccae7cd/README.md)
- [`skills/frontend-a11y/SKILL.md`](https://github.com/mikemai2awesome/agent-skills/blob/5ca6fcf3a2d8a181ad597825dc799a250ccae7cd/skills/frontend-a11y/SKILL.md)
  (the file this node tracks)

**Decide:**
- Does “native-first” and “platform-specific” describe what the 10 skills say at this commit,
  or is that the record's summary of an impression? Quote the line you relied on.
- Is “adapt to project context” the project's own instruction (check the README), or the
  record's inference? If it is an instruction, the wording should be attributed.
- Nine of the ten skills ship `evals/evals.json`. Are those runnable evaluations, fixture
  prompts, or assertions about behaviour? The record says nothing about them; decide whether
  it should, and whether one of them is evidence worth attaching.
- `ios-a11y` has no `evals/`. Is that a gap worth naming, or not the record's business?
- Which is the canonical entry point: the collection, or `frontend-a11y`?

**Close with:**
```sh
python3 scripts/oln.py skill-review --record mai-skills
python3 scripts/oln.py updates
```

## 3. Review `zivtech-skills`

**Pinned at** `f3493f7` (2026-11-27), `zivtech/accessibility-skills`, GPL-3.0.
**Record says:** “Accessibility planning, testing, critique and evaluation benchmarks.”

**What the repository contains at that commit:** `.agents/skills/` with 9 skills —
`a11y-content-judgment`, `a11y-critic`, `a11y-planner`, `a11y-role-audit`, `a11y-test`,
`acr-reporting`, `bug-reporting`, `maintain-accessibility-skills`, `perspective-audit`;
`.claude/` (72 entries), `.codex/`, `docs/` (224 entries, including evaluation-report and
evidence-finding contracts), `evals/` (3,387 entries), `scripts/` (15), `plans/` (12),
`ollama/` (48).

**Read first:**
- [Repository tree](https://github.com/zivtech/accessibility-skills/tree/f3493f7ecee0fabfbdce62186f52b140fdb0e7ea)
- [`docs/README.md`](https://github.com/zivtech/accessibility-skills/blob/f3493f7ecee0fabfbdce62186f52b140fdb0e7ea/docs/README.md)
- [`.agents/skills/a11y-test/SKILL.md`](https://github.com/zivtech/accessibility-skills/blob/d5fb7e591de9a27d5252a38a5e4e9e1da7393dab/.agents/skills/a11y-test/SKILL.md)
  (the file this node tracks, at its own reviewed revision `d5fb7e5`)

**Decide:**
- Is “evaluation benchmarks” accurate for what `evals/` contains, or does it overstate? If it
  is a benchmark suite, say so with a link; if not, replace the word.
- “Planning, testing, critique” maps to `a11y-planner`, `a11y-test`, `a11y-critic`. Should the
  record name those three, or the nine?
- The repository carries tool-specific scaffolding (`.claude/`, `.codex/`, `ollama/`). Is that
  part of what the record describes, or should the record stay on the skills?
- Is GPL-3.0 confirmed by `LICENSE` at this commit, as `config/sources.json` claims?
- The tracked file is at `d5fb7e5`, the record pin is `f3493f7`. They differ. Is the tracked
  file the right one, and should its revision follow the pin?

**Close with:**
```sh
python3 scripts/oln.py skill-review --record zivtech-skills
python3 scripts/oln.py updates
```

---

## 4. Type each project's surfaces

The records do not yet say which repository belongs to a project, or which API or MCP server it
exposes. Those are ownership judgements, so they are here rather than in a script:

```sh
python3 scripts/oln.py surfaces
```

At 2026-12-03 that reports seven approved projects with no `repository` role and three skill
records with no `skills` role (an eighth project is pending review). For each one:

- Find the project's **own** repository — not a dependency, not a licence file it cites. Note
  who owns it in the position line.
- Record an `api` or `mcp` role only where a source says the project exposes one. The position
  is the claim; exercising the endpoint would be evidence, with a method.
- Stage the change with `set_sources` carrying `role`, `position` and a revision if known.
- If the project genuinely has no repository (a standard, a programme, a community), say so in
  the position rather than pointing at something that merely mentions it.

Done when `surfaces` shows no unexplained gap.

## 5. Review the GovStack records (pending, drafted 2026-12-04)

**Records:** `govstack`, `govstack-building-blocks`, `govstack-specification-governance`,
`govstack-mcp-server-test`, `govstack-ai-skills`, `govstack-health-relationships`,
`upstream-community-mapping-lesson`. A model drafted all seven and every relation in them.

**Decide:**
- Whether the documented relations are supported by the claims and evidence they name, and
  whether any proposed or hypothesis relation should be removed before publication.
- Whether relation subjects (`subject_url`, ADR 0020) are acceptable, or whether products should
  have their own records.
- Whether the health record keeps Open Care Commons' openEHR foundation as a constraint, as
  intended, and whether citing OCC (your own project) needs any further disclosure.
- Whether ADR 0020 and ADR 0021 move from proposed to accepted.

**Read first:** `docs/audit/2026-12-04-govstack-lessons.md` and
`docs/audit/2026-12-04-govstack-backlog.md`; `reports/repositories/govstack.json` and
`reports/mcp/specs.govstack.global.json` are the committed inventories the records cite.

An agent must not approve these records or tick this item.

## 6. Review the Open Contracting Partnership resources for the procurement guide

**Source:** <https://www.open-contracting.org/resources/>

The Procurement guide (`config/guides.json`, series `procurement`) and the procurement records
currently cover DITAP, GovStack procurement, open-source procurement and related policy. The
Open Contracting Partnership publishes practical resources on the contracting process and open
contracting data; those are a likely gap in the guide's account of what happens after a
requirement is written.

**Decide:**
- Which resources are guidance, standards, case studies or advocacy, and which are current.
  Keep the distinction in the source `position`; do not treat a case study as independent
  evaluation.
- Whether the guide should describe the contracting lifecycle explicitly — planning, tender,
  award, contract and implementation — and where disclosure and re-use of contract data fit.
- Whether a new pending record (for example an Open Contracting resource record) is justified,
  or whether the existing procurement records should cite specific resources through staged
  updates.
- Which claims, if any, need evidence beyond the Partnership's own description of its work.
  The Partnership is a source, not an independent evaluator of its own approach.

**Read first:** the resources index above, then the existing procurement records
(`procurement-ditap`, `gov-oss-procurement`, `govstack-procurement`) and the Procurement guide
intro. Check the publication date and licence of each resource before citing it.

**Close with:**
```sh
python3 scripts/oln.py capture <resource-url> --public
python3 scripts/oln.py validate
python3 scripts/oln.py updates
```

A record created this way is `pending`. Do not approve it in the same step; the source still has
to be read and its `position` and limitations recorded.

## What is already done, so a reviewer does not redo it

- All three records are approved public records with a pinned revision and a readable source
  title (applied 2026-12-02, agent baseline).
- `skill-review` writes a worksheet per record with the pinned links, the tracked files and the
  staging commands.
- Validation reports 0 errors, 0 warnings.

## What an agent must not do

- Tick these boxes, claim a review happened, or write the answers.
- Attach evidence it did not read, or change `verification`.
- Approve an update to these records.
