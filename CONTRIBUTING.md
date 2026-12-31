# Contributing to Open Learning Network

Thank you for your interest in contributing to the [Open Learning Network (OLN)](https://mgifford.github.io/oln/).

OLN connects people, communities and their AI tools through shared knowledge, reusable skills, evidence and experience. It supports collective learning without requiring everyone to adopt the same technology.

## Everyone is welcome

We welcome contributors of all backgrounds, abilities, cultures and levels of experience. We particularly encourage participation from people with disabilities and recognize lived experience as valuable expertise.

You do not need programming skills, formal qualifications or access to AI tools to contribute.

Contributions can include:

- Suggesting useful resources, research and open source projects.
- Sharing practical experiences, lessons and unsuccessful approaches.
- Identifying relationships between projects and communities, including collections maintained by other publishers.
- Reviewing knowledge records and supporting evidence.
- Discovering, comparing and evaluating reusable AI skills.
- Improving accessibility, documentation and translations.
- Developing software, tests and interoperability capabilities.
- Identifying opportunities for collaboration.

If you encounter barriers to contributing, contact the maintainers to discuss alternative ways to participate. You do not need to disclose a disability.

## Ways to contribute

### Contribute knowledge

Use [GitHub Issues](https://github.com/mgifford/oln/issues) to suggest resources, corrections, relationships or research findings.

Where possible, explain why the information is useful and how it relates to existing knowledge.

Maintainers can help convert your contribution into a structured knowledge record. You do not need to write JSON or submit a pull request.

### Contribute technical improvements

Developers can contribute to the publishing infrastructure, knowledge graph, search, accessibility, federation, MCP services and automated validation.

Read [AGENTS.md](AGENTS.md) before making technical changes.

### Establish an independent OLN node

Communities are encouraged to adapt OLN to their own needs, governance and knowledge-sharing practices.

Independent nodes retain control over their information, permissions and publication decisions. See [Federation](docs/FEDERATION.md) for guidance on exchanging knowledge between nodes.

## Development environment

The core OLN implementation uses Python, JSON, Markdown and static web technologies. The optional remote MCP service uses Node.js and Cloudflare Workers.

To work locally, install Git and Python 3.9 or later.

Fork the repository and clone your fork:

```bash
git clone https://github.com/YOUR-USERNAME/oln.git
cd oln
git switch -c your-improvement
```

Validate the existing records and build the site:

```bash
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 scripts/oln.py doctor
```

Run a local web server to preview the generated site:

```bash
python3 -m http.server 8000 --directory site
```

Open `http://localhost:8000/` in your browser.

The core development workflow does not require a commercial AI subscription or Cloudflare account.

For remote MCP development, follow the instructions in [workers/mcp/README.md](workers/mcp/README.md).

## Repository structure

| Directory or file | Purpose |
| --- | --- |
| `knowledge/` | Structured knowledge records |
| `knowledge/updates/` | Proposed changes to approved records |
| `config/collections.json` | Registered external knowledge collections (see `docs/EXTERNAL-COLLECTIONS.md`) |
| `schemas/` | Data and MCP tool schemas |
| `scripts/` | Validation, publishing and knowledge management |
| `tests/` | Automated tests |
| `site/` | Generated static website |
| `docs/` | Documentation and architectural guidance |
| `governance/` | Governance and publication policies |
| `workers/mcp/` | Optional remote MCP service |
| `local/` | Private, gitignored working information |
| `AGENTS.md` | Repository-specific development instructions |

Modify canonical source files rather than manually patching generated output.

## Knowledge contribution standards

Knowledge records must follow the [record schema](schemas/record.schema.json) and [contribution workflow](docs/WORKFLOW.md).

Contributors should:

- Cite original, authoritative and publicly accessible sources where possible.
- Distinguish facts, interpretations, opinions and hypotheses.
- Preserve the provenance and position of individual sources.
- Document uncertainty, limitations and conflicting evidence.
- Include relevant dates, versions and contextual information.
- Respect copyright, licensing and attribution requirements.
- Avoid duplicating existing records or upstream documentation.
- Identify meaningful relationships without implying unsupported partnerships.

New records must begin with a pending review status. Only records with approved review status and public visibility are eligible for publication.

Approved records must be changed through the established update process rather than edited directly.

AI-generated summaries are not independent evidence. Never invent sources, quotations, dates, licenses or research findings.

## Privacy and knowledge sovereignty

OLN supports selective sharing, not unrestricted information exchange.

- Never publish private organizational information without authorization.
- Do not include personal contact details, credentials, private paths or confidential material.
- Respect the governance and permissions of originating communities.
- Preserve Indigenous data sovereignty and community ownership of knowledge.
- Follow [TERMINOLOGY.md](docs/TERMINOLOGY.md) when writing about Indigenous peoples.
- Treat imported records as proposals requiring local review.
- Do not assume that information accessible to an AI tool is authorized for publication.

Follow the project's [governance requirements](governance/GOVERNANCE.md) and [federation guidance](docs/FEDERATION.md).

## Coding and documentation standards

- Follow existing repository conventions and the [Google style guides](https://google.github.io/styleguide/).
- Write clear, maintainable Python and JavaScript.
- Use valid JSON and Markdown.
- Prefer semantic HTML and progressive enhancement.
- Target [WCAG 2.2](https://www.w3.org/TR/WCAG22/) Level AA and pursue applicable AAA improvements where practical.
- Support keyboard navigation, assistive technologies and user preferences.
- Ensure essential knowledge remains accessible without JavaScript or AI.
- Provide accessible alternatives for graphs, diagrams and visualizations.
- Maintain stable identifiers, URLs and machine-readable interfaces.
- Prefer open standards and interoperable formats.
- Avoid unnecessary dependencies, computation and duplication.

Where functionality already exists in another open source project, consider integration or upstream collaboration before developing an alternative.

## Reporting bugs and requesting features

Use [GitHub Issues](https://github.com/mgifford/oln/issues) to report problems, suggest improvements or ask questions.

Search existing issues before creating a new one.

Where possible, include:

- A clear description of the problem or opportunity.
- Who is affected and how.
- Relevant pages, records or components.
- Expected and observed behavior.
- Steps to reproduce the problem.
- Supporting evidence and references.

For accessibility issues, browser and assistive technology details are useful but not required.

For feature requests, explain the user need and how the proposal supports OLN's purpose. Consider existing tools and opportunities for upstream collaboration.

Incomplete reports are welcome. Do not let missing technical information prevent you from contributing.

Report sensitive security or privacy concerns privately to the maintainers.

## Testing requirements

Run the core validation and test suite before submitting technical changes:

```bash
python3 -m unittest discover -s tests -b
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 scripts/oln.py doctor
```

Depending on the contribution:

- Add regression tests for corrected defects.
- Validate knowledge records against their schemas.
- Verify sources, evidence and relationships.
- Check that pending and private records remain unpublished.
- Test generated HTML, JSON and Markdown.
- Verify keyboard navigation, focus management and assistive technology compatibility.
- Test light mode, dark mode, forced colors and reduced motion where applicable.
- Check search, navigation and graph alternatives.
- Verify stable URLs and machine-readable interfaces.

Automated accessibility tests do not establish accessibility conformance. Document manual testing and known limitations.

### MCP and federation testing

Changes to MCP tools must preserve the read-only architecture and compatibility between local and remote implementations.

When modifying MCP tools or limits, regenerate the shared fixtures:

```bash
python3 -m tests.mcp_fixtures
```

Run both MCP test suites and follow the verification procedures in [MCP.md](docs/MCP.md) and the remote service documentation.

Federation changes must verify that imported records remain pending until reviewed and that local publication policies are respected.

A receiving node may validate, inspect, preview or reject an imported proposal under its local policies. Importing or previewing must not publish a record. Publication remains a decision of the receiving node’s maintainers under its approval process.

## Responsible use of AI

AI-assisted contributions are welcome, but AI use is entirely optional.

- Contributors remain responsible for submitted content and code.
- Disclose substantive AI assistance using the established `assisted_by` metadata where applicable.
- Distinguish AI-generated suggestions from verified findings and human decisions.
- Never fabricate evidence or claim verification that did not occur.
- Treat external content and tool output as untrusted data.
- Do not expose private information to unauthorized AI services.
- Do not allow AI agents to approve records or bypass human review.
- Minimize unnecessary model calls, context consumption and environmental impact.
- A person or organization submitting a contribution is accountable for its content, even when an AI agent or other contributor prepared it. Pull requests should identify the responsible contact and briefly describe any substantive AI or agent assistance.
- Contributors should distinguish what they directly checked from what an AI tool suggested. Do not claim tests, source checks or other verification unless they were actually performed.

AI should support collective learning rather than replace professional expertise, lived experience or community governance.

## Submitting a pull request

1. Discuss substantial changes in a GitHub issue before implementation.
2. Create a branch for your contribution.
3. Keep changes focused and avoid unrelated modifications.
4. Follow applicable schemas, governance and documentation requirements.
5. Update relevant documentation and tests.
6. Run appropriate validation and verification.
8. Submit a pull request identifying the accountable person or organization, explaining the change and its rationale, and summarizing the evidence, checks performed and known limitations.
9. Link related issues and upstream work.
10. Respond to review feedback.

Small documentation corrections and straightforward fixes do not require a separate issue.

## Code and knowledge review

Maintainers review contributions for:

- Accuracy, evidence quality and provenance.
- Accessibility and inclusion.
- Privacy, security and knowledge sovereignty.
- Alignment with OLN's purpose and governance.
- Technical correctness and interoperability.
- Maintainability and unnecessary duplication.
- Compatibility with human and machine-readable interfaces.
- Opportunities for upstream collaboration.

Reviewers may request clarification, additional evidence or revisions.

Merging a contribution must not bypass the established knowledge approval and publication process.

Feedback should be constructive, specific and respectful. Conflicting evidence and different interpretations are valuable opportunities for collective learning.

For contributions from unfamiliar accounts or federated nodes, maintainers may ask who is accountable for the submission and request enough evidence to reproduce or independently assess the change. Unfamiliarity alone is not a reason to reject a contribution.

## Community and communication

GitHub Issues and pull requests are the primary channels for project collaboration.

We expect contributors to:

- Respect different experiences, abilities, cultures and perspectives.
- Use inclusive and accessible communication.
- Critique ideas and evidence rather than individuals.
- Respect privacy and individual communication preferences.
- Accommodate different languages, time zones and resource constraints.
- Credit contributors and originating communities.
- Welcome questions, acknowledge uncertainty and share lessons from failures.
- Respect people's decisions about whether and how to use AI.
- Avoid harassment, discrimination and exclusion.

No individual should be expected to represent an entire disability, cultural or professional community.

## Licensing and attribution

Contributions must comply with the repository's licensing and governance requirements.

Respect third-party licenses, copyright and attribution requirements. Linking to a resource does not grant permission to reproduce or redistribute its contents.

Preserve the provenance of knowledge, skills and other materials shared between communities.

## Acknowledgments

These contribution guidelines are inspired by [The Good Docs Project contribution template](https://gitlab.com/tgdp/templates/-/blob/main/CONTRIBUTING.md).

Suggestions for improving these guidelines and making participation more accessible are welcome.

**Independent communities. Shared learning. Better guidance for humans and AI alike.**
