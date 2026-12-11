# Attributed learning

OLN's purpose includes discovering useful practice developed by others, evaluating it, adapting
it to local needs, and contributing the learning back. This page makes that a repeatable practice.
It uses OLN's existing project, practice, evidence, experiment, lesson, question and relationship
records. It does not add a collaboration subsystem.

The first substantial example is the [Research Archive Template](https://github.com/dcgoodwin2112/research-archive-template)
by Dan Goodwin, recorded as [an OLN project](https://mgifford.github.io/oln/records/research-archive-template/)
and linked to the [attributed-learning practice](https://mgifford.github.io/oln/records/attributed-learning/).
The attribution register is [`config/attribution.json`](../config/attribution.json) and the policy
is [`docs/ATTRIBUTION.md`](ATTRIBUTION.md).

## The cycle

```mermaid
flowchart TD
    accTitle: Attributed learning cycle for an external project
    accDescr: An external project is discovered, its useful practices are identified, and OLN compares them with existing capabilities. OLN adapts or reuses only what is needed, with attribution, then evaluates the result. It documents lessons and limitations, shares reviewed findings, and offers improvements upstream before returning to discovery.
    A[Discover an external project] --> B[Identify useful practices]
    B --> C[Compare existing capabilities]
    C --> D[Adapt or reuse with attribution]
    D --> E[Evaluate the results]
    E --> F[Document lessons and limitations]
    F --> G[Share reviewed findings]
    G --> H[Contribute improvements upstream]
    H --> A
```

**Text equivalent.** The cycle has eight steps. (1) Discover an independently maintained project
and record why it matters. (2) Identify the specific practices worth understanding, with the file
or document and revision. (3) Compare them with what OLN already does, and record what OLN should
**not** rebuild. (4) Adapt or reuse only what is needed, with attribution and a licence check.
(5) Evaluate the adaptation against a baseline; a change without a measurement is a proposal, not
a result. (6) Document the lessons, limits and what was deliberately left out. (7) Share the
reviewed findings, including disagreement. (8) Offer improvements upstream, then return to
discovery. The loop is reciprocal: OLN is not only a consumer.

## How to run it with existing records

| Step | Record or artifact |
|---|---|
| Discover | A `project` record with the project URL, a `repository` source role and a short summary. |
| Identify practices | Claims on the project record, each with a source, a revision and a `position`. |
| Compare | A report under `docs/analysis/` with a capability table; no records duplicated. |
| Adapt or reuse | An `idea`, `methodology-adapted`, `code-adapted`, `code-reused` or `independent` entry in `config/attribution.json`, and the code or doc it names. |
| Evaluate | An `experiment` record with hypothesis, method, expected, observed, result and limitations, plus a before/after report. |
| Lessons and limits | A `lesson` record with `outcome` (`worked`, `failed`, `mixed`, `unknown`) and the limitations stated. |
| Share | Approved records, the site pages and a reviewed report; the MCP bundle makes the relationship discoverable. |
| Contribute upstream | A `reciprocal` entry in the attribution register and a written proposal. Open it only with the upstream maintainer's agreement. |

Relationships carry the shape of the collaboration. A `proposed` relation says OLN thinks two
things belong together; it is not a finding, a partnership or an endorsement. A `documented`
relation names the claim and supporting evidence that says so.

## The first example: Research Archive Template

| Research Archive | Open Learning Network |
|---|---|
| Sustained research on one archive | Federated collective learning across nodes |
| Source capture and saved copies | Knowledge discovery from public sources |
| Point and fact verification | Claim-level evidence exchange |
| Research rounds | Community collaboration and open questions |
| Reproducible synthesis | Shared practices and lessons |

What OLN took: the revalidation comparison, the report-checking approach, the known-answer
evaluation shape, the blind second-reader practice and the research-round shape. What OLN did
**not** take: the JSONL archive schema, the facts sheet, the per-source saved-copy store, the
static site generator or the MCP server implementation. OLN already had claims, evidence,
verification separation, claim permalinks, federation, a research bundle and local/remote MCP
parity. Rebuilding those would have been duplication, not learning.

The projects remain independently maintained. The comparison does not imply that Dan Goodwin or
CivicActions endorses OLN, and it does not imply a partnership that has not been agreed.

## Second example: MCP Dojo

MCP Dojo is the second substantial example, and a different kind of relationship. It is an
independent instrument for observing MCP interactions, not a research archive. OLN learned from
its general architecture — actor separation, the log as the rendering source, visible context,
descriptions as experimental variables and error channels — and added a connection profile,
interoperability checks and an evaluation model.

The licence boundary is part of the lesson: MCP Dojo had no declared licence at the reviewed
revision, so OLN used only documented interfaces and general concepts and copied no code. The
attribution register records `idea` and `reciprocal` entries, not `code-*` entries. See
[`docs/MCP-DOJO.md`](MCP-DOJO.md) and [`docs/MCP-EVALUATION.md`](MCP-EVALUATION.md).

This example also shows a limit of the cycle: the agent-behaviour experiment could not be
executed because the hosted instrument is replay-only and the live mode needs a model key and a
per-profile prompt. The cycle records the blocker rather than treating a planned experiment as a
completed one.

## Guardrails

- **Attribute first, then adapt.** An undocumented adaptation is a maintenance debt and a
  licensing risk.
- **Check the licence at the revision.** MIT, Apache-2.0, GPL and "public on GitHub" are not the
  same. A licence can change; pin the revision and record the date checked.
- **Do not merge the projects.** A shared method is not a shared schema. An adapter is preferable
  to coupling.
- **Do not translate a verification status** without showing that the meanings are compatible.
  Preserve the original words and review in OLN.
- **Measure before and after.** An improvement that is only described is not evidence.
- **Keep private material out.** A public project can still have private notes, client material or
  personal data. The public boundary is reviewed, not assumed.
- **A model may draft the comparison, not approve it.** Disclose assistance; a person reviews the
  attribution and the publication decision.
- **Reciprocity is real.** Identify what OLN can give back before asking for more. Do not open,
  comment on or submit anything upstream without the maintainer's explicit approval.

## Limits

The practice is a guideline, not a certification. It cannot prove that an adaptation is good, that
a comparison is complete or that an upstream maintainer welcomes the contribution. The records and
the attribution register make the reasoning visible so a reader can disagree.
