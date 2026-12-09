# OLN design specification

## Design intent

An accessible editorial library, not a dashboard or AI chatbot. Make searching, browsing and understanding provenance more prominent than implementation details. Use the existing network logo, blue brand, system fonts, clear section hierarchy and modest borders. The mockups are visual targets, not exact pixel requirements. Use live HTML for content and controls.

## Semantic tokens

`tokens.json` is the source palette for the SVG generator. `tokens.css` translates the same palette into site tokens, with a CSS-only system default and manual override. The primary accent retains brand blue #244B80 in light mode; dark mode uses a lighter accessible blue. Teal is a secondary accent for metadata. Gold marks search hits and attention; never use colour alone to convey state. Use border tokens for essential boundaries, line tokens only for nonessential dividers. Text should meet 4.5:1, essential boundaries 3:1; see contrast report. Check actual adjacent colours and all interaction states during implementation.

## Layout and typography

| Item | Specification |
|---|---|
| Page shell | Maximum 1200px, fluid width; 24-56px desktop gutters, 16-20px narrow gutters |
| Reading column | 65-78ch maximum; do not constrain the whole shell to this width |
| Desktop layouts | Three topic columns; record layout 240-270px contents column plus fluid reading column |
| Medium widths | Two topic columns where each fits; collapse sidebar into normal flow when it no longer fits |
| Narrow widths | Single column at approximately 640px or earlier if content requires; search button may stack |
| Type | system-ui, sans-serif; body 1rem to 1.125rem, line-height 1.5-1.65 |
| Headings | h1 clamp(1.75rem, 3vw, 2.5rem); h2 1.5rem; h3 1.125-1.25rem; 1.2-1.35 line-height |
| Spacing | 4, 8, 12, 16, 24, 32, 48, 64px scale; 24-48px between major sections |
| Borders | 1px essential border, 6-10px radius; minimal shadow, never sole boundary |
| Focus | 3px outline with 3px offset; verify adjacent colours, avoid clipping |
| Targets | Aim for 44x44 CSS pixels for controls; WCAG 2.5.8 AA has a 24px minimum with exceptions |
| Motion | No required animations; respect prefers-reduced-motion |

Use rem and fluid sizing in real CSS. Test reflow at 320 CSS pixels and enlarged text. Do not set fixed card heights, fixed text line counts or fixed page heights from the artboards.

## Shared header and navigation

Home, Search, Explore, Learning, Contribute, About, Governance. Use ordinary links to static landing pages and preserve all existing routes. Explore links to records, topics, sources and connections; Learning links to guides, skills, events, gaps and disagreements; About links to governance, federation, API/MCP and repository. Header includes brand/home link and appearance control. Current page uses text weight plus underline/border and aria-current="page". Mobile menu may use a native details/summary disclosure or a button with aria-expanded and hidden state; keep links available if scripting fails. No ARIA menu roles for regular navigation. Skip link first, meaningful document heading, landmarks, breadcrumbs on deep pages. Avoid sticky header unless it passes focus-obscuring and zoom tests.

## Homepage (01 and 05)

Short hero, search form with explicit label, query examples as links, generated counts, then topic collections, recently updated records, selected real relationships and contribution links. Remove duplicated full record text and obsolete local article filter. Preserve legacy fragment destinations using static link anchors or a documented compatibility mechanism. Topic cards have a single descriptive heading link, one short description and count; do not make a div behave like a link. Counts from resources/topics/sources exports; topic membership overlaps. No hard-coded sample data. Keep graph illustration decorative and avoid implying evidence for conceptual connections.

## Search (02)

Use existing public resources.json; no runtime AI, third-party requests, tracking or dependencies. A single engine indexes approved fields and returns matched field, passage, term, and score. Search form uses GET query parameters q, type, topic, verification, and optional sort. Maintain URL state and correct back/forward behaviour. Index notes, titles, IDs, summaries, claims, evidence, URLs, source positions, limitations, next steps, topics. Preserve technical identifiers and quoted phrases; do not silently substitute fuzzy matches. Rank title/ID over incidental matches, with deterministic tie-breaking. Result card: linked title, type, topics, review/verification distinction, date, matching field, actual matching excerpt marked with semantic mark, stable passage link. Paginate or disclose any cap. Provide loading, empty, no-match, error and reset states; announce result count politely without stealing focus. Use textContent and DOM APIs for untrusted data. Avoid redundant focus when opening records normally.

