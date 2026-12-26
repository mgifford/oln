# Reflections: delivering the roadmap and health-commons sources (2026-12-26)

This is a public retrospective on phases 1–6 of #155 and the #154 source capture. It records
what the merged work and checks showed, not an independent evaluation. Evidence: `main` at
`8730be20`; 725 tests passing; `validate` 0 errors and the same 2 terminology warnings; 249
records (201 approved, 48 pending), 2 staged updates, 0 configured peers; browser smoke and
axe on 20 default pages clean; remote-MCP tests 120 passing.

## Merged is not the same as closed

Phase 5 and 6 were delivered as a stack: the maintenance PR was merged into the
community-node branch, then the community-node PR squash-merged both into main. The code and
docs were present on main, but #161 remained open because its PR body had no GitHub closing
keyword. #156 had the same leftover state from Phase 1. Both were found by checking issue
state after merge and were then closed with evidence.

**Reflection:** after a merge, check the issue and roadmap state as well as the diff. A merge
is a code fact; a closed issue is a separate administrative fact. Use a closing keyword in
the PR body where possible and verify the rendered checklist.

**Guard used:** before closing, the post-merge commit was located on `main` and the tests,
validation and discovery checks were run from that clean tree. The roadmap's six checkboxes
were then ticked; the roadmap itself stays open for the real-world outcomes it names.

## Stacked work needs an explicit base

#168 was based on `feat/community-onboarding-federation`, not `main`. That was deliberate:
it kept the Phase 6 diff separate while #167 was waiting. The merge order was chosen by the
owner and the squash merge carried both into main. A future reader looking only for a linear
commit can lose that relationship.

**Reflection:** state the stack and expected merge order in the PR body, and treat a base
branch as a dependency, not a detail. After the base merges, check the resulting main tree
before deleting either branch. The handover records the stack because the commit title on
main names only the outer PR.

## Tests catch documentation claims that outrun the code

The federation work first said a changed peer revision would show on the record page
immediately after import. The implementation stages an `origin` update first; the page only
shows the available revision after a person applies it. A test exposed the gap and the
wording was corrected before merge. Similarly, the public capability table still described
the event, capture, community and maintenance work as planned after those phases were built;
the 2026-12-25 refresh changed only the rows it could evidence and left incomplete work
labelled planned/prototype.

**Reflection:** write the observable claim next to the code path and make one test assert
it. Treat generated public documentation as a user-facing surface. When a new capability is
added, update the capability table from checked evidence rather than letting the previous
stage label age into a false statement.

## Citation is not independent confirmation

The DHCF landscape cites OpenUK's NHS guidance and Apperta's coPHR blueprint. The custodians
report names Apperta and NLnet as examples. Those relationships are now traceable, but each
text remains its author's position. The source map says “cited by” and “informs”, not
“verified by”. Repeating the same claim through a chain of documents does not multiply the
evidence.

**Reflection:** record the direction of a citation and its author. A single source can be
readable, relevant and still not evidence of adoption or outcome. Give every arrow a plain
words text equivalent, and keep source claims, proposals, design decisions and observations
in different fields.

## A denominator can change the sentence

The DHCF manifesto's missing-information claim points to Burnett et al. (2011). The study
observed 1,161 surgical outpatients; 175 had missing clinical information. The 35 patients
with a perceived risk of harm are 3% of all 1,161, but 20.5% of those 175. The famous
“nearly 2 million” figure is a tentative extrapolation to 66 million outpatient
attendances, not a count of observed patients. Doctors reported the risk and the study was
limited to three teaching hospitals and surgical clinics.

**Reflection:** store and repeat the denominator and the study's unit of analysis. Do not
promote a proposal, a model, an advocacy claim or an extrapolation into an observed
outcome. This is as important for a model assisting a reviewer as it is for a human.

## Pending work must stay visibly pending

The 15 health-commons records are real files in the repository but pending, public-scope
proposals. The tests confirm they do not appear in the public record list, site, JSON
exports or MCP search. Their claims and evidence also have `review_status: pending`; no
human review was invented.

**Reflection:** a repository file is not a publication. Keep the pending state explicit,
write the evidence limitations, and let a person decide whether to list it. The 2017/2018
Apperta documents and the 2026 DHCF reports remain source descriptions, not validation of
the proposed patient-transfer or funding outcomes.

## Cleanup after squash merges needs PR evidence

Git ancestry alone was misleading: GitHub merged these PRs by squash, so several feature
branches are not ancestors of `main` even though their content is on main. The three
branches from this sequence were removed only after checking their merged PRs and comparing
their commits/trees with main, and only the three were touched. Other local branches,
remote branches, worktrees and stashes were left alone.

**Reflection:** use the pull-request state and the content diff as well as `git branch
--merged`. Cleanup is a risk reduction when it removes known merged work; it is not a reason
to delete anything that may hold an unmerged patch. Record the names removed and the
untouched remainder in the handover.

## What remains open

- The roadmap's definition of success still needs real-world outcomes: an independent
  community node, a completed event pilot and measured reuse. The six merged work orders do
  not establish them.
- 48 pending public proposals and two staged updates wait for optional human decisions.
  #7, #149 and #152 are maintenance review inputs; #45 is an optional human-review queue.
- Apperta's 2016 model and the coPHR proposal need current terms and independent evidence
  before being used as descriptions of present practice. The date conflict recorded for
  EHRCON25 and the missing transcripts/timestamps remain unresolved.
- No independent reviewer has executed the evaluation prompts supplied by this node. The
  prompts are instructions for that work, not evidence that it happened.
