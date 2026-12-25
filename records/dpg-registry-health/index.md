# Digital Public Goods registry: the health subset, December 2026

- Record: `dpg-registry-health`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-03
- Updated: 2026-12-03
- AI assistance: DeepSeek Harness (deepseek-flash): pulled the registry API, sitemap and 60 detail pages, computed the counts and drafted the record
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/dpg-registry-health/>

## Summary

On 3 December 2026 the Digital Public Goods registry listed 259 DPGs, of which 60 are health or healthcare products; 27 carry the registry's Health sector tag, 89 list SDG 3, and only 9 of the 60 have a review expiry still in the future. The registry's own health facet is unreliable in both directions, and the public API dump on GitHub is three years stale.

## Notes

Method. The snapshot was taken on 3 December 2026 from the API the registry front end calls, checked against the sitemap's 259 detail-page URLs, and then against all 60 health detail pages, which were fetched and parsed for "Date Reviewed" and "Date of Expiry". The 60 are this record's classification from the registry's descriptions and SDG-3 relevance, not a DPGA label. GitHub was read through the public API. The health list below is the selection, with the registry's own tags noted where they disagree.

Counts. 259 DPGs in total. 27 carry the Health sector tag, 89 list SDG 3 among their SDGs, 74 mark SDG 3 as primary relevance, and 60 are health or healthcare products on a reading of the descriptions. Health is the second-largest sector label after "Reform / modernization of the state" (28).

Health information systems, EMR and hospital systems (25): DHIS2, CommCare, OpenMRS, Bahmni, Ozone, Care / Open Healthcare Network, OpenClinic GA, GNU Health, SanteSuite, OpenEyes, OpenSRP, Community Health Toolkit, Avni, Connect For Life, Everwell Hub, MEDPlat, SPICE, E-Heza, Bisa Health, HCW@Home, OpenTeleRehab, neotree, AMRIT, Simple, Immunization Calculation Engine.

Public health, surveillance and epidemiology (12): Go.Data, SORMAS, Project AEDES, AccessMod, Global Healthsites, Global Open Facility Registry, OpenHexa, Ersilia Model Hub, cfr, finalsize, epiCo, linelist.

Diagnostics, medicines and supply chain (11): caMicroscope, OpenELIS Global, Orthanc, PreSco, OpenRIMS, OpenRIMS-PV, Product Catalog Management Tool, Quantification Analytics Tool, SMILE, VaccineLedger, Vxnaid.

Standards, financing, workforce and mental health (12): Android FHIR SDK, Open Health Stack, CIEL terminology, Open Concept Lab, JemPI, Synthea, Health Claims Data Exchange, openIMIS, iHRIS, Advocacy Training for Community Health Workers, if me, Oky.

Added since January 2025 (9): epiCo and Open Concept Lab (January 2025), JemPI and Health Claims Data Exchange (April 2025), caMicroscope (July 2025), AMRIT (December 2025), Ozone (May 2026), neotree (July 2026), SMILE (August 2026).

The sector tag is wrong in both directions. It includes SimpleAudit (AI red-teaming), WSO2 Identity Server, KoboToolbox and FAO's Digital Services Portfolio, while excluding DHIS2, OpenMRS, Bahmni and OpenELIS. Only 13 of the 60 health products carry it. Filtering the registry by sector Health therefore produces both false positives and false negatives, and an SDG-3 filter alone is also too broad: 89 records list SDG 3, many as a use case rather than a purpose.

Renewal. Under the review policy a DPG listing is valid for one year. Only 9 of the 60 show a future expiry date. The other 51 show no expiry date and their last review dates run from 24 October 2022 to 11 November 2025, all older than the one-year window. DHIS2, reviewed 22 January 2025, and Bahmni, reviewed 23 January 2024, both show a blank Date of Expiry. Open Health Stack's application log shows an expiry of 28 January 2026 and no renewal review since, although the registry still lists it. "On the registry" therefore means listed, not re-validated this year; the practical check is the Date of Expiry on the individual detail page.

GitHub. The DPGAlliance organisation holds the standard, the review policy, resource guidance and the maturity tool, not the products. Its 17 repositories include nine archived ones, among them the old registry engine (publicgoods-candidates) and the old website. The dpg-api repository is not archived but its registry JSON has not been updated since January 2023 and holds 165 records, so anyone consuming that path is 94 DPGs behind the live registry. Fifty of the 60 health products point at GitHub, all under steward organisations such as dhis2, openmrs, Bahmni, dimagi, medic, I-TECH-UW, ozone-his and openimis.

Caveats. The dpgSince date is used as the addition date and may reflect when a record was listed rather than when it was reviewed. The 60-item boundary is a judgement: Avni is multi-domain but health-dominant, while OpenCRVS, IASO, OpenSPP and KoboToolbox are cross-sector and were left out of the health count. Counts move as records are added, so the figures are dated to the snapshot.

