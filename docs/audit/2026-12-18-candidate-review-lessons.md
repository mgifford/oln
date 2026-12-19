# Lessons learned: screening candidate links, 2026-12-18

Two unranked lists arrived on 18 December: 16 links about AI, civic data, health and
governance, then 23 accessibility links. They produced 29 pending records covering 32 of
the 39 links. One link was already recorded (`gooey.ai`) and six were not recorded. The
decisions and limits are in the [first report](../../reports/candidate-review-2026-12-18.md)
and the [accessibility report](../../reports/candidate-review-2026-12-18-accessibility.md);
the second batch is [pull request 148](https://github.com/mgifford/oln/pull/148).

No record was approved. All 29 are `visibility: public`, `review_status: pending` and
`verification: unverified`. `validate` had 0 errors and the same 2 pre-existing terminology
warnings; 657 tests passed; the source URLs checked by `check-links` returned success.

## A link is a candidate, not a source

Both lists mixed useful guidance with pages that do not meet OLN's source rules. Amazon
Ergo was a product announcement with its own benchmarks; Accessibility Arabia sells audits
and remediation; Practical Accessibility is a paid course landing page; AudioM is a
proprietary map viewer's product page; Deque University's resources page is a vendor hub;
and the CivicActions Slack link needs a workspace sign-in.

**Rule:** a live link is not yet evidence. Read the page and ask whether it is independent,
open or a standards source, and whether it is selling the thing described. Say no in the
review report when it is not. `accessibilityarabia.com`, `practical-accessibility.today`,
`audiom.net`, `dequeuniversity.com/resources/` and the Slack link were not recorded.

**Guard:** each report has a "not recorded" section with the reason, so a future reviewer
can distinguish rejection from an oversight. A vendor page may still point to research
worth a separate record; AudioM's linked publications were not read.

## Check the address before naming a record

`github.com/dcgoodwin2112/opendata-agent-check` now redirects to `portalscope`, while the
command and package remain `opendata-agent-check`. `otari.ai` redirects to a Mozilla AI
product page; the canonical open-source source is `github.com/mozilla-ai/otari`.

**Rule:** follow the redirect before choosing an id or a source URL. Name the record for
the current identity, cite the repository or document that actually holds the material,
and mention the submitted address if it moved. Do not create a second record for the alias.

**Guard:** both reports map the old URL to its record; the PortalScope summary keeps the
old package name next to the repository name.

## Let a source disagree with itself

AI Potluck's Gap Map was 1,351 scored projects on the home page, more than 60,000 in the
v0.2 post and 88,427 on the roadmap; its partner counts were 19 and 24, and the v0.3 and
v0.4 dates differed between the post and the roadmap. Jurisdictional's skill page said
changes appear in real time while its About and developer pages said contributions are
reviewed before they publish.

**Rule:** read more than the landing page. Keep each page's statement in its own claim,
with the date and URL it came from, and leave the conflict visible. Do not pick the more
convenient number or quietly merge them. Put the question in `next_steps`.

**Guard:** the AI Potluck and Jurisdictional records name the competing figures and pages;
their evidence is dated 2026-12-18, when the conflict was seen.

## One project can arrive as several links

The System Color Study was submitted as an article and a separate interactive study; d.INO
arrived as the project page and a Substack essay; AI Potluck arrived as a home page, a
roadmap and a Current AI release post. They became one record each, with separate source
positions. The opposite also happened: one link could point at an existing record.

**Rule:** make one record when the links describe one project and one question. Keep the
per-source positions, not one merged summary. If a link is already covered, do not make a
duplicate; say where it is covered.

**Guard:** 39 links produced 29 records covering 32 links; the remaining seven were one
existing record and six rejections. The reports show which link maps to which record.

## HTTP 200 is not the same as reading the page

The Fedora policy URL returned HTTP 200 but the body was an Anubis proof-of-work challenge;
no policy text was read or quoted. The NDIA and APLN pages returned 403 or connection
errors to direct automated requests, although `web_fetch` returned their text. The Slack
link redirected to sign-in. `check-links` reported the Fedora URL as reachable because the
status was 200.

**Rule:** confirm that a response is the content before treating it as read. Record
"not read" and the obstacle; do not fill the gap from memory or bypass a refusal. A link-check
success says the address answered, not that the source was available.

**Guard:** the Fedora source position says it was not read and why; the NDIA and APLN
records say they were read through `web_fetch`; the Slack link was not recorded.

## Quotes must survive links, markup and PDF extraction

On a web page a link can split a sentence, leaving whitespace before a comma in the
extracted text. Across a 115-page STM PDF and a 150-page APLN PDF, spacing inside words
comes from page layout. A quote taken from the rendered screen did not match either
normalised capture until it was trimmed at the link boundary.

**Rule:** compare a quote with the captured source after whitespace normalisation. Prefer a
short phrase that does not cross a link boundary; for a PDF, quote from its extracted text
and say so. Fix the quote, not the source text.

**Guard:** the build session checked each quote against the local captures and found one
mismatch, the missing comma in the STM page byline. No automated guard was added.

## A permission note can limit reuse without limiting reading

The STM guide says permission was confirmed for its example images to appear in the guide,
but not that they may be ingested into AI/LLM tools. The guide's taxonomy and quotations
were read; the permission limit belongs in the record, not in a footnote.

**Rule:** quote the permission note where the material is described. Do not infer a licence
from public access or from "open weights". `licence` stays absent where no licence was
found; an absence is not a prohibition.

**Guard:** the STM record states the AI/LLM limit in its summary, a claim and its notes; it
does not assign a licence to the guide.

## Validation warnings can be identifiers, not contacts

`arXiv 2610.14224` in a `notes` field triggered the contact-details warning: the validator
saw nine digits and called them a phone-like string. The arXiv URL was already in the
sources. Removing the number from the prose fixed the warning without weakening a check.

**Rule:** when a validator flags a false positive, first remove the accidental form from
the field it was never meant to hold. Do not edit the validator to silence a real check.
Put bibliographic identifiers in source metadata where they belong.

**Guard:** none needed; `validate` returned to the two pre-existing warnings.

## What the next candidate review keeps

- Keep a report beside the records: it is the only place the rejected links and the
  redirects are written down.
- Read enough of a source to say what kind of document it is; an unread link is not a
  record.
- Keep conflicts in the data, state what was not checked, and leave the records pending.
  A careful draft is still a draft, not a human review.
