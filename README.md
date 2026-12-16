# Learning together in an age of AI

People increasingly work alongside artificial intelligence. Different people use different AI models, tools, instructions and working environments. Others choose not to use AI at all.

We should still be able to learn together.

Open Learning Network (OLN) connects people, communities and their AI tools through shared knowledge, reusable skills, evidence and experience. It supports collaboration without requiring everyone to adopt the same technology.

When someone discovers a better way to solve a problem, that learning should be available to other people and, where appropriate, to their AI tools. When an AI-assisted investigation produces useful evidence or reveals a limitation in existing guidance, that experience should be available for human review and wider learning.

## Human and AI collaboration

```mermaid
flowchart TD
    accTitle: People and their AI tools sharing learning through OLN
    accDescr: Jane in Community A and Bob in Community B each work with their own AI. Jane and Bob exchange reviewed contributions with OLN, and their AI tools exchange authorized knowledge and skills with it. Alex takes part without AI and exchanges knowledge and experience with OLN. OLN holds the shared knowledge, skills, evidence and lessons.
    subgraph A[Community A]
        J[Jane] <--> JA[Jane's AI]
    end
    subgraph B[Community B]
        BOB[Bob] <--> BA[Bob's AI]
    end
    J <-->|Reviewed contributions| OLN
    JA <-->|Authorized knowledge and skills| OLN
    BOB <-->|Reviewed contributions| OLN
    BA <-->|Authorized knowledge and skills| OLN
    OLN[Shared learning through OLN<br/>Knowledge, skills, evidence and lessons]
    ALEX[Alex - participates without AI] <-->|Knowledge and experience| OLN
```

Jane and Bob work with their respective AI tools. Alex participates without AI. All three can contribute to and benefit from shared learning. Each community retains its own governance, permissions and review processes. The diagram describes the intended collaboration model, not a requirement for direct autonomous communication between AI agents or a central OLN service.

OLN aims to support:

- People sharing knowledge with other people.
- People improving the guidance used by their own AI tools.
- Communities developing shared AI skills and practices.
- Different AI systems benefiting from reviewed community knowledge.
- People comparing the results of different AI-assisted approaches.
- People participating fully without using AI themselves.

AI should expand opportunities for collaboration rather than create new barriers between communities.

## Shared knowledge and reusable AI skills

AI tools are more useful when they have access to relevant, accurate and context-specific guidance.

Increasingly, that guidance is being published as reusable AI skills: portable instructions that help AI agents perform particular tasks, follow established practices and avoid known mistakes.

An accessibility skill might help an AI agent implement accessible forms, identify keyboard interaction problems, follow design system patterns, conduct appropriate tests, recognize when professional or lived-experience evaluation is needed, and avoid unsupported accessibility claims.

Different communities develop these skills independently. They may agree on fundamental principles while offering different implementation advice, testing procedures or interpretations.

OLN aims to help communities discover, compare, evaluate and improve these skills together. Rather than requiring one centrally maintained collection, OLN encourages independent ownership and selective sharing.

A community should be able to discover a useful skill, understand its origins, evaluate its evidence, adapt it to local needs and contribute improvements back to its maintainers. Skills should remain connected to the knowledge and evidence that informed them.

## From experience to better guidance

Jane works with her AI agent to improve the accessibility of a website. They discover that an existing recommendation does not account for a particular browser or assistive technology combination. Jane investigates the problem, documents the observations and shares the results after review.

Bob and his AI reproduce the experiment in a different environment. Alex, who does not use AI, contributes professional expertise or lived-experience observations. Their findings may confirm, qualify or challenge Jane's original interpretation.

The communities preserve these differences, examine the evidence and propose improvements to the original guidance. An existing AI skill can then be refined so that other developers and their AI tools benefit from collective learning.

This is an illustrative scenario, not a report of an actual experiment or participant evaluation.

## The learning cycle

```mermaid
flowchart TD
    accTitle: The OLN learning cycle
    accDescr: A repeating cycle of seven steps. Discover knowledge, compare guidance and skills, apply guidance with or without AI, capture successes, failures and limitations, investigate and validate evidence, improve knowledge and skills, then share selectively and contribute upstream, which leads back to discovery.
    D[Discover knowledge] --> C[Compare guidance and skills]
    C --> W[Apply guidance with or without AI]
    W --> E[Capture successes, failures and limitations]
    E --> V[Investigate and validate evidence]
    V --> I[Improve knowledge and skills]
    I --> S[Share selectively and contribute upstream]
    S --> D
```

