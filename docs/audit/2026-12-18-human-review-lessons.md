# Lessons learned: human review is an option, 2026-12-18

What the review-model correction showed, after the
[2026-12-13 wind-down note](2026-12-13-wind-down-lessons.md) and the
[2026-12-16 review-stream note](2026-12-16-link-check-review-lessons.md). The change is
recorded in [ADR 0027](../adr/0027-optional-human-review.md).

Evidence: `main` at `9fb27e4`; 201 public records, 89 human-reviewed, 112 listed without a
recorded human review, 0 unpublished, 2 staged updates; 657 tests passing; `validate` 0 errors
and the same 2 terminology warnings.

## A count without feasible work is not a queue

The node had published resources faster than one person could review them. Neither the work
nor the capacity was a surprise: the owner had said they could review only a handful a week
and might add dozens. The command still called the 112 unreviewed records "review debt" and
the wind-down lesson proposed reducing intake to fit the queue.

**Rule:** do not call a normal state debt. Before an obligation shapes the interface, check
that someone has the time to do it. If the work is optional, say so and make the desired
action small. `review --sample 5` is an offer; a 112-item list headed "debt" is a demand.

**Guard:** the review command now prints the optional count and offers a sample. `--strict`
returns 1 only for unpublished records or staged updates, not for unreviewed listings.

## Approval, human review and verification are three different facts

One record could be `review_status: approved` (a publication decision), carry
`needs_review: true` (no full review recorded), and be `verification: unverified`. The page
said "Status: approved"; every public page's audience note said "Reviewed public knowledge";
the review note said "Treat it as a draft". None of those statements was the same as the data.
Readers, agents and the owner were being asked to decode the difference from context.

**Rule:** public words should name what happened. Use "listed", "not yet reviewed",
"human-reviewed" and "verified" distinctly. Keep the internal field names when a migration
would cost more than the clarity gives.

**Guard:** the generated record metadata, search results, Markdown records, guides and
`llms.txt`/`agents.md` now derive their label from one helper, `_review_label()`. Tests assert
both states and the neutral note.

## Change the label everywhere the old one is generated

The first change was a policy in one ADR, but the old wording also lived in the CLI output,
HTML, search JavaScript, Markdown exports, generated guidance, schema descriptions and test
assertions. A docs-only change would have left agents still reading "reviewed public
knowledge". Regenerating the MCP fixtures was part of the change, not test noise.

**Rule:** follow a wording change through generated output and its fixtures. If a generated
surface still contradicts the policy, the policy is not yet true for its reader.

## Do not migrate data to fix a vocabulary problem

The 112 `needs_review: true` values were accurate. Clearing them from a script would have
claimed a review nobody did, and editing approved records would have broken their established
update path. Keeping the field meaning and changing its presentation kept the data honest and
made the change small: no record, evidence item, review or staged update was touched.

**Rule:** preserve data that states a fact correctly. Change the interpretation, label or
workflow around it first; migrate only when the field itself causes a real error.

## A misleading gate hides more useful work

The previous handover's first priority was to clear a queue that could not be cleared. That
made the actual options hard to see: two staged updates await a decision, two collection
metadata entries need licence checks, and the Worker deployment was behind. Those are
specific, finishable decisions. The 112 listings were not.

**Rule:** when a status list is too large to act on, separate decisions that unblock
something from optional reading. Use a short sample for the latter and keep a full listing
available without putting it in the default path.

## Check the upstream before acting on "divergent branches"

`git pull` failed on a branch that tracked the old external-collections feature branch. Its
tree matched `origin/main`, and its commits were already in `origin/main`; the remote branch
was the stale side. The error described a branch relationship, not a real content conflict.

**Rule:** compare the current commit and tree with `origin/main`, and check the branch's
configured upstream, before merging or resetting anything. Switching to `main` and
fast-forwarding lost no work.

## Cleanup is not a licence to delete anything unfamiliar

Two worktrees were clean and their commits were ancestors of `main`; 15 remote branches and
6 local branches were fully merged or patch-equivalent. Those were removed after checking
ancestry, patch equivalence and open pull requests. Four local branches and six non-main
remote branches remain because they contain unique patches (even if some may be superseded),
and the two older stashes remain because they hold changes that have not been shown to be
redundant. The private `local/` content and the local `.codex/` client configuration were not
published; `.codex/` is now ignored.

**Rule:** clean means removing what is provably redundant or regenerable. A clean working
tree is worth less than unrecoverable work. Record leftovers rather than guessing.
