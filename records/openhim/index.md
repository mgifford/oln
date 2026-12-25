# OpenHIM (Open Health Information Mediator)

- Record: `openhim`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-10
- Updated: 2026-12-10
- Licence: MPL-2.0
- AI assistance: Claude Code (Claude): read the licence file and README from a shallow clone, the DPG registry API and page where one exists, and the project home page at the maintainer's request, starting from the Open Care Commons software catalogue, and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/openhim/>

## Summary

Open-source middleware that gives a health information exchange a single, secured entry point: client authentication and authorisation, audit logging of every message, and routing to services or mediators that transform and orchestrate requests. It is licensed MPL-2.0 and developed and maintained by Jembi Health Systems, and is used as the interoperability layer in OpenHIE-style architectures. Its core repository was last changed in April 2026, and its README still lists Node.js 14 and 15 with MongoDB 3.6 to 4.2 as the supported versions.

## Notes

What it is. The core README describes OpenHIM as the single entry point into a health information exchange, providing point-of-service client authentication and authorisation, persistence and audit logging of messages, and routing to orchestrators or service providers. The website describes it as a reverse proxy with an administration console and a mediator framework for transforming and orchestrating requests, published under MPL-2.0, developed and maintained by Jembi Health Systems and first developed with UKZN.

Licence and status. The core repository's LICENSE file is the Mozilla Public License 2.0 text. OpenHIM is not itself listed in the Digital Public Goods registry, though Jembi's JeMPI master patient index is a DPG whose registry record mentions OpenHIM. The Open Care Commons exchange note compares OpenHIE with OpenHIM against X-Road, an API gateway and a message broker, and records OpenHIM as MPL-2.0, which matches the file.

Reading notes. The core repository's last commit on the default branch was 15 April 2026, and its README's requirements table still lists Node.js 14 and 15 with MongoDB given as '\>= 3.6 \|\| \<= 4.2', while its development section asks for Node.js 10 or 12 and package.json allows Node.js from 14.20 up to but not including 22. A buyer should ask Jembi which runtime versions are supported in production and what the maintenance plan is.

## Claims

### The OpenHIM core repository is licensed under the Mozilla Public License 2.0 and is developed and maintained by Jembi Health Systems.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### As of 2026-12-10 the OpenHIM core README's requirements table lists Node.js 14 and 15 with MongoDB given as '\>= 3.6 \|\| \<= 4.2', and the repository's last commit on its default branch was on 15 April 2026.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [jembi/openhim-core-js](<https://github.com/jembi/openhim-core-js>)
  - The OpenHIM core: single entry point, client authentication and authorisation, audit logging and routing. The README lists Node.js 14 and 15 with MongoDB 3.6 to 4.2; package.json gives version 8.5.1 and Node.js from 14.20 up to but not including 22.
  - Revision: Commit b62a2e4 (2026-04-15), master; checked 2026-12-10
- [openhim-core-js LICENSE](<https://raw.githubusercontent.com/jembi/openhim-core-js/master/LICENSE>)
  - The Mozilla Public License version 2.0 text.
  - Revision: master at commit b62a2e4; checked 2026-12-10
- [OpenHIM](<https://openhim.org/>)
  - The project's description: middleware to ease interoperability, a reverse proxy with an admin console and mediator framework, MPL-2.0, developed and maintained by Jembi Health Systems, first developed with UKZN.
  - Revision: Checked 2026-12-10
- [Digital Public Goods registry API](<https://app.digitalpublicgoods.net/api/v1/dpgs>)
  - Searched on 2026-12-10: no OpenHIM record; OpenHIM is mentioned within the record for Jembi's JeMPI, which is a DPG.
  - Revision: 259 records; checked 2026-12-10
- [OCC exchange alternatives](<https://github.com/mgifford/occ/blob/main/docs/exchange/alternatives.md>)
  - Compares direct FHIR, X-Road, OpenHIE with OpenHIM, an API gateway and a broker, recording OpenHIM as MPL-2.0 and health-oriented, with routing and mediators.
  - Revision: Commit 02f6cb3 (2026-12-09); checked 2026-12-10

## Related records

- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [govstack-health-infrastructure](<https://mgifford.github.io/oln/records/govstack-health-infrastructure/>)
- [health-standards-map](<https://mgifford.github.io/oln/records/health-standards-map/>)
- [hapi-fhir](<https://mgifford.github.io/oln/records/hapi-fhir/>)

## Next steps

Ask Jembi which Node.js and MongoDB versions are supported in production and what the maintenance plan is, and compare OpenHIM with X-Road using OCC's exchange note.

## Cite this record

Mike Gifford. "OpenHIM (Open Health Information Mediator)." Mike Gifford \| Open Learning Network, 2026-12-10. https://mgifford.github.io/oln/records/openhim/

Stable identifier: `openhim`
