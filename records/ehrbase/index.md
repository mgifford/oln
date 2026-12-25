# EHRbase: an Apache-2.0 openEHR clinical data repository

- Record: `ehrbase`
- Type: project
- Review: human-reviewed
- Verification: unverified
- Learning views: domain, research
- Captured: 2026-12-04
- Updated: 2026-12-07
- AI assistance: DeepSeek Harness (deepseek-flash): read the cited sources and drafted this record; did not verify, approve or publish it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/ehrbase/>

## Summary

EHRbase is an Apache-2.0 open-source openEHR clinical data repository with REST and AQL interfaces. OCC lists it as the reference implementation for its required lifelong health record and reports a live smoke test on version 2.39.0, but no formal conformance assessment. It is a data repository, not a terminology server.

## Notes

EHRbase is the concrete repository behind OCC's openEHR foundation. It is not a terminology server: terminology bindings in templates point to external code systems, and the repository stores the chosen codes. That separation is healthy, but it means OCC still needs a terminology service or a local code system for validation and expansion.

The OCC smoke test is a useful signal but not evidence of production readiness. It ran version 2.39.0 on 2026-12-04, with no formal conformance assessment. A country would need load, backup, upgrade, security and template-governance testing.

Licence. Apache-2.0 is permissive for the software. The openEHR specifications and archetypes have their own terms; implementing EHRbase does not grant rights to redistribute modified openEHR specifications.

## Claims

### EHRbase is Apache-2.0 and implements an openEHR server with REST and AQL interfaces.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### OCC uses EHRbase as its reference lifelong-health-record implementation and reports only a live smoke test, not a formal conformance assessment.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [EHRbase](<https://ehrbase.org/>)
  - EHRbase describes itself as an open-source electronic health record backend and an openEHR server under the Apache 2 licence.
  - Revision: read 2026-12-04
- [ehrbase/ehrbase](<https://github.com/ehrbase/ehrbase>)
  - GitHub reports Apache-2.0, recent activity in December 2026, and describes the project as an open-source openEHR server.
  - Revision: read 2026-12-04
- [OCC software catalogue](<https://github.com/mgifford/occ/blob/main/data/software.json>)
  - OCC lists EHRbase as a reference implementation for the lifelong health record, with a live smoke test on 2026-12-04 and no formal conformance assessment.
  - Revision: read 2026-12-04

## Related records

- [openehr](<https://mgifford.github.io/oln/records/openehr/>)
- [fhir-openehr-shared-vocabulary](<https://mgifford.github.io/oln/records/fhir-openehr-shared-vocabulary/>)
- [openehr-data-sovereignty-fit](<https://mgifford.github.io/oln/records/openehr-data-sovereignty-fit/>)
- [occ-terminology-architecture](<https://mgifford.github.io/oln/records/occ-terminology-architecture/>)
- [health-terminology-ecosystem](<https://mgifford.github.io/oln/records/health-terminology-ecosystem/>)

## Next steps

Run a small openEHR template with a terminology binding and an external FHIR terminology service. Check EHRbase's supported openEHR specification release and upgrade path. Record the operational requirements for a low-resource deployment.

## Cite this record

Mike Gifford. "EHRbase: an Apache-2.0 openEHR clinical data repository." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/ehrbase/

Stable identifier: `ehrbase`
