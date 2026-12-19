# Candidate review: 23 accessibility links, 2026-12-18

Read the 23 submitted links and screened them against OLN's inclusion and source rules.
Seventeen new pending records cover 18 of the links. Five links were not recorded.

Lessons: [candidate review lessons](../docs/audit/2026-12-18-candidate-review-lessons.md).

Nothing was approved, published or verified; every new record is public, pending and
`verification: unverified`.

## New pending records

| Submitted link | Record | What it is |
|---|---|---|
| https://stm-assoc.org/document/alt-text-writing-guide-for-scientific-and-scholarly-images/ | [stm-alt-text-guide](../knowledge/stm-alt-text-guide.json) | STM alt text guide for scientific and scholarly images |
| https://apln.ca/literary-image-description-best-practices-guide/ | [apln-literary-image-description](../knowledge/apln-literary-image-description.json) | APLN Literary Image Description guide |
| https://www.aaron-gustafson.com/notebook/system-colors-need-to-work-together/ | [system-color-study](../knowledge/system-color-study.json) | System Color Study — the article and the study |
| https://aarongustafson.github.io/system-color-study/ | same record, second source | The interactive study, protocol and repository |
| https://tetralogical.com/blog/2026/12/01/board-getting-ai-accessibility-governance-right/ | [tetralogical-ai-accessibility-governance](../knowledge/tetralogical-ai-accessibility-governance.json) | Board-level AI accessibility governance questions |
| https://www.24a11y.com/2026/24-accessibility-things-that-bring-me-joy/ | [24a11y-joy](../knowledge/24a11y-joy.json) | Eric Bailey's 2026 24 Accessibility list |
| https://playbook.ebay.com/foundations/accessibility | [ebay-accessibility-playbook](../knowledge/ebay-accessibility-playbook.json) | eBay Playbook accessibility foundations |
| https://accessibility.tools/tools/scenarios/ | [accessibility-tools-scenarios](../knowledge/accessibility-tools-scenarios.json) | Scenario answers to common accessibility objections |
| https://xrnavigation.io/how-to-make-detailed-map-text-descriptions/ | [xr-navigation-map-text-descriptions](../knowledge/xr-navigation-map-text-descriptions.json) | Landmark, route and survey method for map text descriptions |
| https://www.smashingmagazine.com/2026/11/making-immersive-llm-chat-experiences-more-accessible/ | [smashing-llm-chat-accessibility](../knowledge/smashing-llm-chat-accessibility.json) | Accessible immersive LLM chat interfaces |
| https://www.digitalinclusion.org/digital-opportunity-state-model-legislation/ | [digital-opportunity-model-legislation](../knowledge/digital-opportunity-model-legislation.json) | NDIA and AARP Digital Opportunity model legislation |
| https://www.a11yproject.com/ | [a11y-project](../knowledge/a11y-project.json) | The A11Y Project and its checklist |
| https://tetralogical.com/blog/2026/11/05/foundations-link-text/ | [tetralogical-link-text](../knowledge/tetralogical-link-text.json) | TetraLogical's Foundations: link text |
| https://www.craigabbott.co.uk/blog/2026/automated-screen-reader-testing-with-claude-code-voiceover-and-gherkin/ | [craig-abbott-voiceover-testing](../knowledge/craig-abbott-voiceover-testing.json) | Automated VoiceOver testing with Claude Code and Gherkin |
| https://www.researchondisability.org/ | [center-for-research-on-disability](../knowledge/center-for-research-on-disability.json) | University of New Hampshire disability data and statistics |
| https://iod.unh.edu/event/2026/09/assistive-technology-community-practice-new-hampshire | [nh-assistive-technology-community](../knowledge/nh-assistive-technology-community.json) | NH Assistive Technology Community of Practice |
| https://wagtail.org/blog/time-to-rethink-shift-left-accessibility-with-agentic-ai/ | [wagtail-shift-left-accessibility](../knowledge/wagtail-shift-left-accessibility.json) | Wagtail on Shift Left and agentic AI |
| https://tetralogical.com/blog/2026/10/14/accessible-components-library/ | [tetralogical-accessible-components](../knowledge/tetralogical-accessible-components.json) | TetraLogical Accessible Components Library |

## Not recorded

- https://accessibilityarabia.com/ — a commercial "Accessibility as a Service" homepage
  offering audits, Arabic PDF remediation and training. Vendor sales page; no independent
  evidence or open licence was on the page read.
- https://practical-accessibility.today/ — a paid course landing page (US$399 lifetime
  access). Course sales page, not an independent resource.
- https://www.audiom.net/#audiom-demo — AudioM's product page for a proprietary map viewer.
  The page is self-description and terms; no independent evaluation was read. Its linked
  academic publications could support a later record if someone reads them.
- https://dequeuniversity.com/resources/ — a resource hub on the site of an accessibility
  products and training vendor. It points mostly to Deque's own guides and paid
  subscriptions; not recorded as the vendor source it is.
- https://civicactions.slack.com/lists/T0297RSQF/F0CG5DC5X1C — a private Slack link.
  The request returned 403 and redirected to a workspace sign-in; nothing was recorded.

## Points left open in the records

- **STM**: the guide says its example images are cleared for use in the guide but not
  for AI/LLM ingestion. That permission limit applies to the examples.
- **System Color Study**: the study is limited to default browser and OS colour schemes,
  not custom palettes; the 34 snapshots are observations, not independent setups.
- **eBay**: the Playbook says the Evo Design System aims to conform to WCAG 2.1 AA; it is
  an aim, not an audit result.
- **TetraLogical governance**: legal statements about the EU AI Act and accessibility law
  are the author's summary; the legislation was not read.
- **Wagtail**: the 90% automation figure is explicitly anecdotal; the HTTPArchive and
  WebAIM figures were not checked at source.
- **Craig Abbott**: the method reads text from the VoiceOver API, not audio; it is
  VoiceOver-only, non-deterministic and not a replacement for testing with people.

## What was checked

- All 33 source URLs in the 17 new records returned an HTTP success response from
  `check-links` on 2026-12-18.
- Evidence quotes were checked against local page captures; the STM and APLN PDFs were
  extracted with pypdf. The NDIA page was read through web_fetch because direct automated
  requests returned 403; the APLN page was also read through web_fetch.
- `python3 scripts/oln.py validate`: 0 errors, the same 2 pre-existing terminology warnings.
- `python3 -m unittest discover -s tests -b`: 657 tests pass (run after the records).
- No record was approved.
