# HAPI FHIR

- Record: `hapi-fhir`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-10
- Updated: 2026-12-10
- Licence: Apache-2.0
- AI assistance: Claude Code (Claude): read the licence file and README from a shallow clone, the DPG registry API and page where one exists, and the project home page at the maintainer's request, starting from the Open Care Commons software catalogue, and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/hapi-fhir/>

## Summary

An open-source Java implementation of the HL7 FHIR standard: client and server libraries and a reference server, licensed Apache-2.0. The home page says it is a product of Smile Digital Health, which offers commercial support. It is not listed in the Digital Public Goods registry, though WHO's DPI-H draft names it among illustrative tools and the OHS Foundation's reference examples use it.

## Notes

What it is. HAPI FHIR is a Java API for HL7 FHIR clients and servers, with documentation at hapifhir.io and a public test server built from HAPI components. The home page describes it as a complete implementation of FHIR in Java and an open community developing software under the Apache Software License 2.0, and says it is a product of Smile Digital Health; the README points to Smile CDR for commercial support. The NOTICE file gives copyright 2015 University Health Network.

Licence and status. The LICENSE.txt file is the Apache License 2.0 text. HAPI FHIR does not appear in the Digital Public Goods registry API. This node's records note that WHO's DPI-H draft lists HAPI FHIR among illustrative open-source tools, and that the OHS Foundation's reference examples include variants of its Player app wired to HAPI FHIR and to Medplum.

Reading notes. A FHIR server library is a building block, not a product with a defined clinical scope; conformance to particular FHIR profiles and versions has to be tested for each deployment. The home page's news section still leads with HAPI FHIR 6.2.0, posted in November 2022, so release status should be read from the repository rather than the home page.

## Claims

### HAPI FHIR's core repository is licensed under the Apache License 2.0, and its home page describes it as a product of Smile Digital Health.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [hapifhir/hapi-fhir](<https://github.com/hapifhir/hapi-fhir>)
  - The repository: 'HAPI FHIR - Java API for HL7 FHIR Clients and Servers', open source under the Apache Software License 2.0, with Smile CDR named for commercial support. NOTICE.txt gives copyright 2015 University Health Network.
  - Revision: Commit 5242353 (2026-12-09), master; checked 2026-12-10
- [hapi-fhir LICENSE.txt](<https://raw.githubusercontent.com/hapifhir/hapi-fhir/master/LICENSE.txt>)
  - The Apache License 2.0 text.
  - Revision: master at commit 5242353; checked 2026-12-10
- [HAPI FHIR - The Open Source FHIR API for Java](<https://hapifhir.io/>)
  - The project's description of itself as a complete Java implementation of FHIR, an open community under Apache 2.0, and a product of Smile Digital Health.
  - Revision: Checked 2026-12-10
- [Digital Public Goods registry API](<https://app.digitalpublicgoods.net/api/v1/dpgs>)
  - Searched on 2026-12-10 by name, alias and source URL: no HAPI FHIR record.
  - Revision: 259 records; checked 2026-12-10
- [OCC software catalogue](<https://github.com/mgifford/occ/blob/main/data/software.json>)
  - Lists HAPI FHIR as Apache-2.0, a candidate exchange implementation, with OCC conformance not evaluated. The licence matches the file read here.
  - Revision: Commit 02f6cb3 (2026-12-09); checked 2026-12-10

## Related records

- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [ohs-foundation-repositories](<https://mgifford.github.io/oln/records/ohs-foundation-repositories/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [medplum](<https://mgifford.github.io/oln/records/medplum/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)

## Next steps

Record which FHIR versions and profiles the current release supports, and compare its governance with that of community-governed FHIR servers.

## Cite this record

Mike Gifford. "HAPI FHIR." Mike Gifford \| Open Learning Network, 2026-12-10. https://mgifford.github.io/oln/records/hapi-fhir/

Stable identifier: `hapi-fhir`
