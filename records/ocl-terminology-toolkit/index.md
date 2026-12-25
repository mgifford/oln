# OCL's open-source toolkit: API, TermBrowser and Mapper under MPL-2.0

- Record: `ocl-terminology-toolkit`
- Type: project
- Review: human-reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/ocl-terminology-toolkit/>

## Summary

The OCL toolkit is the oclapi2 REST and FHIR terminology service, the oclweb2 and oclweb3 TermBrowser, the oclmap Mapper, CLI and documentation. The DPG repositories are MPL-2.0 with the OCL Healthcare Disclaimer, and the documentation is CC BY 4.0. The current FHIR IG is R4B, while the QA CapabilityStatement declares FHIR 4.0.1. FHIR Core supports CodeSystem, ValueSet and ConceptMap CRUD plus $lookup, $validate-code, $expand and $translate, but not $subsumes.

## Notes

What the toolkit is. oclapi2 is the Django REST API and FHIR service; oclweb2 and oclweb3 are the TermBrowser generations; oclmap is the Mapper; ocl-cli and ocldev are clients; ocl\_omrs imports OpenMRS dictionaries; ocl-docs and ocl-design-system support the product. The DPG list is the authoritative boundary between the open product and OCL Online paid services.

FHIR support. The 2023 launch post is the clearest public statement of operations: CRUD for CodeSystem, ValueSet and ConceptMap, and $lookup, $validate-code, $expand and $translate. It does not claim $subsumes or ECL. The current IG is R4B, while the 2023 post says R4; this is a version-label inconsistency to check with OCL, not a reason to assume R5.

Operational shape. The API is Dockerised and needs PostgreSQL and Elasticsearch; the README documents Docker Compose and index rebuilds. That is a real operational footprint, not a single container.

## Claims

### The OCL DPG repositories are MPL-2.0 with the OCL Healthcare Disclaimer, and their documentation is CC BY 4.0.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OCL FHIR Core supports CodeSystem, ValueSet and ConceptMap CRUD and the $lookup, $validate-code, $expand and $translate operations; the QA CapabilityStatement declares FHIR 4.0.1 while the current IG is R4B, and $subsumes is not declared.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### An OCL MCP server is bundled in the ocl-mcp-client repository, which GitHub reports as having no licence; its reuse terms are therefore unclear.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [OpenConceptLab/oclapi2](<https://github.com/OpenConceptLab/oclapi2>)
  - OCL Terminology Service v2 in Python/Django. GitHub reports MPL-2.0 and recent activity in December 2026. It is the API and FHIR terminology service on the OCL DPG list.
  - Revision: read 2026-12-04
- [OpenConceptLab/oclweb3](<https://github.com/OpenConceptLab/oclweb3>)
  - OCL TermBrowser v3. GitHub reports MPL-2.0 and says "not released\!" in the description, while OCL says v3 is the default TermBrowser.
  - Revision: read 2026-12-04
- [OpenConceptLab/oclmap](<https://github.com/OpenConceptLab/oclmap>)
  - OCL Mapper (beta), an AI-supported terminology mapping tool. MPL-2.0.
  - Revision: read 2026-12-04
- [The OCL Digital Public Good](<https://github.com/OpenConceptLab/.github/blob/main/DIGITAL-PUBLIC-GOOD.md>)
  - Lists oclapi2, oclweb2, oclweb3, oclmap, ocl-cli, ocldev, ocl\_omrs, ocl-docs and ocl-design-system as the DPG, with MPL-2.0 for code and CC BY 4.0 for documentation.
  - Revision: read 2026-12-04
- [Announcing the OCL FHIR Core (beta)](<https://openconceptlab.org/blog/ocl-fhir-core-beta>)
  - The 2023 post says the FHIR Core integrates R4 terminology capabilities into OCL, supports CodeSystem/ValueSet/ConceptMap CRUD and $lookup, $validate-code, $expand and $translate, and is not fully FHIR R4 or IHE SVCM compliant.
  - Revision: read 2026-12-04
- [OCL FHIR implementation guide](<https://openconceptlab.github.io/ocl-fhir-ig/>)
  - The current IG identifies itself as R4B.
  - Revision: read 2026-12-04
- [OpenConceptLab/ocl-mcp-client](<https://github.com/OpenConceptLab/ocl-mcp-client>)
  - A bundle of the OCL MCP server and a client UI. GitHub reports no detected licence; the README describes an installable ocl\_mcp package, OCL API token support and Docker deployment.
  - Revision: read 2026-12-04
- [OCL FHIR CapabilityStatement (QA)](<https://fhir.qa.openconceptlab.org/fhir/metadata>)
  - The QA CapabilityStatement, dated 2026-12-04 and reporting OCL API 2.3.281, declares FHIR 4.0.1 and the operations CodeSystem lookup/validate-code, ValueSet validate-code/expand and ConceptMap translate. It does not declare subsumes. The metadata is public; CodeSystem and ValueSet requests returned HTTP 403 anonymously.
  - Revision: read 2026-12-04

## Related records

- [ocl-open-concept-lab](<https://mgifford.github.io/oln/records/ocl-open-concept-lab/>)
- [ocl-online-services](<https://mgifford.github.io/oln/records/ocl-online-services/>)
- [terminology-server-comparison](<https://mgifford.github.io/oln/records/terminology-server-comparison/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)

## Next steps

Confirm whether the MCP server is in the DPG or only the paid service. Check the OCL FHIR CapabilityStatement for the exact R4B operations and gaps. Test a local OCL install with a small CIEL/LOINC subset and record the deployment effort.

## Cite this record

Mike Gifford. "OCL's open-source toolkit: API, TermBrowser and Mapper under MPL-2.0." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/ocl-terminology-toolkit/

Stable identifier: `ocl-terminology-toolkit`
