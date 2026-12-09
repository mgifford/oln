# User personalisation accessibility review — OLN site

**Date:** 2026-12-09
**Reviewed against:** [User Personalization and Accessibility Best Practices](https://mgifford.github.io/ACCESSIBILITY.md/examples/USER_PERSONALIZATION_ACCESSIBILITY_BEST_PRACTICES.html) (the “guidance” below), WCAG 2.2 AA, and `docs/ACCESSIBILITY.md`.
**Surface:** the built static site at commit `f5403af`, rebuilt and diffed clean; the live homepage at `https://mgifford.github.io/oln/` matched the local build byte-for-byte (84,107 bytes, identical inline CSS) at the time of review.
**Verdict:** the site has a sound, accessible foundation and a working System/Light/Dark theme control. The review found **one Serious**, **one Moderate** and several **Minor** issues. The most important is that **printing while the dark theme is active produces unreadable text**. No Critical issue was found.
**Implementation:** the fixes are recorded in [a11y-personalization-implementation-2026-12-09.md](a11y-personalization-implementation-2026-12-09.md).

---

## 1. What was tested

| Test | Result |
|---|---|
| `python3 scripts/oln.py build` and diff against `site/` | Clean; no stale build |
| `python3 -m unittest tests.test_theme -v` | 3/3 passing |
| `python3 scripts/axe_scan.py` — 5 pages light and dark; 2 pages forced colours | 0 violations in every run |
| `python3 scripts/browser_smoke.py` — search, theme, 320 px reflow, 200% text, forced colours | `ok: true`, no failures |
| Theme: first visit, System/Light/Dark, reload, cross-tab sync | Pass |
| System follows OS colour-scheme change while page is open | Pass |
| Explicit choice survives an OS change | Pass |
| Storage denied; invalid/obsolete stored values | Handled; preference applies for the page; invalid values ignored |
| JavaScript disabled | Content and CSS dark mode work; control correctly hidden |
| Keyboard, focus visibility, focus retention | Pass (3 px focus ring; Enter activates; focus stays on the pressed button) |
| Screen-reader semantics (accessibility tree) | Group “Colour theme”; buttons expose pressed state |
| Text and meaningful control-boundary contrast, both themes | Passes AA; the decorative `--line` token is below 3:1 but is not the only way to identify content |
| Forced colours, light and dark palettes | Theme selected state and focus ring pass |
| Reduced motion | Smooth scrolling disabled; no decorative animation |
| 320 px reflow, 200% text, text-spacing overrides | Pass on most pages; two exceptions (§4.2, §4.3) |
| Print from light theme | Pass |
| Print from dark theme | **Fail** (§4.1) |

**Limitations:** automated tools plus Playwright emulation, not real operating-system or assistive-technology testing. No NVDA/JAWS/VoiceOver pass, no real Windows High Contrast pass, no `prefers-contrast: less`/`custom` support in the Playwright version used, no speech-input or RTL/long-translation testing. The site is English-only, so internationalisation is out of scope. The site's own `docs/STATUS.md` already records that no screen-reader pass has been done. The axe runs scan the screen rendering; print styles were checked separately with Playwright and `scripts/axe_print.py`, because a normal axe scan does not emulate `@media print`.

---

## 2. Findings at a glance

| # | Severity | Finding | Guidance |
|---|---|---|---|
| 4.1 | **Serious** | Printing from the dark theme makes key text nearly invisible; some card text is black on dark | §13, DoD |
| 4.2 | **Moderate** | `/api/` table overflows at 200% text (table 582 px wide; page scrolls to 614 px in a 320 px viewport) | §10, §20 |
| 4.3 | **Minor** | Homepage search form overflows at 320 px with 200% text **and** text-spacing overrides (335 px) | §10, §11, §20 |
| 4.4 | **Minor** | Universal `transition-duration: .01ms !important` / `animation-duration: .01ms !important` under reduced motion | §5, §14, §21 |
| 4.5 | **Minor** | Current-page indicator in forced-colours mode is font weight only | §6, §13 |
| 4.6 | **Minor** | Theme control has no visible label, no persistence explanation, no status on storage failure, and no explicit reset | §7, §9, §16, §17 |
| 4.7 | **Minor** | `prefers-contrast` handles only `more`; `less` and `custom` are not addressed | §5 |
| 4.8 | **Minor** | “System” is not represented by the absence of `data-theme`; the boot script pins the resolved theme | §3, §5, §18 |
| 4.9 | **Minor** | Stored preference key is not versioned | §9 |

---

## 3. What already works well

These are not findings; they are the parts of the personalisation model the site gets right and should keep.

- **Appropriate scope.** The only site-specific preference is the colour theme. That is a meaningful, maintainable choice. The absence of text-size, font, density, contrast and motion controls is *not* a defect under this guidance: the base page already works with browser zoom, text resizing, user styles and OS preferences. Adding more controls would add cost without demonstrated need.
- **System is the default and remains reachable.** The three-state control includes System, does not hide itself when the OS preference already matches, and returns to following the OS.
- **System follows the OS while the page is open.** Changing the emulated OS scheme from light to dark updated the page immediately; the System button stayed pressed. An explicit Dark choice survived an OS change to light. Returning to System resumed following the OS.
- **No flash of the wrong theme.** The inline head bootstrap runs before the stylesheet and paint. The control is revealed only after `theme.js` runs.
- **Progressive enhancement.** With JavaScript disabled, the page is readable, the CSS media query supplies the OS-appropriate palette, and the theme control is correctly hidden rather than shown as a dead widget.
- **Storage is defensive.** Access is wrapped in `try/catch`; values are checked against a small allowlist (`system`, `light`, `dark`); malformed values, wrong types and near-misses (`dark `, `DARK`) fall back to System. The page still works with storage denied; the preference applies for the session.
- **Keyboard and screen reader.** The group is labelled “Colour theme”; each button has visible text and `aria-pressed`; focus is a 3 px solid ring; Enter applies the choice; focus stays on the chosen button; no unexpected navigation or focus move.
- **Text contrast.** Every text pair and every meaningful control boundary passes AA in both themes. Examples: light text `#182C40` on `#F4F7FA` = 13.26:1; dark text `#EAF1F8` on `#101A26` = 15.39:1; theme selected state `#FFFFFF` on `#244B80` = 8.78:1 and `#142D4C` on `#A8C9F7` = 8.19:1; focus ring `#865000` on light = 6.18:1 and `#FFD17A` on dark = 12.23:1. The decorative `--line` token is below 3:1 (`#C3D0DC` on white = 1.57:1; `#43596E` on `#192837` = 2.07:1) but is used for card and table separators, not as the only way to identify a control or state.
- **Forced colours, mostly.** The selected theme button gets a 2 px `Highlight` outline, the focus ring switches to `Highlight`, and there is no `forced-color-adjust: none` anywhere.
- **Reduced motion, mostly.** Smooth scrolling is limited to `prefers-reduced-motion: no-preference`; there is no decorative animation.
- **Privacy.** Only `oln.theme` is stored; nothing is sent to analytics; there are no third-party scripts, no remote fonts and no overlay. Preference data cannot be used to infer a disability.
- **Print from the light theme.** The header, footer, skip link and theme control are hidden; body text is black on white; links are black.
- **Claims are honest.** `docs/ACCESSIBILITY.md` states a target, not a conformance claim, and separates observed results, known failures and untested areas.

---

## 4. Findings

### 4.1 Serious — Print from the dark theme is unreadable

**Evidence.** With `data-theme="dark"` and `@media print` active, the print rule sets only `body { background:#fff; color:#000 }` and `a { color:#000 }` ([core/build.py:290-291](../core/build.py#L290-L291)). The theme tokens stay dark and the light-on-dark text tokens stay light. Measured on the homepage and a record page:

| Element | Printed colour | Background | Contrast |
|---|---|---|---|
| `.lede` | `#B9CADB` | white | **1.68:1** |
| `.audience` | `#B9CADB` | white | **1.68:1** |
| `.stats strong` | `#EAF1F8` | white | **1.14:1** |
| `.discovery-links strong` | `#EAF1F8` | white | **1.14:1** |
| `.discovery-links span` | `#B9CADB` | white | **1.68:1** |
| `.topic-card` body text | `#000000` | `#192837` | **1.40:1** (when backgrounds print) |
| `.record-main .meta` | `#B9CADB` | white | **1.68:1** |
| `.needs-review` | `#B9CADB` | `#3C301C` | 7.68:1 if the background prints, **1.68:1** if it does not |

The failure does **not** depend on the user enabling “Background graphics”: the `.lede`, `.audience`, `.stats strong`, `.discovery-links strong` and record metadata are light text on a white page because their colours come from the dark theme tokens. The screenshot `a11y-personalization-print-dark-2026-12-09.png` shows the lede almost disappearing and the cards with dark backgrounds and near-black text.

Print from the light theme is fine (`#3D5166` on white = 8.18:1; cards are white with black text).

**Why it matters.** A user who needs or prefers dark mode and prints a record, a topic page or the homepage gets an unreadable artifact. The workaround — switch to Light before printing — is not obvious and defeats the point of a saved preference.

**Guidance:** §13 (“keep every theme and preset accessible … print output”), Definition of Done (“Every theme and preset meets applicable contrast and state requirements”).

**Recommended fix.** In `@media print`, force the light token set and `color-scheme: light`, not just the body colours:

```css
@media print {
  :root,
  :root[data-theme="dark"] {
    color-scheme: light !important;
    --bg: #fff;
    --surface: #fff;
    --soft: #f2f2f2;
    --text: #000;
    --muted: #333;
    --accent: #000;
    --on-accent: #fff;
    --border: #000;
    --line: #999;
    --focus: #000;
    --highlight: #ffe6a0;
    --highlight-text: #302200;
    --warn: #fff4d9;
    --warn-text: #664200;
    --teal: #176b60;
  }
}
```

The `!important` on `color-scheme` is needed because the boot script sets `color-scheme` as an inline style on `<html>`; without it, the print rule loses to the inline value and native controls keep the dark scheme.

Also test with print backgrounds both on and off, in light and dark themes, on the homepage, a record page and `/api/`.

The override above was injected into the dark-theme print view and re-measured: `.lede` becomes `#333333` on white (12.6:1), cards become white with black text (21:1), and the Search button becomes white on black (21:1). The result is in `a11y-personalization-print-dark-fixed-2026-12-09.png`.

---

### 4.2 Moderate — `/api/` table breaks at 200% text

**Evidence.** At a 320 px viewport with the root font size at 32 px (200% text), the MCP tools table is **582 px wide** and the document scrolls to **614 px**. At 320 px with normal text the table is 305 px wide but still overflows by 1 px (321 px scroll width). With 200% text plus text-spacing overrides it is **701 px** wide and the page scrolls to **733 px**.

The table has no scroll container and no responsive treatment; `table { width:100% }` cannot go below the columns’ min-content width ([core/build.py:262-264](../core/build.py#L262-L264)). The table is not in the existing 320 px smoke-test list (`scripts/browser_smoke.py` includes 13 pages but not `/api/`).

**Why it matters.** WCAG 1.4.4 requires text to resize to 200% without loss of content or functionality; a table that forces 614 px of horizontal page scrolling makes the task harder. WCAG 1.4.10 may allow a data table to require two-dimensional layout, but a three-column table like this can be made to fit, and the site’s own policy claims support for text resizing and 320 px reflow.

**Guidance:** §10 (“Test every page and component at 200% text size and 400% page zoom”), §20 (“Confirm that controls, labels, tables, diagrams, code, and messages remain available”).

**Recommended fix.** Wrap tables in a focusable scroll region and keep the page itself at 320 px:

```html
<div class="table-scroll" tabindex="0" role="region" aria-label="MCP tools">
  <table> … </table>
</div>
```

```css
.table-scroll { max-width: 100%; overflow-x: auto; }
.table-scroll:focus-visible { outline: 3px solid var(--focus); outline-offset: 3px; }
```

Alternatively, make the table stack at narrow widths. Add `/api/` to the 320 px and 200% text smoke tests.

---

### 4.3 Minor — Homepage search form overflows at 320 px with 200% text plus spacing

**Evidence.** Each condition passes on its own: 320 px with normal text, 320 px with 200% text, and 320 px with text-spacing overrides. Combined, the homepage scroll width becomes **335 px**. The “Search” submit button is 199 px wide with its right edge at 335 px; the `h2`, `label` and paragraph also extend to 335 px. The cause is the two-column `.home-search` grid ([core/build.py:231-243](../core/build.py#L231-L243)) with a fixed `auto` button column and large rem-based padding.

**Guidance:** §10 (“Test every page and component at 200% text size”), §11 (text-spacing overrides), §20 (“long translated labels with increased text spacing”; combination testing).

**Recommended fix.** Collapse the form to one column at narrow widths and let the button shrink:

```css
@media (max-width: 30rem) {
  .home-search { grid-template-columns: 1fr; }
  .home-search button { grid-column: 1; justify-self: start; }
}
```

Add a combined 320 px + 200% text + spacing probe to `scripts/browser_smoke.py`.

---

### 4.4 Minor — Universal reduced-motion reset

**Evidence.** `core/build.py:81-83` contains:

```css
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}
}
```

Under `prefers-reduced-motion: reduce`, the computed `transition-duration` and `animation-duration` are `1e-05s` on `html`, `body`, the theme control, buttons and links. There are currently no author transitions or animations, so the user impact today is latent; but this is the exact pattern the guidance says not to use.

**Guidance:** §5 (“Do not apply a universal rule that forces every animation and transition to `0.01ms`; that pattern can break state changes and scripted event assumptions”), §14, §21 (“All animations and transitions are forced to `0.01ms !important`” → “Remove or replace specific non-essential motion without breaking state changes”).

**Recommended fix.** Keep the scroll rule, remove the universal selector rule, and target only the components that actually move:

```css
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  .some-motion { transition: none; animation: none; }
}
```

If an essential state change is conveyed by transition, replace it with an immediate state change rather than removing the information.

---

### 4.5 Minor — Current page is distinguished only by font weight in forced-colours mode

**Evidence.** Under `forced-colors: active`, all main-nav links compute to the same colour (`rgb(255,255,0)` in the dark palette, `rgb(0,0,159)` in the light palette). The only difference for `[aria-current="page"]` is `font-weight: 700` versus `550`; `text-decoration` is `none` and `border-bottom` is `0` ([core/build.py:131-132](../core/build.py#L131-L132)). The footer current link has the same pattern ([core/build.py:286](../core/build.py#L286)). The background and colour distinction used in normal mode is removed by forced colours.

**Guidance:** §6 (“Test meaning that was originally conveyed through background colors … Add borders, text, or system-color indicators where the forced palette removes a meaningful visual distinction”), §13.

**Recommended fix.** Add an indicator that survives forced colours, for example:

```css
.site-nav a[aria-current="page"] {
  text-decoration: underline;
  text-underline-offset: .2em;
}
@media (forced-colors: active) {
  .site-nav a[aria-current="page"] {
    outline: 2px solid LinkText;
    outline-offset: 2px;
  }
}
```

Test in both forced-colour palettes.

---

### 4.6 Minor — The theme control lacks a visible label, persistence explanation, status and explicit reset

**Evidence.**

- `design/kit/theme-control.html` is a `role="group"` with `aria-label="Colour theme"` but no visible text before the three buttons. The visible text is only “System Light Dark”; there is no visible “Theme” label and no `aria-labelledby` pointing to one.
- `design/kit/theme.js` catches storage errors silently (`save()` at lines 33-35). With storage denied, clicking Dark applies dark for the session and updates `aria-pressed`, but no message tells the user it will not be remembered.
- The page has no preference status region. (`#count` is a record count with `role="status"`, not a preference message.)
- Persistence scope is not stated anywhere. The user is not told the choice is saved on this device/browser only.
- “System” acts as the reset, but it is not labelled as a reset and does not remove the stored key; it stores the string `system`.

**Guidance:** §7 (accessible editor and status), §9 (“A concise status message is useful when preferences are saved, reset, or cannot be stored”), §16 (“Label the entry point with its purpose”), §17 (“Explain persistence accurately. Say ‘saved on this device’ …”), §21, Definition of Done (“Reset clears site overrides and updates the controls”, “Persistence scope is explained accurately”).

**Recommended fix.**

- Add a visible label, e.g. `<span id="theme-label">Theme</span>` and `aria-labelledby="theme-label"` on the group (or use a `<fieldset><legend>`).
- Add `<p id="theme-status" role="status"></p>` and set it on save (“Theme saved on this device.”), on reset (“Theme reset to system default.”), and on storage failure (“Theme applied for this page but could not be saved.”).
- Say where the preference is stored, in or near the control: “Saved on this device.”
- Make the reset explicit: either label the System button “System (default)” or add a “Reset” button that removes `oln.theme` and applies System.
- If the visual segmented control is kept, keep the three buttons; a radio group is not required, but a visible group label is.

---

### 4.7 Minor — `prefers-contrast` handles only `more`

**Evidence.** `design/kit/tokens.css:89` has only:

```css
@media (prefers-contrast: more) { .theme-control { border-width: 2px; } }
```

There is no response to `less` or `custom`. The site remains AA in all cases, so this is not a failure; it is an incomplete response to the preference. Playwright in this environment only supports `more`/`no-preference`, so `less` and `custom` were not testable here.

**Guidance:** §5 (“`prefers-contrast` can express `more`, `less`, or `custom` — do not treat every match as a request for high contrast”; `custom` should fall back to system colours).

**Recommended fix.** Add targeted, non-degrading rules:

```css
@media (prefers-contrast: less) {
  .decorative-gradient, .decorative-texture { background-image: none; }
}
@media (prefers-contrast: custom) {
  :root:not([data-contrast]) {
    --bg: Canvas;
    --text: CanvasText;
    --accent: LinkText;
  }
}
```

Do not lower text contrast below AA for `less`. Record `less`/`custom` as untested where the test browser cannot emulate them.

---

### 4.8 Minor — “System” is not represented by the absence of `data-theme`

**Evidence.** `design/kit/theme-init.js` always sets `root.dataset.theme` to the resolved `light`/`dark`, even when the stored mode is `system` (lines 3-10). `design/kit/theme.js` `apply()` also always sets `data-theme` (lines 22-32). The guidance's pattern uses the absence of `data-theme` to mean System, and `tokens.css` already has a media-query rule written for that pattern (`:root:not([data-theme="light"])`). In the tested browser the behaviour is correct because `theme.js` listens for media changes; but if `theme.js` fails or is blocked, the boot script has pinned System mode to the theme that was resolved at load time, and the page will not follow a later OS change.

**Guidance:** §3 (precedence model), §5 (“In this pattern, the absence of `data-theme` means System”), §18 (progressive enhancement).

**Recommended fix.** In the boot script, set `data-theme` only for an explicit `light`/`dark` choice; for System, remove the attribute and leave `color-scheme: light dark` to CSS. In `theme.js`, make `apply('system')` remove `data-theme` (and `style.colorScheme`) rather than writing the resolved value. Keep `data-theme-mode="system"` for the pressed state. Add a CSS-only fixture that changes `prefers-color-scheme` with `theme.js` not executed.

---

### 4.9 Minor — The stored preference key is not versioned

**Evidence.** `design/kit/theme.js:5` uses `KEY = 'oln.theme'`. The value is a single string, so there is no schema today; but the guidance asks for a versioned key so obsolete values can be migrated or discarded deliberately.

**Guidance:** §9 (“Version the storage key when the schema changes. Migrate or discard old data deliberately”). The current validation already ignores unknown values, which is the important half.

**Recommended fix.** Use `oln.theme.v1` (or store `{version: 1, theme: "dark"}`), migrate the old key once, and add a test for the migration path.

---

## 5. Guidance checklist

| Guidance requirement | Status |
|---|---|
| Base experience accessible without the preference editor | **Pass** |
| Browser zoom, text resizing, user styles, extensions and AT not blocked | **Partial** — `/api/` table and the homepage combination (§4.2, §4.3) |
| System and browser preferences respected | **Pass** for colour scheme and reduced motion; **Partial** for contrast (§4.7) |
| Explicit site choice overrides only the corresponding dimension | **Pass** |
| System/Default resumes following the system | **Pass** |
| No disability inferred; preference data minimised and not transmitted | **Pass** |
| Every setting has a clear visible label describing its effect | **Partial** — group label is accessible only; no visible “Theme” label (§4.6) |
| Native semantics; keyboard, pointer, touch, screen reader | **Pass** for the three buttons; no touch/speech testing done |
| Applying a preference preserves focus, content and data | **Pass** |
| Reset clears site overrides and updates the controls | **Partial** — System works, but is not labelled as reset and does not remove the key (§4.6) |
| Stored values versioned and validated | **Partial** — validated; not versioned (§4.9) |
| Storage denial, corruption and clearing handled safely | **Pass** functionally; no user feedback (§4.6) |
| Persistence scope explained accurately | **Fail** — not explained (§4.6) |
| Every theme/preset meets contrast and state requirements | **Pass** on screen; **Fail** in print (§4.1) |
| Forced colours usable without broad `forced-color-adjust: none` | **Pass** for controls/focus; **Partial** for current page (§4.5) |
| Reduced motion removes/replaces specific non-essential motion | **Partial** — no decorative motion, but universal reset rule (§4.4) |
| Text usable at 200% and 400% zoom | **Partial** — `/api/` table (§4.2) |
| Text-spacing overrides cause no clipping/overlap/loss | **Pass** on tested pages and at 1280 px; two narrow-width exceptions (§4.2, §4.3) |
| Optional reading/simplified view preserves required information | **N/A** — no such view offered, which is acceptable |
| Works when JavaScript, storage or account services fail | **Pass** |
| Individual settings and high-risk combinations tested | **Partial** — theme, storage, 320 px, 200% and forced colours are covered; print, text spacing and the combined cases are not (§4.1–4.4) |
| Claims do not imply personalisation repairs conformance | **Pass** |
| Enhanced (AAA) opportunities considered | **Pass** — the policy does this; no claim of AAA conformance |

---

## 6. Suggested order of work

1. **Fix print from dark** (§4.1). Force the light token set under `@media print`; add print screenshots for both themes to the review evidence. This is the only finding that makes a real artifact unreadable.
2. **Fix the `/api/` table at 200% text** (§4.2), and add `/api/` to the 320 px and 200% smoke lists.
3. **Fix the homepage search form at 320 px + 200% + spacing** (§4.3), and add that combination to the smoke test.
4. **Remove the universal reduced-motion reset** (§4.4); keep the scroll rule and target real motion.
5. **Add the visible label, persistence sentence, status message and explicit reset** (§4.6); this is the part of the guidance most directly about the preference editor.
6. **Add the forced-colours current-page indicator** (§4.5).
7. **Tidy the remaining details**: `prefers-contrast` `less`/`custom` (§4.7), System via absence of `data-theme` (§4.8), versioned storage key (§4.9).

None of these requires a redesign. Items 1–4 are small CSS/markup changes with strong regression tests. Item 5 is a small amount of markup and JavaScript.

---

## 7. References

- [User Personalization and Accessibility Best Practices](https://mgifford.github.io/ACCESSIBILITY.md/examples/USER_PERSONALIZATION_ACCESSIBILITY_BEST_PRACTICES.html)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [Understanding 1.4.4 Resize Text](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html)
- [Understanding 1.4.12 Text Spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
- [Understanding 2.4.7 Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)
- [Overlay Fact Sheet](https://overlayfactsheet.com/en/)
- Repository policy: [docs/ACCESSIBILITY.md](../docs/ACCESSIBILITY.md)
- Measured state: [docs/STATUS.md](../docs/STATUS.md)
- Evidence image (before): [a11y-personalization-print-dark-2026-12-09.png](a11y-personalization-print-dark-2026-12-09.png)
- Evidence image (after the suggested print override): [a11y-personalization-print-dark-fixed-2026-12-09.png](a11y-personalization-print-dark-fixed-2026-12-09.png)
