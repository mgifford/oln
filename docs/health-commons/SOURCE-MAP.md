# Health commons source map

This is a discussion diagram about source relationships, not a claim that the sources agree or
that any organisation has adopted a recommendation. “Cited by” and “informs” do not mean
endorsement, independent confirmation or impact. The pending source records are listed by
their record id; no new record is public until a person approves listing.

```mermaid
flowchart TD
  accTitle: How health commons sources inform reusable learning
  accDescr: OpenUK and Apperta inform DHCF. Drupal is a separate comparison. OLN records sources and limits; OCC applies them to health software assessment.
  U["OpenUK NHS guidance"] -->|Cited by| L["DHCF landscape"]
  A["Apperta coPHR blueprint"] -->|Cited by| L
  B["Apperta custodian model"] -->|Described in| C["DHCF custodians"]
  L --> K["OLN source records and limits"]
  C --> K
  G["Drupal governance and credit"] -->|Comparison| K
  E["Public EHRCON24 material"] --> K
  K --> O["OCC software assessment"]
  K --> N["Other open source communities"]
```

**Text equivalent.** OpenUK’s NHS guidance (`openuk-open-digital-approach-nhs`) and
Apperta’s coPHR blueprint (`apperta-coproduction-personal-health-record`) are cited by the
DHCF Digital Health Landscape (`dhcf-digital-health-landscape`). Apperta’s 2016 custodian
model (`apperta-custodian-model`) is described in DHCF’s custodians report
(`dhcf-role-of-custodians`). Drupal’s community initiative and contribution-credit pages are
a separate comparison (`drupal-apperta-contribution-credit-is-not-authority`). OLN keeps
source claims, proposed rights and limitations distinct; OCC is the place to apply them to a
software assessment. The DHCF manifesto is a further framing source, and the original
Burnett et al. study is checked separately in
`dhcf-manifesto-missing-information-denominator`.

The DHCF library lists the video series “EHRCON24: the video library” separately at
<https://dhcf.eu/publications/>. `dhcf-ehrcon24-video-library` records that index, including
the lack of transcripts or timestamps. `ehrcon25-public-materials` is a partial inventory:
the official old programme URL redirects to a wrap-up post, and one participant slide PDF
plus recording is documented separately. `ehrcon26-public-materials` records the official
event page and programme, its six featured talks, playlist and missing transcript/timestamp
index. These are year-specific material inventories, not evidence of attendance, truth or
endorsement.
