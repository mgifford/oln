# DHIS2

- Record: `dhis2`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-10
- Updated: 2026-12-10
- Licence: BSD-3-Clause
- AI assistance: Claude Code (Claude): read the licence file and README from a shallow clone, the DPG registry API and page where one exists, and the project home page at the maintainer's request, starting from the Open Care Commons software catalogue, and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/dhis2/>

## Summary

An open-source platform for collecting, managing, analysing and sharing aggregate and individual data, used mainly for health information systems, developed by the HISP network led by the HISP Centre at the University of Oslo. The core is licensed BSD-3-Clause. The Digital Public Goods registry has listed it as a DPG since November 2020, last evaluated in January 2025, and DHIS2 says it has been adopted in more than 80 countries.

## Notes

What it is. The README describes DHIS2 as a flexible information system for data capture, management, validation, analytics and visualisation, with capture through web browsers, Android devices, Java feature phones and SMS. The home page describes the HISP network, the HISP Centre at the University of Oslo and local HISP groups in Africa, Asia, the Middle East and the Americas, and says DHIS2 has been adopted as a locally owned information system in more than 80 countries; it also covers logistics and education. DHIS2 appears in many of this node's records but had no record of its own until now.

Licence and status. The LICENSE file is the BSD 3-Clause text with copyright 2004-2025 University of Oslo. The DPG registry records BSD-3-Clause, the HISP Centre, University of Oslo as owner, DPG since 30 November 2020 and a decision date of 22 January 2025, with no expiry date shown, and lists 70 deployment countries and open standards including FHIR, ICD-10, ICD-11, LOINC, SNOMED CT, ADX and mCSD. The most recent entry in the page's application log is a first-level review submitted on 15 January 2026. This node's DPG registry record notes that DHIS2 is missing from the registry's Health sector tag, and that it is one of many health DPGs with a blank Date of Expiry although the review policy describes a listing as valid for one year.

Reading notes. The country counts differ by source: 70 in the registry and more than 80 on the home page, both self-reported. The registry's standards list records what the steward declared, not tested conformance. The README warns that its Docker Compose file is not for production.

## Claims

### DHIS2's core repository is licensed under the BSD 3-Clause licence, copyright University of Oslo.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The Digital Public Goods registry lists DHIS2 as a DPG since 30 November 2020, last evaluated 22 January 2025, with no expiry date shown.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [dhis2/dhis2-core](<https://github.com/dhis2/dhis2-core>)
  - The DHIS2 core repository: data capture through web, Android, feature phones and SMS; documentation, demo and community links; open source under the BSD 3-Clause licence; a development-only Docker Compose file.
  - Revision: Commit 29b05cd (2026-12-10), master; checked 2026-12-10
- [dhis2-core LICENSE](<https://raw.githubusercontent.com/dhis2/dhis2-core/master/LICENSE>)
  - The BSD 3-Clause License, copyright 2004-2025 University of Oslo.
  - Revision: master at commit 29b05cd; checked 2026-12-10
- [DHIS2 \| Digital Public Goods Alliance](<https://www.digitalpublicgoods.net/r/dhis2>)
  - Status DPG; DPG since 30 November 2020; last evaluated 22 January 2025; licence BSD-3-Clause; owner HISP Centre, University of Oslo; 70 deployment countries and declared open standards including FHIR, ICD-10, ICD-11, LOINC, SNOMED CT, ADX and mCSD in the API record; no expiry date shown.
  - Revision: Registry page and API record; checked 2026-12-10
- [DHIS2](<https://dhis2.org/>)
  - The HISP Centre's description: developed by the HISP network; adopted in more than 80 countries (self-reported); used for health, logistics and education data.
  - Revision: Checked 2026-12-10
- [OCC software catalogue](<https://github.com/mgifford/occ/blob/main/data/software.json>)
  - Lists DHIS2 as BSD-3-Clause and OCC's initial aggregate-reporting reference, not executed in the OCC environment. The licence matches the file read here.
  - Revision: Commit 02f6cb3 (2026-12-09); checked 2026-12-10

## Related records

- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)
- [health-clinical-systems](<https://mgifford.github.io/oln/records/health-clinical-systems/>)
- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [openimis](<https://mgifford.github.io/oln/records/openimis/>)
- [ihris](<https://mgifford.github.io/oln/records/ihris/>)

## Next steps

Record which FHIR and ADX capabilities a current DHIS2 release actually implements, and link the many records that mention DHIS2 to this one.

## Cite this record

Mike Gifford. "DHIS2." Mike Gifford \| Open Learning Network, 2026-12-10. https://mgifford.github.io/oln/records/dhis2/

Stable identifier: `dhis2`
