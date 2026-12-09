# Accessibility policy

This is OLN's accessibility policy for its own public pages and authoring surfaces. It is a
target and a way of working, not a conformance claim.

## Target

- **WCAG 2.2 Level AA** is the baseline design and implementation target for public web pages.
- Applicable **Level AAA** success criteria are actively pursued where practical, with their
  exceptions and conditions assessed honestly.
- WCAG conformance is a foundation, not the upper limit. Accessibility also includes usability,
  inclusive design, personalization and research involving disabled people.
- Authoring interfaces, and systems that generate content, should apply the principles of
  **ATAG 2.0**.
- Sustainability work draws on the **W3C Web Sustainability Guidelines**.

WCAG 2.2 builds on WCAG 2.1 and WCAG 2.0. They are not competing standards. Success Criterion
4.1.1 Parsing was removed in WCAG 2.2 and is obsolete for HTML and XML content under the earlier
versions.

## What we implement

The shared styles and templates aim to provide:

- text contrast that meets Level AA, with the enhanced 7:1 target for normal text where the
  palette allows it;
- strong, visible focus indicators that are not obscured by sticky headers or overlapping
  controls;
- interaction targets of at least 44 by 44 CSS pixels for primary controls;
- link text that makes sense without relying on the surrounding sentence;
- descriptive section headings and a logical heading order;
- comfortable reading widths and spacing;
- support for browser zoom, text resizing and 320 CSS pixel reflow;
- reduced-motion handling, with no decorative animation;
- native HTML before JavaScript, and progressive enhancement where JavaScript is used;
- light mode, dark mode and forced-colours support, with no colour-only status;
- a System/Light/Dark theme control with a visible label, save/reset feedback, and a real
  reset to the device setting;
- error prevention and clear recovery where a form can fail.

## Level AAA criteria we pursue

The following criteria are considered where they apply. They are not all met on every page, and
some may not apply to this site.

- **1.4.6 Contrast (Enhanced):** 7:1 for normal text and 4.5:1 for large text, subject to the
  criterion's exceptions.
- **1.4.8 Visual Presentation:** reading width, line spacing and user control over presentation.
  Users can already resize text and zoom; we do not override their browser settings.
- **2.3.3 Animation from Interactions:** no decorative animation; motion is not required to use
  the site.
- **2.4.9 Link Purpose (Link Only):** links are written to make sense from their own text.
- **2.4.10 Section Headings:** sections are organised under headings.
- **2.4.12 Focus Not Obscured (Enhanced)** and **2.4.13 Focus Appearance:** focus is visible,
  contrasting and not hidden behind other content.
- **2.5.5 Target Size (Enhanced):** primary controls aim for 44 by 44 CSS pixels.
- **3.3.6 Error Prevention (All):** destructive or irreversible actions are avoided; forms
  provide a way to check and correct input.

## Personalisation

The only site-specific preference is the colour theme: System, Light or Dark. It is saved in
this browser on this device, is not sent anywhere, and is not used to infer a disability. System
follows the device setting and removes the saved override, so it is also the reset. The control
has a visible label, a status message for save, reset and storage failure, and a visible warning
when the browser refuses to store the choice. Every theme is checked for contrast, focus,
forced-colours behaviour and print output.

## Evidence and claims

We keep these categories separate:

- the **target** (WCAG 2.2 AA, with AAA pursued);
- the **individual success criteria assessed**;
- **observed test results**;
- **known failures**;
- **untested areas**; and
- any **formal conformance claim**.

Automated tools such as axe, AccessLint or a browser smoke test are evidence about specific
checks. They are not proof of full WCAG conformance. Manual keyboard, screen-reader, zoom,
text-resize and forced-colours testing is also required. Testing with disabled people is the
strongest evidence and is not replaced by any automated run.

A screen-media axe scan does not activate `@media print`, so print is checked separately with
`scripts/axe_print.py`, which emulates print media through the browser's DevTools Protocol. On
2026-12-09 that check found no violations on six pages in light, dark and system-dark print,
after the print token fix; the pre-fix build had 1,412 contrast failures in the same check.

The current test results and known gaps are recorded in `docs/STATUS.md` in the repository. We do not claim
site-wide AAA conformance, full WCAG conformance, ATAG conformance or Web Sustainability
Guidelines conformance.

## Authoring surfaces

For interfaces that let people create or edit content, and for systems that generate content, we
apply ATAG 2.0 principles: accessible authoring interfaces, accessible content production, and
support for authors to create accessible output. We do not claim ATAG conformance.

## Sustainability

The site is static, ships local assets, avoids third-party scripts and keeps JavaScript small.
The Web Sustainability Guidelines inform decisions about page weight, requests, caching and
longevity. Sustainability is considered alongside accessibility, not traded against it.

## Reporting a barrier

Use the [contribution route](contribute.html) to report an accessibility barrier. Include the
page, the task you were trying to complete, the browser or assistive technology, and what
happened. A report is a contribution to review, not an automatic conformance finding.
