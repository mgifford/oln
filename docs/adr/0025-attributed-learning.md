# 25. Attributed learning from independently maintained projects

Date: 2026-12-09
Status: proposed (owner review pending)

## Context

OLN's purpose includes discovering useful practice elsewhere, evaluating it, adapting it and
contributing the learning back. The collaboration with Dan Goodwin's Research Archive Template is
the first substantial case. Without a recorded practice, each collaboration would invent its own
vocabulary, and the line between "inspired by" and "copied without attribution" would depend on
memory. Two failures are likely: rebuilding what OLN already has, and importing a project's schema
or assumptions along with one useful idea.

OLN already has project, practice, evidence, experiment, lesson, question and relationship
records. It does not need a collaboration subsystem.

## Decision

1. **A cycle, not a new record type.** Discovery, comparison, adaptation with attribution,
   evaluation, lessons, sharing and upstream contribution are steps recorded with existing types.
   `docs/ATTRIBUTED-LEARNING.md` is the guide; a `project` record is the discoverable anchor.
2. **A comparison before architecture.** A capability table is written before changing OLN. Its
   job is to name what OLN already does and what will not be rebuilt.
3. **An attribution register is authoritative.** `config/attribution.json` records the upstream
   project, pinned revision, licence, nature of adaptation, affected OLN files, whether code was
   reused, and a possible upstream contribution. `docs/ATTRIBUTION.md` explains the categories;
   `THIRD-PARTY-NOTICES.md` keeps the licence text.
4. **No code reuse without a notice.** Reused or adapted code keeps the copyright and licence,
   names the upstream file and revision, and carries the adaptation comment. Co-author trailers
   are not used unless the person authored the commit.
5. **Preserve the upstream vocabulary.** A verification status is not translated. The original
   wording stays under `upstream.status`; OLN reviews independently.
6. **Reciprocity is visible.** Potential upstream contributions are recorded as `reciprocal`
   entries. Nothing is opened, commented on or submitted without the maintainer's explicit
   approval.
7. **Measure the adaptation.** An experiment, benchmark or report is recorded; a change without a
   baseline is a proposal.
8. **Relationships stay modest.** A `proposed` relation is not a partnership, an endorsement or a
   finding. The project records say the projects remain independently maintained.

## Consequences

- Every substantial collaboration has a project record, a comparison, an attribution entry and,
  where relevant, an experiment or lesson. The cycle is discoverable through the site, search,
  graph and MCP bundle.
- The attribution register is small and manually maintained. A test checks categories, upstream
  pins, licences, named files and independence claims; it cannot check whether a description is
  honest.
- A project that does not welcome contribution is still a valid subject: the cycle ends at
  "share reviewed findings" and does not manufacture a contribution.
- The first example adds documents and records, not a service or a dependency.

## Rejected

- A new `collaboration` record type: duplicates projects, practices, relations and lessons.
- Importing an external project's schema: couples OLN to another project's internals.
- A code-vendoring policy without a register: notices get lost and revisions drift.
- Treating a comparison as an endorsement: a useful project is not a partner.

## Limits

The practice cannot prove an adaptation is good or a comparison complete. A model may draft the
comparison; a person owns the attribution and publication decision. The register records what was
known at the review date, not a permanent legal opinion.
