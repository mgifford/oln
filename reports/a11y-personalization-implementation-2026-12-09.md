# User personalisation review — implementation note

**Date:** 2026-12-09
**Review:** [a11y-personalization-review-2026-12-09.md](a11y-personalization-review-2026-12-09.md)
**Status:** implemented in the working tree; not committed, pushed or deployed.

---

## What changed

| Review item | Status | Change |
|---|---|---|
| 4.1 Print from dark theme | **Fixed** | `@media print` now resets the theme tokens to a light palette and forces `color-scheme: light !important`. |
| 4.2 `/api/` table at 200% text | **Fixed** | The MCP tools table is wrapped in a focusable `role="region"` scroll container; narrow-screen cell padding is reduced so the table fits at 320 px. |
| 4.3 Homepage form at 320 px + 200% + spacing | **Fixed** | `.home-search` collapses to one column below 36rem, with reduced padding and a shrinkable submit button. |
| 4.4 Universal reduced-motion reset | **Fixed** | Removed the `*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}` rule; only `scroll-behavior:auto` remains. |
| 4.5 Forced-colours current page | **Fixed** | `[aria-current="page"]` gets a 2 px underline in forced-colours mode. |
| 4.6 Theme control label/status/reset | **Fixed** | Visible “Theme” label, `aria-describedby` help (“saved on this device; System resets”), `role="status"` messages, a visible warning when storage is denied, and System now removes the stored key. |
| 4.7 `prefers-contrast` less/custom | **Partial** | Added `@media (prefers-contrast: less)` (remove shadows) and `custom` (system-colour tokens). `more` still increases the control border. `less`/`custom` are not emulatable in this Chromium/Playwright, so they remain untested here. |
| 4.8 System not represented by absent `data-theme` | **Fixed** | The boot script sets `data-theme` only for explicit Light/Dark; `theme.js` removes it for System, so CSS media queries remain the source of truth even if the script fails after load. |
| 4.9 Storage key not versioned | **Not changed** | `design/README.md` documents `oln.theme` as a deliberate shared key across projects on this origin. Versioning or forking it would break that sharing; the value schema is still a single allowlisted string, so no migration is required today. Recorded as a deliberate decision. |

The theme control also gained a real reset: choosing System removes `oln.theme` rather than storing the string `system`, so the device setting takes over and the reset is genuine.

---

## Files changed

- [core/build.py](../core/build.py) — print tokens, reduced motion, table scroll container and narrow padding, home-search breakpoint, forced-colours current page, `prefers-contrast` rules, API table wrapper.
- [design/kit/theme-control.html](../design/kit/theme-control.html) — visible label, help, status, warning.
- [design/kit/theme-init.js](../design/kit/theme-init.js) — CSS-driven System mode; explicit choice only.
- [design/kit/theme.js](../design/kit/theme.js) — System removes the key, status/warning messages, no media listener needed.
- [design/kit/tokens.css](../design/kit/tokens.css) — label, visually-hidden utility, warning styles.
- [docs/ACCESSIBILITY.md](../docs/ACCESSIBILITY.md) — personalisation scope, persistence and reset explained on the public accessibility page.
- [design/README.md](../design/README.md), [design/kit/DESIGN.md](../design/kit/DESIGN.md) — documentation updated to match.
- [scripts/browser_smoke.py](../scripts/browser_smoke.py) — checks the label, storage behaviour (System clears the key), the pressed state, the reset status, and `/api/` reflow.
- [scripts/axe_print.py](../scripts/axe_print.py) — new dependency-free print-media axe runner; [scripts/axe_scan.py](../scripts/axe_scan.py) now points to it for print coverage.
- [tests/test_theme.py](../tests/test_theme.py), [tests/test_discoverability.py](../tests/test_discoverability.py), new [tests/test_personalization.py](../tests/test_personalization.py) — regression coverage, including a measured AA check of the print palette.

---

## Verification

| Check | Result |
|---|---|
| `python3 -m unittest discover -s tests -b` | **557 tests, OK** |
| `python3 scripts/oln.py validate` | 0 errors, 1 pre-existing terminology warning in `knowledge/gdhf-2026-ai-commons-day-two.json` |
| `python3 scripts/axe_scan.py` — 5 pages, light | **0 violations** |
| `python3 scripts/axe_scan.py` — 5 pages, dark | **0 violations** |
| `python3 scripts/axe_scan.py` — 3 pages, forced colours | **0 violations** |
| `python3 scripts/axe_print.py` — 6 pages, print, light / dark / system-dark | **0 violations** each |
| `python3 scripts/axe_print.py` — pre-fix build, print, dark | **6 `color-contrast` violations covering 1,412 nodes** |
| `python3 scripts/browser_smoke.py` | **ok: true**, no failures |
| Print from dark: `.lede` / cards / button | `#333` on white (12.6:1), black on white (21:1), white on black (21:1) |
| System mode | `data-theme` absent; body follows OS dark; key removed |
| Explicit Dark | `data-theme="dark"`, `oln.theme="dark"`, status “Theme saved on this device.” |
| Storage denied | Theme applies; visible warning and status “Theme applied for this page but could not be saved.” |
| 320 px + 200% text + spacing | Homepage page width 320; `/api/` page width 320 with an internal scroll region (256 px client, 663 px scroll) |
| Forced colours | Current page underline; selected theme has a 2 px `Highlight` outline |
| Reduced motion | `scroll-behavior:auto`; computed transition `0s` (no blanket reset) |
| Keyboard | 3 px focus ring; Enter applies; focus stays on the pressed button |

**Axe coverage note:** the light and dark `axe_scan.py` runs (5 pages each, `color-contrast` enabled) scan the **screen** rendering. The print failure was invisible to them because `@media print` rules are inactive during those scans. [scripts/axe_print.py](../scripts/axe_print.py) now runs the same tags under print media via the DevTools Protocol, using only the standard library and the existing Chrome. It found 6 `color-contrast` violations covering 1,412 nodes on the pre-fix build and 0 on the fixed build in light, dark and system-dark print. Manual print/PDF inspection is still recommended because background suppression varies by browser and print settings.

**Print before/after:** [dark print before](a11y-personalization-print-dark-2026-12-09.png) · [print after](a11y-personalization-print-dark-fixed-2026-12-09.png)
**Screen dark for comparison:** [normal dark screen](a11y-personalization-screen-dark-2026-12-09.png)

---

## Remaining work

- **Real assistive-technology pass.** The theme group, live status, visible warning and forced-colours current-page indicator have been checked through the accessibility tree and Playwright keyboard navigation, not with NVDA, JAWS or VoiceOver. This remains the strongest evidence gap.
- **`prefers-contrast: less` and `custom`.** CSS is present, but this Chromium/Playwright pair cannot emulate those values. Test them in a browser that can, or record them as unsupported.
- **Touch and speech input.** Target size is 44 px; pointer/touch and speech control were not exercised in this environment.
- **Live deployment.** The changes are in the working tree only. The built `site/` directory has been regenerated locally; it is gitignored and was not deployed.
