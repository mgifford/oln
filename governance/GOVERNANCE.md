# Node governance

This node owns its knowledge and chooses its peers independently. Contributions are
proposals until a maintainer reviews them: public availability does not imply permission to
redistribute source content.

## Ownership

`config/ownership.json` records which files are shared software and which belong to this
node. Shared software must not contain this node's identity, domain or opinions.

## Accessibility

Public pages target WCAG 2.2 Level AA and actively pursue applicable Level AAA criteria.
Accessibility also includes usability, inclusive design, personalisation and research with
disabled people. Authoring interfaces and content-generating systems should apply ATAG 2.0
principles, and sustainability work draws on the W3C Web Sustainability Guidelines. WCAG 2.2
builds on 2.1 and 2.0; they are not competing standards. Automated checks are evidence about
specific criteria, never a conformance claim. The full policy is in `docs/ACCESSIBILITY.md`; the public page is `/accessibility.html`.

## Contribution and review

- Contributions arrive through the public issue form. Do not submit private, confidential
  or personal information; issues are public.
- A record is published only when `visibility` is `public` and `review_status` is
  `approved`. The reviewer records the decision in `review_history`, naming themselves.
- A **listing** is a record approved for public discovery before a full human review. Publish
  it with `approve <id> --needs-review`. The page says "Not yet reviewed" and the exported
  record carries `needs_review: true`. Listing is a normal public state, not a draft, a queue
  failure or a debt. Full human review is optional; the library does not need a review count
  to reach zero (ADR 0027).
- To record a **human-reviewed** record, a person checks that the source is real and
  reachable, the summary matches what the source says, the licence and redistribution position
  are known, the AI processing permission is known, and nothing private is included. Approving
  the record again without the flag appends that decision to `review_history` and clears the
  label; the content does not change. Review is not verification.
- A review decision may cover a batch: one `approve` call can publish several records or apply
  several staged updates, and the note records what the batch was. Batching does not make
  `needs_review` mean anything weaker; it still says no full human review is recorded.
- `python3 scripts/oln.py approve` refuses records that fail validation, are not public, or
  have no summary. `approve`, `reject` and `review-source` also refuse to run until
  `--reviewer` or `$OLN_REVIEWER` names the person deciding.

## Published content is immutable between reviews

An approved record is the published version. It is not rewritten by an import, a draft or a
script: a change is staged in `knowledge/updates/`, reviewed, and applied as a decision that
appends to `review_history`. A staged update that no longer matches the record it was
prepared against returns to review rather than being applied.

Editorial workflow state — "edit the auto-generated summary", "needs a rewrite" — is not
public content. It belongs in the review queue or the `summary_status` field, never in
`next_steps` or `summary`.

## Evidence

- Publication approval is not verification. `review_status` records that a person allowed the
  text to be published; `verification` records how far the claim was checked. Never describe a
  record as verified because it was approved.
- A record above `unverified` needs evidence and a note stating what was and was not checked.
  Name the limitation even when it weakens the record.
- Evidence types are a closed list. Do not invent a type to avoid deciding what kind of
  evidence you have.
- Keep each source's position separate. Do not merge positions into a single conclusion.
- Never fabricate evidence, dates, authors, licences or verification status. Absent
  metadata is recorded as absent.
- Automated tool output is candidate evidence, never a conformance verdict. Record tool
  and version when reporting an experiment.
- Lived experience is recorded as lived experience. Professional assessment is recorded as
  professional assessment. Neither is simulated.

## Questions, experiments and reflection

- A question's `question_status` is a claim about the question, not about the certainty of any
  answer. Answering one requires an experiment or evidence, not a change of label.
- An experiment records what was expected before what was observed, and states its
  limitations. A result of `supported` means the observation matched the hypothesis under the
  recorded method; it does not mean the wider claim is true.
- Reflection is an inventory. Do not present a reflection digest as a finding, and do not let
  activity — records added, sources checked — stand in for learning.

## Disagreement

Preserve disagreement rather than manufacturing consensus. Use the `relationship` field to
say whether a record agrees, extends, increases specificity, varies by context, contradicts
or is unresolved. An unresolved question may be published as a question; it must not be
dressed as a finding.

## Not a sales channel

This node shares learning, not business development material.

- Records cite independent, open or standards sources. Do not link vendor sales pages,
  product demos, pricing, or company marketing blogs.
- Commercial and proprietary systems may be referenced only through independent evidence:
  oversight reports, audits, peer-reviewed research or public procurement notices.
- Never record contacts, customer or prospect names, relationship history, pipeline,
  pricing, bids, or RFP/RFI response material. Those belong in private business systems,
  not here.
- A link to an open-source project's own site is fine. A link to a company selling the
  product is not.
- This node does not link to X (Twitter), Grok or Grokipedia. The validator rejects a record
  containing one, the importer skips it, and `promote` refuses a draft whose sources include
  one. The ban is a validation rule, not a matter of remembering.

