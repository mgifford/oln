# Start or join an OLN node

OLN is an early working prototype. A node is one independently governed public knowledge
collection with its own scope, maintainers, licence and review decisions. There is no
central hub, no required account, no provider and no obligation to join. This is a pilot
guide, not an announcement that any group has joined or endorsed the network.

Anyone can try a small node: an accessibility group, an engineering team, a digital-health
community or one person. A node does not need a private agent workspace, a particular AI
tool or AI at all.

## Minimum viable node

Use the blank template rather than copying this node's knowledge or policies:

```sh
python3 scripts/oln.py export-template --out ../my-community-node
```

Then write down, in the node's own README or charter, the decisions a contributor needs:

| Decision | Example for a limited node |
|---|---|
| Scope | One topic, for example accessibility tests for Drupal forms |
| Maintainer(s) | Named people and how to reach them through public project channels |
| Accepted record types | `resource`, `question`, `experiment`, `lesson`, `practice`; not every type needs to be used |
| Audience | Public only; no team or private records in the public repository |
| Licences | Software AGPL-3.0-only; original content CC-BY-SA-4.0 unless another licence is chosen |
| AI processing | Per-record `ai_processing`; default to `unknown` and make no provider call for `deny` or `unknown` without authorization |
| Review | Source-linked, pending first, a named person approves; listing with `needs_review` is not verification |
| Correction | Public issue or correction proposal; approved records change only through a staged update |
| Federation | Offline public bundles only; no automatic sync and no write access to another node |

An anonymous, synthetic snippet is in
[examples/minimal-community-node/README.md](../examples/minimal-community-node/README.md).
It is illustrative, not a real invitation or an endorsement. Keep the declaration short;
the repository's `config/node.json`, `config/topics.json`, `config/events.json`,
governance file and `VERSION` stay the source of the technical settings.

A person without Git or AI can still propose a source, correction or question through the
node's public issue form or by sending the public fields to a maintainer. The
[capture and reuse protocol](CAPTURE-AND-REUSE.md) and its
[no-file-access template](../examples/public-contribution-template.md) keep private
context out. A maintainer can turn a public proposal into a pending record; the normal
review gate still applies.

## Proposals and standards

Use ordinary records and claim review rather than a second governance system. A proposal
can be a `question` or `lesson` record and its claims:

1. **Question or problem.** State the scope, source and what is unresolved.
2. **Proposal and rationale.** Cite a versioned public source; state what would change,
   for whom and under which assumptions.
3. **Alternative interpretations.** Keep a disagreement, competing practice or counter
   evidence attached to the relevant claim. Do not merge positions into a consensus.
4. **Reviewers and conflicts.** Name the reviewer and any conflict or independence limit.
   Record the review on the claim and the publication decision on the record separately.
5. **Decision and conditions.** Approve, reject or accept with conditions; record the
   conditions and a review date. An approved listing with `needs_review` is not verified
   guidance.
6. **Published revision, supersession or re-evaluation.** Old text and review history stay
   available. A new substantial version is a new record with `supersedes`, or a staged
   update; a source revision or re-evaluation is recorded, not silently overwritten.

For high-impact engineering, clinical, security or compliance guidance, obtain qualified
independent human review before relying on it. The person who directed the AI-generated
draft cannot be the sole independent approver. Evidence review and adopting a policy are
separate decisions.

The fields and statuses are defined by [the record schema](../schemas/record.schema.json),
[the governance rules](../governance/GOVERNANCE.md), [the review model](REVIEW-ON-FLIGHT.md)
and [the claim-review decision](adr/0026-claim-review-and-evidence-revalidation.md). A
copyable outline is [examples/proposal-template.md](../examples/proposal-template.md).

## Exchange public revisions with another node

Federation is a hand-carried directory bundle, not a service or subscription:

```sh
# Node A exports its approved, public records and local annotations
python3 scripts/oln.py --root /path/to/node-a federate-export --out /tmp/node-a-bundle

# Node B sees what would happen first, then imports pending proposals
python3 scripts/oln.py --root /path/to/node-b federate-import /tmp/node-a-bundle --dry-run
python3 scripts/oln.py --root /path/to/node-b federate-import /tmp/node-a-bundle
```

The receiving node gets **pending** records with an `origin` block: peer id, original
record id, content revision, import date, and the origin's review and verification state.
It does not publish them. A local reviewer decides; the origin record is never edited.
Local annotations stay local, peer annotations arrive as separate `readings`, and a
reconciliation can remain open, converged or accepted as a divergence.

A node exports only approved public records. Pending, rejected, team and private records
are never exported. Sources, licence, `ai_processing`, `redistribution`, `learning`,
`relations`, `research_round`, `assisted_by` and supersession links travel with the record
so the receiver can respect permissions and context. A re-exported record keeps its
immediate source as `origin`; this is one hop, not a transitive identity claim.

If a later bundle contains a changed peer revision, the import leaves the local text
unchanged and reports the old and new revision. For an approved local record it stages an
update to its `origin` block recording the available revision; a person still reviews it.
There is no automatic update, no subscription state and no authenticated sender. A hash
detects corruption, not a malicious sender. An unavailable bundle is not a reason to
delete a record or call it approved. Document these limits rather than papering over them.

### Synthetic example

A synthetic accessibility group publishes a scoped practice: "pair an axe scan with a
scripted Tab walk on this page version". A second node tests it in a different browser and
a different page and adds an annotation with its own observation and limitations. The
second node's annotation never edits the first node's record. A digital-health node can
similarly interpret a public specification with its own qualified reviewer; no patient or
client data is involved. These are illustrative synthetic records, not real endorsements.
The offline tests in `tests/test_federation.py` exercise an actual two-node round trip.

## A concise invitation to adapt

Do not send this automatically. It is a draft for a maintainer to adapt and share
selectively, or not.

> Open Learning Network is an early working prototype for sharing source-linked learning
> between people and their own AI tools. We would like to try a small, optional pilot with
> a group that has a bounded topic to curate. Each node keeps its own governance, review
> and licence decisions; nothing is synchronised automatically and no one has to use a
> particular AI provider or any AI at all. A public bundle can be exchanged by hand, with
> incoming records becoming pending proposals for local review. If that sounds useful, we
> can share the starter template and one synthetic example; there is no commitment to
> join or publish.

No invitation, access change, outreach or deployment happens as part of this guide.
