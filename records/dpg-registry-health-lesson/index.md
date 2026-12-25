# Counting health DPGs: a registry's filters are not its contents

- Record: `dpg-registry-health-lesson`
- Type: lesson
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-04
- Updated: 2026-12-04
- AI assistance: DeepSeek Harness (deepseek-flash): ran the snapshot, checked the sources and drafted the lesson
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/dpg-registry-health-lesson/>

## Summary

Answering "which digital public goods are health-related" took three sources that disagreed: the live registry API, the DPGA's own GitHub mirror of it, and the sector and SDG fields inside the records. The count held only after defining health explicitly and reading every detail page, and the exercise showed that a listing date says nothing about whether a review is current.

## Notes

Context. The question was simple: which digital public goods are involved in health, and what has changed on the registry. The registry page turned out to be client-rendered, so the starting point was not the page but the API its front end calls, found by reading the JavaScript bundles. That endpoint returned 259 records; the sitemap independently listed 259 detail pages.

The first surprise was the mirror. The DPGA's own registry JSON on GitHub, the file third-party integrations are pointed at, held 165 records and had not changed since January 2023. It is not wrong so much as abandoned: nothing in it signals that it stopped being updated. A mirror needs a date on its face, or a deprecation notice, or it becomes a trap. Checking the commit history of the file before trusting it is now the first move, not the last.

The second surprise was that the registry's own health signals disagree by a factor of two. Twenty-seven records carry the Health sector tag, 89 list SDG 3, and 74 mark SDG 3 as primary relevance. The tag is not a product type: it includes an AI red-teaming framework and an identity server, while DHIS2, OpenMRS, Bahmni and OpenELIS carry no Health tag at all. A single filter would have been fast and wrong in both directions. The workable definition was narrower and explicit, a product whose purpose is health service delivery, public health or the health system, which gave 60. That number is an editorial judgement and says so wherever it is published.

The third surprise was that "on the registry" does not mean "re-validated". The review policy sets a one-year term, but only 9 of the 60 health products carried a future expiry date; the rest showed none, with last review dates going back to 2022. The field does not distinguish a lapsed renewal from an unset value, so the honest claim is "no expiry recorded", not "expired". Open Health Stack was the clear case: its application log showed an expiry of 28 January 2026 and no review since, while the registry still listed it.

What carried the work. Defining the question before counting; treating the registry's fields as claims to check rather than facts; and verifying a strong finding across all 60 records rather than a sample. The all-records check was cheap, about 60 requests, and it turned a hedge into a pattern: every record reviewed after 11 November 2025 had a future expiry, every blank one was older. A sample of three could not have shown that.

What to do differently. Check the freshness of any mirror first. Decide the inclusion boundary before producing a number, and publish the boundary with it. Treat "listed", "reviewed" and "current" as three different states. And when a published count matters, snapshot the source on a date, keep the raw response, and make the method reproducible, because the registry will change under the next reader.

## Claims

### The registry's health signals disagree: 27 records carry the Health sector tag, 89 list SDG 3, and 74 mark SDG 3 as primary relevance.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPGA's GitHub mirror of the registry holds 165 records and has not been updated since January 2023, while the live API holds 259.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Nine of the 60 health products had a future review expiry on 3 December 2026; the rest showed none, with last reviews as old as October 2022.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [https://app.digitalpublicgoods.net/api/v1/dpgs](<https://app.digitalpublicgoods.net/api/v1/dpgs>)
  - The live registry: 259 records on 3 December 2026, with 27 tagged Health, 89 listing SDG 3 and 74 marking SDG 3 as primary relevance.
- [https://raw.githubusercontent.com/DPGAlliance/dpg-api/main/docs/dpgs/index.json](<https://raw.githubusercontent.com/DPGAlliance/dpg-api/main/docs/dpgs/index.json>)
  - The GitHub mirror: 165 records, last changed January 2023, with no notice that it is no longer maintained.
- [https://github.com/DPGAlliance/dpg-resources/blob/main/docs/dpg-review-policy.md](<https://github.com/DPGAlliance/dpg-resources/blob/main/docs/dpg-review-policy.md>)
  - DPG status is valid for one year from completion of review and must be renewed.
- [https://digitalpublicgoods.net/r/dhis2](<https://digitalpublicgoods.net/r/dhis2>)
  - Reviewed 2025-01-22, no expiry date shown, and no Health sector tag.
- [https://app.digitalpublicgoods.net/a/12111](<https://app.digitalpublicgoods.net/a/12111>)
  - Open Health Stack's application log: expiry 28 January 2026, no renewal review since, still listed.

## Related records

- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)
- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)

## Next steps

Owner: decide whether this lesson stands alone or should be folded into dpg-registry-health. If approved, link the CSV under docs/data/ and consider a short note in the record on how to re-run the snapshot.

## Cite this record

Mike Gifford. "Counting health DPGs: a registry's filters are not its contents." Mike Gifford \| Open Learning Network, 2026-12-04. https://mgifford.github.io/oln/records/dpg-registry-health-lesson/

Stable identifier: `dpg-registry-health-lesson`
