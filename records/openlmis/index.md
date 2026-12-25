# OpenLMIS

- Record: `openlmis`
- Type: project
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-10
- Updated: 2026-12-10
- Licence: AGPL-3.0
- AI assistance: Claude Code (Claude): read the licence file and README from a shallow clone, the DPG registry API and page where one exists, and the project home page at the maintainer's request, starting from the Open Care Commons software catalogue, and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/openlmis/>

## Summary

An open-source electronic logistics management information system for health commodity supply chains in low-resource settings. Its reference distribution, which assembles the published service and UI images with Docker Compose, is licensed AGPL-3.0. Its home page says Gavi and the Global Fund named it a qualified LMIS software solution in 2019. It is not listed in the Digital Public Goods registry.

## Notes

What it is. The home page describes OpenLMIS as an open-source, cloud-based LMIS purpose-built to manage health commodity supply chains, developed through a community-focused initiative for low-resource settings, says it manages the electronic LMIS process at over 10,000 health facilities in 8 geographies across Africa, and gives a Nigerian vaccine logistics example. OpenLMIS v3 is made of separate services and UI modules published as Docker images; the reference distribution repository is the authoritative way to put them together, according to its README.

Licence and status. The reference distribution's LICENSE file is the GNU AGPL version 3 text, and the repository also carries a licence header file. The individual service repositories were not checked. OpenLMIS does not appear in the Digital Public Goods registry API; this node's GDHF repository record also lists it as AGPL-3.0.

Reading notes. The 2019 Gavi and Global Fund qualification, the facility count and the Nigeria figures are the project's own statements and were not checked. The reference distribution's last commit was in October 2026.

## Claims

### The OpenLMIS reference distribution repository is licensed under the GNU AGPL version 3.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [OpenLMIS/openlmis-ref-distro](<https://github.com/OpenLMIS/openlmis-ref-distro>)
  - The OpenLMIS v3+ reference distribution: Docker Compose files that assemble the published OpenLMIS images into a running application, described as authoritative and as a deployment template.
  - Revision: Commit 58fea22 (2026-10-16), master; checked 2026-12-10
- [openlmis-ref-distro LICENSE](<https://raw.githubusercontent.com/OpenLMIS/openlmis-ref-distro/master/LICENSE>)
  - The GNU Affero General Public License version 3 text, 661 lines.
  - Revision: master at commit 58fea22; checked 2026-12-10
- [Home - OpenLMIS](<https://openlmis.org/>)
  - The project's description: an open-source, cloud-based LMIS for health commodity supply chains in low-resource settings, named a qualified LMIS software solution by Gavi and the Global Fund in 2019 (self-reported).
  - Revision: Checked 2026-12-10
- [Digital Public Goods registry API](<https://app.digitalpublicgoods.net/api/v1/dpgs>)
  - Searched on 2026-12-10 by name, alias and source URL: no OpenLMIS record.
  - Revision: 259 records; checked 2026-12-10
- [OCC software catalogue](<https://github.com/mgifford/occ/blob/main/data/software.json>)
  - Lists OpenLMIS as AGPL-3.0, using the reference distribution repository, as a candidate for the products block with conformance not evaluated. The licence matches the file read here.
  - Revision: Commit 02f6cb3 (2026-12-09); checked 2026-12-10

## Related records

- [gdhf-2026-open-source-repositories](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-repositories/>)
- [health-clinical-systems](<https://mgifford.github.io/oln/records/health-clinical-systems/>)
- [dhis2](<https://mgifford.github.io/oln/records/dhis2/>)

## Next steps

Check the licence files of the main OpenLMIS service repositories, and look for an independent account of the 2019 qualification.

## Cite this record

Mike Gifford. "OpenLMIS." Mike Gifford \| Open Learning Network, 2026-12-10. https://mgifford.github.io/oln/records/openlmis/

Stable identifier: `openlmis`