A useful AI skill should evolve through experience, investigation, professional expertise and community review, not simply through AI-generated instructions.

## Learning across different AI systems

Communities should not need to standardize on a single AI provider or model to collaborate. Different models have different strengths, limitations, costs and environmental impacts. Organizations also have different privacy, security and governance requirements.

OLN aims to support portable knowledge and skills across locally hosted models, commercial services, open source tools, browser-based systems, development environments and human workflows that do not involve AI.

Where guidance behaves differently across models or tools, those differences are themselves useful knowledge. Communities should document what worked, what failed, under which conditions and what evidence supports their conclusions.

## Human governance remains essential

AI can assist with discovery, classification, comparison, experimentation and reflection. It cannot replace community responsibility.

People remain responsible for determining what knowledge is trustworthy, reviewing proposed guidance, interpreting evidence, recognizing uncertainty, establishing ethical boundaries, deciding what may be shared, incorporating professional expertise and lived experience, and approving changes to community practices.

AI-generated suggestions should remain distinguishable from verified findings and human decisions. No participant should be disadvantaged because they choose not to use AI.

## Building on existing communities

OLN does not aim to replace existing knowledge repositories, AI skills collections or open source projects. It aims to connect them and help their communities learn from one another.

Examples that inform this work include:

- [ACCESSIBILITY.md](https://github.com/mgifford/ACCESSIBILITY.md)
- [Accessibility Skills](https://github.com/mgifford/accessibility-skills)
- [Mike Mai's Agent Skills](https://github.com/mikemai2awesome/agent-skills)
- [Zivtech Accessibility Skills](https://github.com/zivtech/accessibility-skills)
- [CivicActions AI Runbook](https://github.com/CivicActions/ai-runbook-jh)
- [Agent Skills open specification](https://agentskills.io/)
- [Open Source Accessibility Framework](https://github.com/open-source-accessibility/Open-Source-Accessibility-Framework)
- [Dan Goodwin's Research Archive Template](https://github.com/dcgoodwin2112/research-archive-template) — see the [OLN project record](https://mgifford.github.io/oln/records/research-archive-template/)
- [Dan Goodwin's MCP Dojo](https://github.com/dcgoodwin2112/mcp-dojo) — see the [OLN project record](https://mgifford.github.io/oln/records/mcp-dojo/)

These projects represent different approaches to developing and sharing guidance for AI-assisted work. OLN seeks to make their relationships, complementary strengths, differences and supporting evidence easier to discover.

The Research Archive Template is the first substantial example of [attributed learning](docs/ATTRIBUTED-LEARNING.md): OLN compared capabilities, adapted a few practices with a pinned revision and an [attribution register](config/attribution.json), measured the result, and recorded what it deliberately did not adopt. The projects remain independently maintained; the record does not imply a partnership or an endorsement.

MCP Dojo is an independent instrument for inspecting and replaying MCP interactions. OLN can connect to it through a documented profile, but does not depend on it. At the reviewed revision MCP Dojo had no declared licence, so OLN has not copied its code, schema or components; see [docs/MCP-DOJO.md](docs/MCP-DOJO.md).

Where improvements are identified, contributing them to the original projects is preferable to creating unnecessary competing copies.

## External knowledge collections

OLN can connect to a knowledge collection that someone else maintains without copying it. The
collection has a canonical publisher, a discovery mechanism, reuse and access status, freshness
and known limits. OLN links to the publisher's entries, records limited metadata, associates its
own reviewed records with the collection and can filter retrieval by it. GDHF's Knowledge Hub is
the first substantial example; the mechanism is domain-independent. The integration guide is
[docs/EXTERNAL-COLLECTIONS.md](docs/EXTERNAL-COLLECTIONS.md), and the verified GDHF observations
are in [docs/audit/2026-12-16-external-knowledge-collections-audit.md](docs/audit/2026-12-16-external-knowledge-collections-audit.md).

## Skills as a first-class capability

| Capability | Intended purpose |
|---|---|
| Skill discovery | Find existing guidance before developing new skills |
| Skill provenance | Understand where instructions originated |
| Skill comparison | Identify agreement, differences and increased specificity |
| Skill monitoring | Detect changes in independently maintained skills |
| Skill evaluation | Understand how guidance performs in practice |
| Model-specific observations | Record differences between AI systems |
| Skill adaptation | Accommodate local requirements |
| Skill federation | Share approved guidance across communities |
| Upstream contributions | Improve existing skills rather than duplicate them |
| Human-readable guidance | Ensure knowledge remains useful without AI |
| Rendered guidance | Read what a skill record claims, at which upstream revision, without installing anything (`/skills/`) |

## Relationship with .ai

OLN and .ai are complementary initiatives.

| | .ai | OLN |
|---|---|---|
| Primary purpose | Help AI work effectively within a particular context | Help communities learn together |
| Instructions | Local and organizational agent guidance | Discoverable, reviewed knowledge and skills |
| Experiential learning | Capture observations from ongoing work | Organize, investigate and selectively share observations |
| Governance | How AI operates in a particular environment | How communities develop and exchange knowledge |
| Participants | Primarily AI-assisted workers | Everyone, including people who do not use AI |

Neither project should require the other to function.

## Current implementation and direction

The [personal OLN implementation](https://github.com/mgifford/oln) provides structured knowledge records, source monitoring, reviewed publication, a file-based federation prototype and read-only access for AI agents. More extensive skill discovery, comparison, evaluation and federation remain areas for development. The collaboration model described here is an architectural objective, not a claim that every workflow is implemented.

**Independent communities. Shared learning. Better guidance for humans and AI alike.**

## Use with an AI tool

An agent that can read the web needs nothing installed. The published site has plain files to fetch:

- [API and AI access](https://mgifford.github.io/oln/api/): endpoint, tools, citation and alternatives
- [`llms.txt`](https://mgifford.github.io/oln/llms.txt): a short map for clients that read it
- [`records/index.json`](https://mgifford.github.io/oln/records/index.json): every approved record with a stable page, summary and JSON/Markdown links
- [`resources.json`](https://mgifford.github.io/oln/resources.json): approved public records
- [`server.json`](https://mgifford.github.io/oln/server.json): the MCP Registry-shaped service manifest
- [`discovery.json`](https://mgifford.github.io/oln/discovery.json): an OLN-specific manifest, not a standard
- [`sources.json`](https://mgifford.github.io/oln/sources.json): the source catalogue
- [`collections.json`](https://mgifford.github.io/oln/collections.json): external knowledge collections, freshness, limits and associated records, with [`/collections/`](https://mgifford.github.io/oln/collections/) for people
- [`graph/manifest.json`](https://mgifford.github.io/oln/graph/manifest.json): the knowledge graph files, with a description of each relationship (edge) type
- [`skills/index.json`](https://mgifford.github.io/oln/skills/index.json): reviewed notes about externally maintained skills, with the upstream revision each was read at. Nothing there is installable

A tool that runs on your own computer can also use the read-only MCP server. It needs a clone of this repository and Python 3.9 or later, has no dependencies, and cannot write:

```sh
git clone https://github.com/mgifford/oln.git
cd oln
python3 scripts/oln_mcp.py --root .
```

To connect a client such as a desktop AI app or a code editor, give it the script and the clone as absolute paths.

Fabric users can try a reviewed guidance sheet as a pattern without any integration;
[docs/FABRIC.md](docs/FABRIC.md) has the steps and says what is not tested.

Without a clone, a client that supports Streamable HTTP can use the same tools remotely, with no install or account: `https://oln-mcp.mike-gifford.workers.dev/mcp`. It reads the published site, so it sees only approved public records.

The remote server's own documentation is [workers/mcp/README.md](workers/mcp/README.md). [docs/MCP.md](docs/MCP.md) has the configuration JSON and the list of tools. [docs/DISCOVERABILITY.md](docs/DISCOVERABILITY.md) records the audit, the discovery artifacts, the crawler decision and the limits; [docs/LESSONS-DISCOVERABILITY.md](docs/LESSONS-DISCOVERABILITY.md) records what worked and what did not. Read [AGENTS.md](AGENTS.md) before proposing a change; nothing is published by a tool call.
