# Global Digital Health Forum Knowledge Hub: what the collection publishes and how OLN connects to it

- Record: `gdhf-knowledge-hub-overview`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-16
- Updated: 2026-12-16
- AI processing: unknown
- Redistribution: unknown
- AI assistance: DeepSeek Harness (deepseek-flash): drafted the record from public GDHF interfaces observed on 2026-12-16; did not verify the sessions or approve the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/gdhf-knowledge-hub-overview/>

## Summary

The Global Digital Health Forum (GDHF) Knowledge Hub is the forum's own collection of selected GDHF 2026 sessions. On 2026-12-16 it published 94 session entries through a JavaScript metadata array: stable entry ids with fragment links, session date and format, themes, topic tags, regions, speakers, an organizer summary, takeaways, open questions, and transcript links for most entries. It published no individual session page paths, no per-entry modification date, no documented JSON API, feed or MCP service, and no licence statement. OLN registers it as an external collection, links to entries and transcripts, and records limited metadata and content hashes. It does not mirror the organizer summaries.

## Notes

What was checked. The Knowledge Hub page, its robots.txt, sitemap.xml, llms.txt and js/knowledge-hub-data.js were read on 2026-12-16. The metadata file assigns a JSON array to window.KH\_ENTRIES. The array held 94 objects. Each had an id, title, date, format, themes, topic tags, regions, speakers, summary, takeaways and questions; most had a transcript link; none had a recording link. The Hub page describes entries as summarised from the session transcript, and its transcript link calls the transcript an unedited automatic transcript that may contain errors. Whether AI was used to produce the organizer summaries is not stated.

What the collection does not publish. No individual session page path: a session is reached by a fragment such as \#s-\<id\> on the Knowledge Hub page. No per-entry publication or modification date. No RSS or Atom feed and no JSON-LD on the Hub page. The sitemap lists site pages, not the 94 sessions, and llms.txt lists pages rather than sessions. The response header sends content-signal: search=yes, ai-input=yes, ai-train=no, which is a signal rather than a licence. No licence or reuse statement was found.

How OLN uses it. config/collections.json records the collection, its discovery adapter, reuse status and limits. Discovery reads the metadata array and stores a small entry index with content hashes; it does not download transcripts or PDFs. Records can name the collection directly, or inherit membership through the gdhf-2026 event. The collection metadata is published at /collections/gdhf-knowledge-hub.html and collections.json, and MCP clients can use list\_collections and a collection filter.

What this is not. It is not an assessment of the sessions, their accuracy or their relevance. It does not copy the organizer summaries, takeaways or questions, and it does not treat the organiser as having approved OLN's use or interpretation. GDHF remains the authoritative source for its conference material.

## Claims

### The Knowledge Hub publishes its session entries in js/knowledge-hub-data.js as a JavaScript array assigned to window.KH\_ENTRIES.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 2026-12-16 no documented JSON API, feed, sitemap entry or MCP endpoint for individual session entries was found; the Hub uses fragment links on one page.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### No licence or reuse statement was found on the Knowledge Hub page, and the site sends content-signal: search=yes, ai-input=yes, ai-train=no.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [GDHF Knowledge Hub](<https://www.gdhf.digital/knowledge-hub>)
  - The collection page. It says selected Forum sessions are captured and shared, and describes entries as summarised from the session transcript.
  - Revision: Read 2026-12-16
- [GDHF Knowledge Hub session metadata (window.KH\_ENTRIES)](<https://www.gdhf.digital/js/knowledge-hub-data.js>)
  - The structured session metadata: 94 entries on 2026-12-16. Read as a JSON array, not evaluated as JavaScript.
  - Revision: content-sha256:b60fbe2023be7714
- [GDHF llms.txt](<https://www.gdhf.digital/llms.txt>)
  - Lists the site pages and short descriptions, not the individual sessions.
  - Revision: Read 2026-12-16
- [GDHF robots.txt](<https://www.gdhf.digital/robots.txt>)
  - Allows crawling except /\_partials/ and declares the sitemap.
  - Revision: Read 2026-12-16
- [GDHF sitemap](<https://www.gdhf.digital/sitemap.xml>)
  - Lists site pages, not the individual session entries.
  - Revision: Read 2026-12-16

## Related records

- [gdhf-2026-overview](<https://mgifford.github.io/oln/records/gdhf-2026-overview/>)
- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [gdhf-2026-open-models-panel](<https://mgifford.github.io/oln/records/gdhf-2026-open-models-panel/>)
- [gdhf-2026-ohs-foundation-session](<https://mgifford.github.io/oln/records/gdhf-2026-ohs-foundation-session/>)
- [gdhf-2026-data-sovereignty-panel](<https://mgifford.github.io/oln/records/gdhf-2026-data-sovereignty-panel/>)
- [gdhf-2026-who-pays-digital-health](<https://mgifford.github.io/oln/records/gdhf-2026-who-pays-digital-health/>)
- [gdhf-2026-malawi-digital-health-ownership](<https://mgifford.github.io/oln/records/gdhf-2026-malawi-digital-health-ownership/>)
- [gdhf-2026-people-centred-ai-government](<https://mgifford.github.io/oln/records/gdhf-2026-people-centred-ai-government/>)
- [gdhf-2026-fhir-adoption-lmics](<https://mgifford.github.io/oln/records/gdhf-2026-fhir-adoption-lmics/>)
- [gdhf-2026-digital-health-wallets](<https://mgifford.github.io/oln/records/gdhf-2026-digital-health-wallets/>)

## Next steps

A person should review the collection metadata, confirm reuse and licence terms, and decide whether any organizer summaries may be cited or quoted. Review the pending session records and proposed relations.

## Cite this record

Mike Gifford. "Global Digital Health Forum Knowledge Hub: what the collection publishes and how OLN connects to it." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/gdhf-knowledge-hub-overview/

Stable identifier: `gdhf-knowledge-hub-overview`