## Claims

### The registry listed 259 DPGs on 3 December 2026, and the sitemap lists the same number of detail pages.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Of the 259 DPGs, 27 carry the Health sector tag, 89 list SDG 3, 74 mark SDG 3 as primary, and 60 are health or healthcare products on this record's reading.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The Health sector tag includes non-health products such as SimpleAudit and WSO2 Identity Server, and excludes DHIS2, OpenMRS, Bahmni and OpenELIS.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Nine of the 60 health DPGs have a future review expiry date; the other 51 show no expiry date and were last reviewed more than a year ago.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPGA's public registry JSON in dpg-api holds 165 records and has not been updated since January 2023.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPGAlliance GitHub organisation has 17 repositories, nine archived, and none of them is a health product.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The DPI collection has 18 DPGs, of which DHIS2 is the only health product.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [https://www.digitalpublicgoods.net/registry](<https://www.digitalpublicgoods.net/registry>)
  - The public registry. It is rendered client-side, so the HTML carries no record count and no data to scrape.
- [https://app.digitalpublicgoods.net/api/v1/dpgs](<https://app.digitalpublicgoods.net/api/v1/dpgs>)
  - Returns 259 records as a bare JSON array on 3 December 2026, with SDGs, sectors, review and expiry dates, licences and GitHub metrics.
- [https://www.digitalpublicgoods.net/sitemap.xml](<https://www.digitalpublicgoods.net/sitemap.xml>)
  - Lists 259 /r/ detail pages, which matches the API count independently.
- [https://github.com/orgs/DPGAlliance/repositories](<https://github.com/orgs/DPGAlliance/repositories>)
  - Seventeen repositories on 3 December 2026, none of them a health product; nine are archived.
- [https://raw.githubusercontent.com/DPGAlliance/dpg-api/main/docs/dpgs/index.json](<https://raw.githubusercontent.com/DPGAlliance/dpg-api/main/docs/dpgs/index.json>)
  - Holds 165 records and was last changed in January 2023, so it is 94 records behind the live registry.
- [https://github.com/DPGAlliance/dpg-resources/blob/main/docs/dpg-review-policy.md](<https://github.com/DPGAlliance/dpg-resources/blob/main/docs/dpg-review-policy.md>)
  - States that DPG status is valid for one year from the date of completion of review and must be renewed.
- [https://www.digitalpublicgoods.net/dpgs-for-dpi](<https://www.digitalpublicgoods.net/dpgs-for-dpi>)
  - The DPI collection holds 18 DPGs; DHIS2 is the only health product in it, described as the national health system of record for 77 governments (HISP Centre, May 2026, steward-reported).
- [https://digitalpublicgoods.net/r/dhis2](<https://digitalpublicgoods.net/r/dhis2>)
  - Shows Date Reviewed 2025-01-22 and no Date of Expiry.
- [https://digitalpublicgoods.net/r/bahmni](<https://digitalpublicgoods.net/r/bahmni>)
  - Shows Date Reviewed 2024-01-23 and no Date of Expiry.
- [https://digitalpublicgoods.net/r/openmrs](<https://digitalpublicgoods.net/r/openmrs>)
  - Shows Date Reviewed 2025-04-01 and no Date of Expiry.
- [https://digitalpublicgoods.net/r/commcare](<https://digitalpublicgoods.net/r/commcare>)
  - Shows Date Reviewed 2026-03-17 and Date of Expiry 2027-03-17, an example of a current record.
- [https://app.digitalpublicgoods.net/a/12111](<https://app.digitalpublicgoods.net/a/12111>)
  - The Open Health Stack application log: reviewed 28 January 2025, expiry 28 January 2026, and no later renewal review in the log.

## Related records

- [gov-oss-digital-public-goods](<https://mgifford.github.io/oln/records/gov-oss-digital-public-goods/>)
- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [health-digital-ehrs](<https://mgifford.github.io/oln/records/health-digital-ehrs/>)
- [health-interoperability](<https://mgifford.github.io/oln/records/health-interoperability/>)
- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)

## Next steps

Owner: spot-check the API count and two or three detail pages, decide the verification level, then approve or reject. If approved, re-run the snapshot before citing the counts, since the registry changes. The upstream fixes worth raising with the DPGA are the stale dpg-api JSON and the Health sector tag.

## Cite this record

Mike Gifford. "Digital Public Goods registry: the health subset, December 2026." Mike Gifford \| Open Learning Network, 2026-12-03. https://mgifford.github.io/oln/records/dpg-registry-health/

Stable identifier: `dpg-registry-health`
