# Automated checks on the generated site

- Record: `oln-automated-checks-experiment`
- Type: experiment
- Review: human-reviewed
- Verification: partially-verified
- Learning views: research
- Captured: 2026-11-29
- Updated: 2026-12-05
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/oln-automated-checks-experiment/>

## Summary

axe-core reported no violations on four generated pages on 2026-11-29, with the core content present and the skip link working without JavaScript.

## Experiment

- Question: [oln-automated-checks-question](<https://mgifford.github.io/oln/records/oln-automated-checks-question/>)
- Hypothesis: The generated pages produce no axe-core violations under the WCAG 2.0, 2.1, 2.2 A and AA rule sets.
- Method: axe-core 4.10.2 injected into Chromium via Playwright against the locally built site; index, topics/health.html, events/ehrcon26.html and contribute.html; light colour scheme; 2026-11-29.
- Expected: Zero violations; all records present with JavaScript disabled; the skip link moves focus to main.
- Observed: Zero violations on all four pages (41, 31, 31 and 41 rules passing). 34 records rendered with JavaScript disabled. The skip link moved focus to main on every page.
- Limitations: Automated rules only. No keyboard walk, screen reader, forced-colours or participant testing. Four pages were sampled from one build of one commit.
- Result: supported

## Sources and positions

- [axe-core](<https://github.com/dequelabs/axe-core>)
  - The rule engine used, version 4.10.2.

## Related records

- [govstack-compliance-evaluation](<https://mgifford.github.io/oln/records/govstack-compliance-evaluation/>)
- [govstack-compliance-evidence-question](<https://mgifford.github.io/oln/records/govstack-compliance-evidence-question/>)

## Next steps

Repeat after layout changes and add a keyboard trace and a screen reader pass so the limitation is reduced rather than restated.

## Cite this record

Mike Gifford. "Automated checks on the generated site." Mike Gifford \| Open Learning Network, 2026-12-05. https://mgifford.github.io/oln/records/oln-automated-checks-experiment/

Stable identifier: `oln-automated-checks-experiment`
