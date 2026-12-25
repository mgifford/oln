# Pair axe with a scripted Tab walk

- Record: `practice-pair-axe-with-a-tab-walk`
- Type: practice
- Review: human-reviewed
- Verification: partially-verified
- Learning views: ai, synthesis
- Captured: 2026-12-01
- Updated: 2026-12-01
- AI assistance: DeepSeek Harness (deepseek-flash): Drafted from the owner's reflection; URLs checked; evidence quotes the owner's recorded results.
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/practice-pair-axe-with-a-tab-walk/>

## Summary

Axe reported zero violations on the html2sign-language demo while none of its 24 word triggers could be focused. I now pair an axe run with a scripted Tab walk, because automation and a keyboard pass find different barriers.

## Notes

Before this review I read a green axe result as a statement about the page. On the state review I replayed every demo trigger and also tabbed the page with a script. The replay passed 24 of 24. Axe 4.13.0 reported 0 violations on the index and review pages at 1280 and 375 CSS pixels. The Tab walk found 0 of 24 word triggers focusable, because they are click-only spans.

The two checks answer different questions. Axe asked whether the markup it can see has rule violations. The Tab walk asked whether a keyboard user can reach the demo at all. The second answer was no, and no automated rule in that run could have said so.

## Sources and positions

- [html2sign-language commit 6499424](<https://github.com/mgifford/html2sign-language/commit/64994249e87b699de62f430789adb3065f9f21e6>)
  - The reviewed state of the repository at the 2026-11-12 state review.
  - Revision: 6499424

## Next steps

Give the triggers real button semantics and a tab stop, then keep the Tab walk in the same script as the axe run so a green axe result cannot stand on its own again.

## Cite this record

Mike Gifford. "Pair axe with a scripted Tab walk." Mike Gifford \| Open Learning Network, 2026-12-01. https://mgifford.github.io/oln/records/practice-pair-axe-with-a-tab-walk/

Stable identifier: `practice-pair-axe-with-a-tab-walk`
