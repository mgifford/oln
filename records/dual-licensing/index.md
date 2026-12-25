# Dual licensing: a choice of licences is not the same as mixing them

- Record: `dual-licensing`
- Type: lesson
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-07
- Updated: 2026-12-16
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from the maintainer's pointers and the existing Tamanu licence finding; did not read the sources or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/dual-licensing/>

## Summary

Dual licensing offers the same software under two licences, and the user chooses which applies. It is often confused with two other arrangements: different parts of a product under different licences, and source-available licences that restrict production use. Tamanu shows why the distinction matters.

## Notes

Three arrangements are routinely called dual licensing, and only the first is what open-source guidance means by it.

1\. Dual licensing. One copyright holder publishes the same code under two licences, typically a copyleft licence and a commercial one, and a user picks. The OSI education page is the clearest short explanation, and the one to point a reader at.

2\. Combined licensing. Different components carry different licences, and the combination governs what you may do. This is not a choice: the terms attach to the parts. Tamanu is described this way in the GDHF repository inventory: GPL-3.0 for most of it and the Business Source License 1.1 for its core packages, so it is not open source throughout.

3\. Source-available. A licence that publishes source but restricts use, commonly production use, until a change date. The Business Source License is the usual example. Source-available is not open source, however the code is distributed.

The practical question is not which label applies but which terms bind a given deployment: who must be asked, for what, and what obligation follows redistribution. For a product like Tamanu, a reader should start at the product page and the repository's licence files, then ask the vendor which licence applies to their use.

This record is a pointer, not a legal reading. It exists so the Tamanu licence entry has somewhere to send a reader who wants the concept explained.

## Sources and positions

- [What is dual licensing? (Open Source Initiative)](<https://opensource.org/education/whats-dual-licensing>)
  - The primary pointer: the OSI's short explanation of dual licensing as a choice between two licences for the same code. Recommended as the link to offer a reader who asks what dual licensing means.
  - Revision: Linked 2026-12-07; page not read in full here
- [Multi-licensing (Wikipedia)](<https://en.wikipedia.org/wiki/Multi-licensing>)
  - A reference overview of multi-licensing, including dual and tri-licensing arrangements and the distinction from per-component licences. Secondary.
  - Revision: Linked 2026-12-07
- [Dual licensing models explained (FOSSA)](<https://fossa.com/blog/dual-licensing-models-explained/>)
  - A vendor explanation of dual-licensing business models. Secondary, and written by a commercial licence-scanning company.
  - Revision: Linked 2026-12-07
- [Dual licensing in open source software (OpenTap)](<https://blog.opentap.io/dual-licensing-open-source-software>)
  - A company blog explaining why a project might dual license. Secondary, and written by a vendor that uses the model.
  - Revision: Linked 2026-12-07
- [Tamanu (BES)](<https://www.bes.au/products/tamanu/>)
  - The product page for the example used here. It presents Tamanu as a health platform; it is the page a reader should reach when a record names the product, before any licence file.
  - Revision: Linked 2026-12-07

## Related records

- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)
- [gdhf-2026-exhibit-leads](<https://mgifford.github.io/oln/records/gdhf-2026-exhibit-leads/>)
- [terminology-content-licensing](<https://mgifford.github.io/oln/records/terminology-content-licensing/>)

## Next steps

Read the OSI page and record one claim with evidence once it has been read. Then, through staged updates, point the Tamanu mentions in gdhf-2026-open-source-repositories and gdhf-2026-exhibit-leads at this record and at the product page, and label the licence files as licence evidence with the date checked.

## Cite this record

Mike Gifford. "Dual licensing: a choice of licences is not the same as mixing them." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/dual-licensing/

Stable identifier: `dual-licensing`