Automated checks warn about email addresses and phone numbers in public fields, and
`promote` refuses a draft whose public text contains them. Those checks catch accidents,
not judgement: the reviewer is responsible for the rule above.

## Audiences

Scopes are `public`, `team` and `private`, and the build includes a record only in an audience
at or above its scope. Only the public build writes to `site/` and produces a federation
manifest. A team or private build belongs in `local/build/`, never in this repository's
published directory.

A non-public record must not be committed to this public repository, because the repository
is the boundary and the build filter is not. A team node keeps its knowledge in a private
repository and runs the same code there.

## Privacy

This repository is public. Private collections belong in a separate repository or in
`local/`, which is gitignored. Public-export filtering is an additional safeguard, not a
confidentiality boundary: anything committed here should be assumed publishable. Do not
publish participant identities or identifiable data without documented consent.

## Screenshots and images

- A screenshot must have alt text that says what it shows, not "screenshot". `attach`
  refuses an image without it.
- Never publish identifiable patients, clients, participants or colleagues without
  documented consent. Crop, blur or do not publish.
- Conference slides are usually the speaker's copyright. Photograph or attach only what you
  have permission to share, and credit the source in the caption.
- Review every image for incidental personal data before approval: names in a header bar, a
  browser profile, a notification, a patient banner.
- Images live in `media/`, are served from the node's own site, and are never fetched from a
  third party at page load. The build copies only images that a published record references.
- `attach` removes EXIF, XMP, IPTC and text metadata (location, device, capture time) from JPEG
  and PNG before the file is stored. It refuses a JPEG that EXIF rotates and a WebP carrying
  metadata: save a clean copy and attach that. Visible content still needs review.
- Text recognised from a photograph is a draft, not a quotation. Check it against the slide
  before repeating it, and treat any name it picked up as personal data.

## Licensing

Software is AGPL-3.0-only; records, annotations and compiled descriptions are CC-BY-SA-4.0.
The content licence covers original text only. Linked sources keep their own licences, and the
licence grants no right to copy or quote their content.

Publish links and original annotations by default. Do not copy source content whose licence
does not permit redistribution. A record's `licence` field describes the described content,
not this repository.

## AI processing

There is no AI provider yet. `ai_processing` records whether a record may be sent to one.
When a provider is added, `deny` must be enforced before any request, and generated text
must be labelled as generated. AI output never approves, publishes or settles a
disagreement.

## Tracked sources

A registered source is not automatically trusted or endorsed. Detecting a new revision is
not the same as reviewing it: the reviewed revision is recorded separately, and a change
creates a review task rather than a record. Nothing is imported, quoted or summarised
automatically, and a source's licence is recorded at review time rather than assumed.

## AI assistance

- A model may draft a record, a summary or an analysis. A person reviews and approves it.
- Disclose the assistance in `assisted_by` on the record: tool, model and role. The page shows
  it as "AI-assisted".
- A model must not supply evidence, invent a source, claim verification, or approve a record.
- Approval still means a person published the text; it does not mean the text is verified.
- `ai_processing` on a record remains a permission for future runtime use. No runtime AI is
  configured (`ai.provider: none`).

## Terminology

- Use **Indigenous** in this node's own words. Name the specific Nation or community when known.
- Never use "Eskimo"; use Inuit, and Inuktut or Inuktitut for the language.
- "Tribal" is acceptable for US Tribal Nations as legal or political entities, not as a general
  descriptor. "Indian" stays inside official names and quotations.
- Quote a source's title as its author wrote it, and write positions in our own words. See
  `docs/TERMINOLOGY.md`.

## Federation

- Import is a proposal. A received record is pending until a maintainer here approves it; a
  peer's approval does not transfer.
- Provenance is recorded and never overwritten: peer, record id, revision and import date.
- Annotations are local. Do not edit the originating node's text, and do not import its
  annotations as if they were ours; they arrive as readings attributed to that node.
- A difference between readings is tracked with `reconciliation`: `open` while it is being
  worked through, then `converged` or `accepted-divergence` with a note. Do not leave a
  difference open indefinitely merely because it is uncomfortable, and do not mark one
  converged without saying what changed.
- A bundle's hash detects corruption, not a malicious sender; review what you import.
- Unsubscribing removes only that peer's records. It does not touch local knowledge.


Peers are opt-in and independently chosen. Nothing is inherited from an upstream template.
A registered source or peer is not automatically trusted or endorsed. Imported material
keeps its provenance, and a peer's annotation never overwrites another community's.

## Retention

`review_history` is append-only. Corrections are recorded as new entries rather than by
editing past decisions. Removing a published record is a governance decision, not a
cleanup task.

## Upstream

Prefer contributing an improvement to the original project over a private workaround.
Where this node diverges deliberately, record why and what would remove the divergence.
