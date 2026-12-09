# Design kit

The visual system for OLN, supplied by the maintainer on 2026-12-07 as
`oln-design-kit.zip`. This directory holds the actionable parts: the tokens, the appearance
control, its scripts, the design specification and the contrast report. The mockup SVGs and
screenshots in the original archive are reference imagery, not production assets, and are not
copied here.

| File | Use |
|---|---|
| `kit/tokens.json` | semantic colour tokens for light and dark, the source of truth for CSS |
| `kit/tokens.css` | the tokens as custom properties, including `light-dark()` usage |
| `kit/theme-control.html` | the System / Light / Dark control: a visible Theme label, three buttons in a labelled group with `aria-pressed`, and a status/warning region |
| `kit/theme-init.js` | the head bootstrap that applies an explicit stored choice before paint |
| `kit/theme.js` | the behaviour: press a mode, persist it, announce save/reset/failure, and follow the system when System is selected |
| `kit/DESIGN.md` | the design specification and the test matrix |
| `kit/contrast-report.md` | measured contrast for the proposed palette |

The storage key in the kit is `oln.theme`. The other `mgifford.github.io` projects share an
origin, so a shared key is deliberate; decide whether OLN shares it or uses a distinct key and
record the choice. System removes the key rather than storing the word `system`, so the device
setting takes over and the reset is real.

`core/build.py` reads `kit/tokens.css`, `kit/theme-init.js`, `kit/theme.js` and
`kit/theme-control.html` at import time. A missing file is treated as an absent feature, so the
build still works without the kit; the template export does not copy this directory.

## Applied, 2026-12-07

The theme pass applies the kit to the shared shell: a masthead with the network mark, a 1200px
page shell, card surfaces for records, topic chips on the homepage, a two-column record page with
its contents nav, and dark mode from the tokens. The selector follows the OCC pattern: three
visible modes in one labelled group, applied before paint by the head bootstrap. `tokens.css` is prepended to the inline
stylesheet in `_page()`; the kit's scripts are inlined in the head and before `</body>`.

Before changing the palette, screenshot the homepage, a record page and the search page in both
themes, and check the pairs against `kit/contrast-report.md`.