## Record (03)

Breadcrumb, h1, clear metadata and visible review notice, summary, in-page navigation, structured content, claims and evidence, sources/positions, related knowledge, next steps, citation/provenance. Use a labelled contents nav with stable anchors; no sidebar at narrow width. Do not hide evidence or limitations merely to shorten the page. Optional supplementary metadata can use details/summary. Preserve approved text and source positions; new headings or structured sections that change content must go through review. Search destination should locate the actual matching passage, not an unrelated first occurrence. Keep a normal heading/anchor fallback when JavaScript is off.

## Topics (04)

A collection index with visible descriptions, counts, optional text filter and ordering. Use headings and links, not unlabelled icon tiles. Separate zero-record topics as open opportunities. Topic detail pages should offer concise summary, recent records, related subjects and open questions. Use true graph relations; do not present fabricated connections. Related content must remain navigable as a list even if a graph is used.

## Appearance (06)

Follow https://mgifford.github.io/ACCESSIBILITY.md/examples/LIGHT_DARK_MODE_ACCESSIBILITY_BEST_PRACTICES.html and https://github.com/mgifford/ACCESSIBILITY.md/blob/main/examples/MODERN_CSS_THEME_ARCHITECTURE.md. Three buttons in a labelled group: System, Light and Dark, with `aria-pressed` on the selected mode and a visible Theme label. System by default; an explicit choice persists. Shared origin means `oln.theme` intentionally shares preference with other projects that use that key; choose a distinct key if isolation is preferred, and change both scripts together. Head bootstrap applies an explicit preference before paint; System leaves `data-theme` unset so CSS media queries follow the device, including if the script fails. The buttons update `aria-pressed`; a status region announces save, reset and storage failure, and the group is revealed once the script initializes. Keep selection and resolved theme separate. No storage errors should break UI. Control hidden until initialized. Use currentColor SVG icons. Test forced colours and increased contrast separately. Do not introduce a separate high-contrast theme that overrides browser preferences.

## SVG embedding

- Unsuffixed SVGs use internal CSS media queries. They are standalone and contain title and desc. Fixed variants have explicit fills and strokes for tooling compatibility.
- An external img does not inherit a page's CSS custom properties or data-theme attribute. For explicit user choice, use the corresponding fixed file and switch its src when the chosen mode changes, or embed the adaptive SVG inline and set its own data-theme attribute. The gallery demonstrates the former approach.
- Use width/height or aspect ratio to prevent layout shifts, max-width:100%, height:auto. Do not stretch text layouts or use them as production controls.
- Only the decorative network art should be considered for production; do not load all 21 mockups on the live site.
- Do not use a graph image as the sole means of conveying relationships. Provide a semantic equivalent when the graph is meaningful.

## Implementation order

1. Shared shell and token architecture, appearance selector on all pages.
2. Correct search semantics, snippets and history; add filtering and tests.
3. Compact homepage and grouped navigation; ensure fragment/route compatibility.
4. Long record and topic layouts, accessible section navigation.
5. Discovery and true graph relationships, performance measurement.

## Acceptance checks

Run `python3 -m unittest discover -s tests -b`, `python3 scripts/oln.py validate`, `python3 scripts/oln.py build`, and `python3 scripts/check_discovery.py`. Compare before/after homepage size, requests, compressed assets, layout stability, search execution time. Test Chromium, Firefox, WebKit, system dark/light, manual overrides, live system changes, blocked storage, JS disabled, forced colours, prefers-contrast, reduced motion, print, 200/400% zoom and 320px reflow. Manually test keyboard and screen reader interactions. Run axe where available but do not claim conformance on automation alone. Check that no private, pending, staged or unapproved evidence is indexed. Verify Tupaia and notes-only terms, URLs, GPL-3.0, quoted phrases, history and stale request handling. Preserve all canonical links, sitemaps, record JSON/Markdown, API, MCP and federation outputs.
