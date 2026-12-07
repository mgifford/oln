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
| `kit/theme-control.html` | the System / Light / Dark control: a labelled fieldset of native radios |
| `kit/theme-init.js` | the head bootstrap that applies the stored choice before paint |
| `kit/theme.js` | the behaviour: open, choose, Escape, outside click, focus restore |
| `kit/DESIGN.md` | the design specification and the test matrix |
| `kit/contrast-report.md` | measured contrast for the proposed palette |

The storage key in the kit is `theme-mode`. The other `mgifford.github.io` projects share an
origin, so a shared key is deliberate; decide whether OLN shares it or uses `oln.theme` and
record the choice.

These files are a reference until the build uses them. Nothing in `core/build.py` reads this
directory yet, and no published page depends on it.

## Next step

Stage A: move the inline stylesheet in `_page()` onto `kit/tokens.css`, add the head bootstrap
before first paint, and render the control in the shared header. Take before and after
screenshots in both themes before merging.
