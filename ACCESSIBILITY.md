# Accessibility

## Our commitment

The Open Learning Network (OLN) is committed to making knowledge, learning and collaboration accessible to everyone, regardless of disability, technical expertise, language, economic circumstances or choice of technology.

People with disabilities are valuable contributors, researchers, reviewers and users. Lived experience is an important source of knowledge and evidence.

Accessibility is a shared responsibility and a fundamental design requirement, not an optional enhancement or a task delegated exclusively to accessibility specialists or AI.

## Accessibility standards

OLN targets:

- [WCAG 2.2 Level AA](https://www.w3.org/TR/WCAG22/) as the minimum accessibility standard for web content and interfaces.
- WCAG 2.2 Level AAA wherever practical, particularly where improvements do not compromise functionality or usability.
- [ATAG 2.0](https://www.w3.org/TR/ATAG20/) principles for tools and workflows that support content creation.
- [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) for interactive components where native HTML is insufficient.
- [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) where accessibility, performance and sustainability reinforce one another.

These are development and evaluation targets, not claims of verified conformance.

## Scope

Accessibility requirements apply to:

- The [OLN website](https://mgifford.github.io/oln/).
- Navigation, search, filtering and knowledge discovery.
- Knowledge records, summaries and citations.
- Documentation and contribution workflows.
- Knowledge graphs, diagrams and data visualizations.
- Skill discovery, comparison and evaluation.
- AI-assisted interfaces and generated content.
- API and MCP documentation.
- Federated knowledge exchange and publishing templates.

Accessibility should be preserved when communities fork, adapt or extend OLN.

## Human participation without AI

Nobody should be required to use AI to participate in OLN.

- Provide human-readable alternatives to machine-oriented interfaces.
- Maintain conventional navigation and search without requiring an AI service.
- Publish knowledge in accessible HTML and reusable Markdown wherever practical.
- Ensure essential information remains available without JavaScript.
- Avoid requiring commercial AI subscriptions, specialized hardware or proprietary software.
- Provide straightforward ways to contribute corrections, observations and evidence.
- Do not disadvantage contributors who choose not to use AI.

Machine-readable content should complement, not replace, accessible human-readable content.

## Development requirements

### Semantic structure and navigation

- Prefer native HTML elements over custom components and unnecessary ARIA.
- Use meaningful headings, landmarks, lists and page titles.
- Provide descriptive links and accessible names for controls.
- Include skip links and consistent navigation.
- Ensure all interactive functionality is keyboard accessible.
- Maintain logical focus order and clearly visible, unobscured focus indicators.
- Avoid keyboard traps and unnecessary custom keyboard interactions.

### Personalization and visual accessibility

Respect browser and operating system preferences, including:

- `prefers-color-scheme`
- `prefers-contrast`
- `prefers-reduced-motion`
- `forced-colors`

Support accessible light and dark themes. Where a theme selector is provided, allow users to follow their system preference.

Ensure that:

- Text and interface components meet applicable contrast requirements.
- Information is not communicated through color alone.
- Content supports text resizing, zoom, reflow and customized text spacing.
- Controls have sufficient target sizes, aiming for 44 by 44 CSS pixels where practical.
- Animations are limited and never essential to understanding content.
- User preferences are not unnecessarily overridden.

See the [light and dark mode accessibility guidance](https://mgifford.github.io/ACCESSIBILITY.md/examples/LIGHT_DARK_MODE_ACCESSIBILITY_BEST_PRACTICES.html).

### Search and knowledge discovery

- Provide accessible labels and instructions for search and filtering.
- Communicate dynamic result counts and status changes to assistive technologies without excessive announcements.
- Preserve predictable keyboard navigation and focus.
- Provide clear empty states and error messages.
- Allow users to discover knowledge without interacting with visual graphs or AI assistants.
- Distinguish search relevance from evidence quality or verification status.

### Graphs, diagrams and visualizations

Knowledge graphs and visualizations must not be the only way to access information.

- Provide equivalent structured lists, tables or textual descriptions.
- Make relationships understandable without relying on color, position or shape alone.
- Provide accessible names and descriptions for meaningful SVGs.
- Hide purely decorative graphics from assistive technologies.
- Include accessible descriptions for Mermaid diagrams.
- Support keyboard interaction where visualizations are interactive.
- Ensure visualizations remain understandable in light, dark and forced-colors modes.

## Accessible content and knowledge records

Contributors should:

- Use clear language appropriate to the intended audience.
- Explain unfamiliar terminology and abbreviations.
- Use descriptive headings and link text.
- Provide meaningful text alternatives for informative images.
- Identify the language of content where supported.
- Preserve citations, provenance, uncertainty and source limitations.
- Prefer accessible source formats where equivalent alternatives exist.
- Identify known accessibility barriers in external resources when relevant.

Do not exclude valuable knowledge solely because its original source is inaccessible. Where possible, provide an accessible summary or alternative without misrepresenting the source.

## Accessible authoring and contribution

Apply ATAG principles to OLN's contribution and publishing workflows.

- Make authoring and review interfaces accessible to contributors with disabilities.
- Encourage accessible content creation through templates, examples and validation.
- Preserve accessibility information during import, transformation, export and federation.
- Provide actionable feedback when accessibility problems are detected.
- Avoid silently discarding text alternatives, language information or semantic structure.
- Provide alternatives when third-party contribution platforms create accessibility barriers.

Contributors are not required to disclose a disability or demonstrate formal accessibility expertise.

## AI-assisted development

AI agents working on OLN must read and follow this file and [AGENTS.md](AGENTS.md).

AI agents and human contributors must:

- Consider accessibility before implementation.
- Prefer established, accessible implementation patterns.
- Identify relevant WCAG requirements and opportunities to exceed AA.
- Use deterministic testing tools where available.
- Identify requirements that need manual evaluation.
- Report what was tested, what failed and what remains untested.
- Distinguish AI-generated observations from verified findings.
- Preserve human responsibility for review, approval and publication.

Use existing guidance and reusable skills rather than duplicating them:

- [ACCESSIBILITY.md](https://github.com/mgifford/ACCESSIBILITY.md)
- [Accessibility Skills](https://github.com/mgifford/accessibility-skills)
- [Open Scans](https://github.com/mgifford/open-scans)

Evaluate external guidance before applying it. Report conflicting instructions, unsupported claims and model-specific limitations.

AI must not:

- Claim WCAG conformance based solely on automated testing.
- Fabricate accessibility test results or assistive technology observations.
- Claim that manual testing occurred when it did not.
- Suppress accessibility failures to pass a test.
- Treat the presence of this file as evidence of accessibility.
- Replace human approval with automated approval.

An accessibility instruction is not a substitute for implementation, testing or accountability.

## Testing and verification

Accessibility testing should combine automated checks, manual evaluation and, where possible, evaluation involving people with disabilities.

### Automated testing

Use established tools such as axe-core, Playwright and Open Scans where appropriate.

Test generated HTML, not only source templates or Markdown. Include representative pages, shared components and interactive states.

Add regression tests for reproducible accessibility defects.

Run the existing OLN validation and build commands:

```sh
python3 -m unittest discover -s tests -b
python3 scripts/oln.py validate
python3 scripts/oln.py build
python3 scripts/oln.py doctor
```

These commands validate aspects of OLN's implementation and knowledge records. Passing them does not establish accessibility conformance.

### Manual testing

For relevant changes, evaluate:

- Keyboard-only navigation and interaction.
- Focus order, visibility and restoration.
- Screen reader navigation and announcements.
- Text resizing to 200% and reflow at 320 CSS pixels.
- Customized text spacing.
- Light and dark themes.
- Forced colors and increased contrast preferences.
- Reduced motion preferences.
- Search, filtering, errors and empty states.
- Alternatives to diagrams and visualizations.
- Essential functionality without JavaScript.

Test across representative browser and assistive technology combinations. Record the environments actually tested.

### Evidence and limitations

Accessibility findings should identify:

- The page, component or workflow evaluated.
- The relevant WCAG success criterion or usability concern.
- The testing method and environment.
- Observed and expected behavior.
- Supporting evidence.
- Known limitations and untested conditions.

Where AI was involved, record the model, relevant guidance and its role in the evaluation.

Automated, AI-assisted and human evaluations should remain distinguishable.

## Pull request accessibility checklist

For changes affecting content, interfaces or generated output:

- [ ] Relevant accessibility requirements were considered before implementation.
- [ ] Semantic HTML and accessible interaction patterns are used.
- [ ] Relevant automated accessibility checks were performed.
- [ ] Appropriate manual testing was performed or outstanding testing was documented.
- [ ] Relevant user preferences and display modes were considered.
- [ ] No known accessibility regressions were introduced.
- [ ] Opportunities to exceed WCAG AA were considered.
- [ ] Testing evidence and limitations are documented.
- [ ] AI-assisted contributions have been reviewed by a responsible person.

Do not mark a requirement as completed without supporting evidence.

New accessibility regressions should block merging unless an explicit, documented exception is approved by a human maintainer. Exceptions must identify the user impact, rationale, tracking issue and remediation plan.

## Continuous improvement and shared learning

Accessibility problems should contribute to collective learning.

When a defect or limitation is identified:

1. Document the problem and its impact.
2. Correct the underlying implementation where possible.
3. Add a regression test when the problem is reproducible.
4. Determine whether the issue reflects a broader implementation pattern.
5. Investigate whether existing guidance or AI skills contributed to the problem.
6. Share verified findings through OLN's review-gated knowledge workflow.
7. Contribute improvements to upstream projects where appropriate.

Do not simply add another instruction to `ACCESSIBILITY.md` when a stronger implementation pattern, automated test, shared component or upstream correction would prevent recurrence.

Track recurring defects and evaluate whether changes to guidance actually improve accessibility outcomes across different tools, models and environments.

## Federation and interoperability

Accessibility knowledge should remain portable across independently maintained OLN nodes.

- Preserve accessibility evidence, provenance and limitations during exchange.
- Do not convert unverified observations into verified findings.
- Do not assume that accessibility results from one implementation apply to another.
- Preserve human-readable alternatives to machine-readable records.
- Encourage communities to share successful accessibility patterns and documented failures.
- Respect local governance, privacy and consent requirements.

## Reporting accessibility barriers

Report accessibility issues through the [OLN GitHub issue queue](https://github.com/mgifford/oln/issues).

Where possible, include:

- The affected page or functionality.
- A description of the barrier.
- Steps to reproduce it.
- Expected and actual behavior.
- Browser, operating system or assistive technology information, if relevant.

Technical details and WCAG references are helpful but not required.

If GitHub itself presents a barrier, contact [Mike Gifford](https://ox.ca/) through an alternative communication channel.

Accessibility feedback is welcome from everyone. People with disabilities are particularly encouraged to contribute their experiences and recommendations.

## Accountability

Maintainers and contributors share responsibility for accessibility. Human maintainers remain responsible for reviewing evidence, prioritizing remediation and approving publication.

Accessibility is an ongoing practice. This document must evolve in response to standards, user feedback, implementation experience and verified research.

## References

- [ACCESSIBILITY.md project](https://mgifford.github.io/ACCESSIBILITY.md/)
- [Accessibility Skills](https://mgifford.github.io/accessibility-skills/)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [ATAG 2.0](https://www.w3.org/TR/ATAG20/)
- [WAI Accessibility Roles and Responsibilities Mapping](https://www.w3.org/WAI/planning/arrm/)
- [WAI Accessibility Maturity Model](https://www.w3.org/TR/maturity-model/)
- [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/)
- [Open Scans](https://github.com/mgifford/open-scans)
