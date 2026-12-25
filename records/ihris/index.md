# iHRIS

- Record: `ihris`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-10
- Updated: 2026-12-10
- Licence: LGPL-3.0
- AI assistance: Claude Code (Claude): read the licence file and README from a shallow clone, the DPG registry API and page where one exists, and the project home page at the maintainer's request, starting from the Open Care Commons software catalogue, and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/ihris/>

## Summary

Open-source health workforce information system software, developed by IntraHealth International since 2005 with USAID support, used to plan, manage, regulate and train the health workforce. The current version, iHRIS 5, is built on HL7 FHIR and is licensed LGPL-3.0. The Digital Public Goods registry lists it as a DPG from January 2023 with an expiry date of 13 January 2027. The website the registry gives for iHRIS failed TLS certificate checks when read.

## Notes

What it is. The Global Communities page describes iHRIS as free, open-source health workforce software developed by its partner IntraHealth International, beginning in 2005 with support from USAID, designed for ministries of health, professional health councils and similar organisations, and used in more than 30 countries. It says iHRIS 5 is based on FHIR, can connect to dashboards such as DHIS2, and uses Kibana for dashboards. The repository README points to documentation on GitHub Pages and three installation routes: Ansible, Docker and manual.

Licence and status. The LICENSE file is the GNU LGPL version 3 text. The DPG registry records LGPL-3.0, IntraHealth as owner, DPG since 13 January 2023 and an expiry date of 13 January 2027, so its status is current but due for renewal within weeks of this reading; the page's application log shows that the registry created a refresher application on 14 November 2026. It records FHIR as its open standard and 20 deployment countries.

Reading notes. The registry's website for iHRIS, www.ihris.org, and ihris.org both failed TLS certificate verification on 2026-12-10, so the registry's link does not currently lead to a trustworthy page; the Global Communities page and the GitHub documentation were reachable. The two counts, more than 30 countries and 20 in the registry, are self-reported. The Global Communities page says the iHRIS software 'is made available under the GPL V3 license', which differs from the LGPL version 3 file in the repository and from the registry. This record follows the licence file. The Open Care Commons catalogue marked the licence as not verified from an upstream file; the file read here confirms LGPL-3.0 for this repository.

## Claims

### The iHRIS repository (iHRIS/iHRIS) is licensed under the GNU LGPL version 3.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The Digital Public Goods registry lists iHRIS as a DPG from 13 January 2023 with an expiry date of 13 January 2027.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [iHRIS/iHRIS](<https://github.com/iHRIS/iHRIS>)
  - The iHRIS repository; the README links documentation and Ansible, Docker and manual installation.
  - Revision: Commit f196157 (2026-11-16), master; checked 2026-12-10
- [iHRIS LICENSE](<https://raw.githubusercontent.com/iHRIS/iHRIS/master/LICENSE>)
  - The GNU Lesser General Public License version 3 text, 165 lines.
  - Revision: master at commit f196157; checked 2026-12-10
- [iHRIS \| Digital Public Goods Alliance](<https://www.digitalpublicgoods.net/r/ihris>)
  - Status DPG; DPG since 13 January 2023; expiry 13 January 2027; licence LGPL-3.0; owner IntraHealth; FHIR listed as its open standard; 20 deployment countries in the API record; website given as https://www.ihris.org/.
  - Revision: Registry page and API record; checked 2026-12-10
- [iHRIS - Global Communities](<https://globalcommunities.org/ihris/>)
  - Global Communities' description: developed by its partner IntraHealth International since 2005 with USAID support; used in more than 30 countries (self-reported); iHRIS 5 based on FHIR with Kibana dashboards. It states the software is made available under the GPL V3 license, which differs from the repository's LGPL version 3 file.
  - Revision: Checked 2026-12-10
- [OCC software catalogue](<https://github.com/mgifford/occ/blob/main/data/software.json>)
  - Lists iHRIS as LGPL-3.0 with the note that the licence was not verified from an upstream licence file at its snapshot. The file read here confirms LGPL-3.0.
  - Revision: Commit 02f6cb3 (2026-12-09); checked 2026-12-10

## Related records

- [dpg-registry-health](<https://mgifford.github.io/oln/records/dpg-registry-health/>)
- [health-clinical-systems](<https://mgifford.github.io/oln/records/health-clinical-systems/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [dhis2](<https://mgifford.github.io/oln/records/dhis2/>)

## Next steps

Check from a browser whether ihris.org has a valid certificate and, if not, tell the steward and the DPGA. Ask IntraHealth or Global Communities to reconcile the GPL V3 statement with the LGPL licence file. Recheck the registry after 13 January 2027 for renewal.

## Cite this record

Mike Gifford. "iHRIS." Mike Gifford \| Open Learning Network, 2026-12-10. https://mgifford.github.io/oln/records/ihris/

Stable identifier: `ihris`
