# OCL Online: free public terminology, an authenticated API and paid plans

- Record: `ocl-online-services`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/ocl-online-services/>

## Summary

OCL Online is the hosted instance of the OCL toolkit. Public terminology browsing and publishing are free, but the API now requires an account and plan: an anonymous request to the CIEL organisation returned HTTP 403. A free Community plan covers public terminology; paid Pro, Team and Enterprise plans add quotas, private repositories, the FHIR terminology service and MCP access. Content is owned by its publishers and governed by each repository licence; paid OCL services are proprietary.

## Notes

The important distinction is between OCL Online and the OCL DPG. The DPG is the software a project can run itself; OCL Online is a hosted service with accounts, quotas and paid tiers. The API is not anonymous any more: a direct request to a public organisation returned 403. That matters for any architecture that assumes a free public OCL endpoint, including OCC.

Content rights do not follow the software licence. OCL's terms say each publisher states the licence for its content. Public browsing is not a reuse licence. A project that exports CIEL or SNOMED CT content from OCL still has to comply with CIEL's CC BY 4.0 or SNOMED CT's member/non-member terms.

What was not tested. No account was created and no authenticated API call was made, so the exact free-plan limits and MCP availability were not exercised.

## Claims

### OCL's hosted API requires authentication; an anonymous request to the CIEL organisation returned HTTP 403 with "Anonymous API access is disabled".

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OCL Online hosts terminology but does not own it; each repository's licence governs reuse, and absent a stated licence users should not assume permission.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OCL Online offers a free Community plan and paid Pro, Team and Enterprise plans; public browsing and publishing remain free, and content can be exported on every plan.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [OCL Online](<https://openconceptlab.org/tools/ocl-online>)
  - OCL Online is the hosted OCL service, preloaded with ICD-10, LOINC, SNOMED-GPS and CIEL. It hosts the TermBrowser, Mapper, AI Assistant and terminology service.
  - Revision: read 2026-12-04
- [Pricing \| Open Concept Lab](<https://openconceptlab.org/pricing>)
  - Free Community plan; Pro 20 USD/month; Team 79 USD/month; Enterprise. Public browse/search/publish free; API rate-limited; FHIR service preview on Community; MCP server listed; export available on every plan.
  - Revision: read 2026-12-04
- [OCL Terms of Use](<https://openconceptlab.org/terms-of-use>)
  - OCL is a hosting platform; publishers own and license their content; OCL may use aggregated/de-identified usage data; plan limits and access controls apply.
  - Revision: read 2026-12-04
- [OCL API: CIEL organisation](<https://api.openconceptlab.org/orgs/CIEL/>)
  - A direct anonymous request on 2026-12-04 returned HTTP 403: "Authentication required. Anonymous API access is disabled."
  - Revision: probe 2026-12-04

## Related records

- [ocl-open-concept-lab](<https://mgifford.github.io/oln/records/ocl-open-concept-lab/>)
- [ocl-terminology-toolkit](<https://mgifford.github.io/oln/records/ocl-terminology-toolkit/>)
- [ciel](<https://mgifford.github.io/oln/records/ciel/>)
- [occ-terminology-architecture](<https://mgifford.github.io/oln/records/occ-terminology-architecture/>)
- [terminology-content-licensing](<https://mgifford.github.io/oln/records/terminology-content-licensing/>)

## Next steps

Create a free account and record the actual API quota and FHIR service availability. Check whether a public read-only endpoint exists for OCC. Ask OCL for the terms that apply to national ministries.

## Cite this record

Mike Gifford. "OCL Online: free public terminology, an authenticated API and paid plans." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/ocl-online-services/

Stable identifier: `ocl-online-services`
