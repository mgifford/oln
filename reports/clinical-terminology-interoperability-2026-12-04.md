# Clinical terminology and semantic interoperability: GDHF 2026 follow-up

Date: 2026-12-04. Status: **research records added, all pending.** Nothing is approved or
published. This report is a synthesis, not a decision record.

## Most important

1. **OCL and Snowstorm are complementary, not interchangeable.** OCL is stronger for
   collaborative dictionary management and mapping; Snowstorm is stronger for SNOMED CT
   semantics, ECL and authoring. No evidence was found that they are integrated with each
   other in production.
2. **Open-source software does not open the content.** OCL is MPL-2.0 and Snowstorm is
   Apache-2.0, but SNOMED CT, the GPS, CIEL, LOINC, ICD-11 and UCUM each have separate terms.
   Several use NoDerivatives licences that constrain translations and national extensions.
3. **OCC should not assume it needs both servers.** Its terminology block requires three FHIR
   operations that both candidates meet. The second server adds operational cost; no OCC
   workflow has been shown to require both.
4. **OCC's catalogue has material gaps.** It lists OCL and Snowstorm but not CIEL, OpenMRS,
   OpenSRP or OpenHIE, which are central to the LMIC and HIE contexts OCC describes.
5. **The evidence is desk research.** No server was deployed, no FHIR operation was executed,
   and no terminology release was downloaded. Claims that need a running system are marked as
   open questions.

## What was added

Thirteen pending records:

| Record | What it separates |
|---|---|
| `ocl-open-concept-lab` | The initiative and community, including its DPG status and paid plans. |
| `ocl-terminology-toolkit` | The open-source API, TermBrowser, Mapper and FHIR Core. |
| `ocl-online-services` | The hosted service, API authentication, plans and content terms. |
| `snomed-international` | The standards organisation, membership and governance. |
| `snomed-snowstorm` | The terminology server, FHIR/SNOMED APIs, ECL and MCP server. |
| `snomed-global-patient-set` | The free GPS distribution and its CC BY-ND 4.0 limits. |
| `ciel` | The CIEL concept dictionary, its CC BY 4.0 licence and the older conflicting wording. |
| `terminology-server-comparison` | OCL vs Snowstorm, operation by operation. |
| `terminology-content-licensing` | Software, hosted service and content licences as separate layers. |
| `occ-terminology-architecture` | What OCC assumes, what the evidence supports, and what it does not. |
| `openehr` | The clinical information model, separate from exchange and terminology. |
| `ehrbase` | The openEHR repository OCC uses. |
| `health-terminology-ecosystem` | The wider map: LOINC, ICD, UCUM, OpenHIE, OpenMRS, DHIS2, OpenSRP, GovStack, DPGA. |

The existing `snomed-ct` record remains the SNOMED CT terminology record. It was not edited.

## How the ecosystem fits

```mermaid
flowchart TB
    accTitle: Clinical terminology and interoperability layers
    accDescr: A layered map. Meaning comes from SNOMED CT, LOINC, ICD-11, UCUM and CIEL. openEHR and HL7 FHIR model and exchange it. OCL and Snowstorm are candidate terminology servers. OpenMRS, DHIS2, OpenSRP and OpenHIE are applications or architecture. Lines show possible roles, not verified integrations.
    M[Meaning: SNOMED CT, LOINC, ICD-11, UCUM, CIEL]
    X[Model and exchange: openEHR, HL7 FHIR]
    S[Servers: OCL, Snowstorm]
    A[Applications: OpenMRS, DHIS2, OpenSRP, OpenHIE]
    M -.->|bound in| X
    S -.->|serve| M
    A -.->|use| S
    A -.->|exchange through| X
```

**Text alternative: the same map as a table.**

| Layer | Components | Role |
|---|---|---|
| Meaning | SNOMED CT, LOINC, ICD-11, UCUM, CIEL | Clinical concepts, observations, classification, units and an interface dictionary. |
| Model and exchange | openEHR, HL7 FHIR | openEHR models the persistent record; FHIR models exchange and terminology operations. |
| Terminology servers | OCL, Snowstorm | OCL manages dictionaries and mappings; Snowstorm serves SNOMED CT with ECL. |
| Applications and architecture | OpenMRS, DHIS2, OpenSRP, OpenHIE | EMR, population health, frontline work and HIE components. |
| Governance and recognition | SNOMED International, openEHR International, HL7, WHO, Regenstrief, DPGA, GovStack | Maintains standards and recognises digital public goods. |

The lines are deliberately dotted: they are possible roles, not evidence that every pair is
integrated. The strongest documented chain is OpenMRS → OCL → CIEL. DHIS2 and OpenHIE have
terminology and interoperability documentation. OpenSRP is FHIR-native, but no OCL or SNOMED
integration was found.

## OCL and Snowstorm, side by side

| Capability | OCL | Snowstorm |
|---|---|---|
| Primary job | Collaborative dictionary management, mapping and publishing | SNOMED CT terminology server and authoring support |
| Software licence | MPL-2.0 with the OCL Healthcare Disclaimer | Apache-2.0 |
| FHIR version | IG says R4B; the QA CapabilityStatement declares FHIR 4.0.1 | R4 terminology module |
| `$lookup` | Yes | Yes |
| `$validate-code` | Yes | Yes |
| `$expand` | Yes | Yes |
| `$translate` | Yes (FHIR Core); MCP tool not listed | Yes (ConceptMap translate); MCP tool not listed |
| `$subsumes` | Not claimed | Yes |
| ECL | Not claimed; OpenMRS community says it lacks SNOMED-specific ECL | ECL v2.0 |
| Code systems | Any content, including CIEL, LOINC, ICD, SNOMED | SNOMED CT, LOINC, ICD-10, ICD-10-CM, other code systems |
| National editions | Content-dependent | International Edition and around 14 national editions |
| Multilingual | Yes | Yes |
| Authoring | TermBrowser and Mapper | Specialist SNOMED authoring API; powers the Authoring Platform |
| Deployment | Django/PostgreSQL/Elasticsearch, Docker | Java/Elasticsearch, Docker |
| Commercial support | OCL Online plans and enterprise services | None from SNOMED International; community support |
| MCP | OCL MCP server listed; client bundle has no detected licence | Separate Apache-2.0 MCP server |
| Content rights | Publisher-specific; OCL software licence does not apply | SNOMED CT member/non-member terms; GPS is separate |

**What this means.** Feature parity is not the right test. The right test is the clinical
workflow: does it need ECL and subsumption, or collaborative mapping and release management, or
both? OCC's terminology block names three operations that both meet. If OCC also needs
`$translate`, OCL has it; if it needs `$subsumes` or ECL, Snowstorm has it. That is a reason to
choose by workflow, not a reason to require both servers.

**What was not established.** There is no evidence of a direct OCL–Snowstorm production
integration. A community report says Bahmni used both separately (OCL Subscription and a SNOMED
terminology service over FHIR). That is two integrations into one application, not a combined
server.

## Licensing: separate the layers

| Layer | Resource | Terms | What it means |
|---|---|---|---|
| Software | OCL toolkit | MPL-2.0 with the OCL Healthcare Disclaimer; docs CC BY 4.0 | You can self-host and modify the code. |
| Hosted service | OCL Online | Free Community; paid Pro/Team/Enterprise; API authenticated; paid services proprietary | Free browsing is not a free API or a free SLA. |
| Software | Snowstorm | Apache-2.0 | You can self-host and modify the server. |
| Content | SNOMED CT | Member countries license nationally; non-members need an annual licence and fees | Full SNOMED CT is not free worldwide. |
| Content | SNOMED CT GPS | CC BY-ND 4.0; no membership or affiliate licence | Free identifiers, names and status; no relationships, hierarchies, translations or derivatives. |
| Content | CIEL | CC BY 4.0 (third-party lexical codes excluded) | Free to adapt with attribution; the older OCL wiki wording conflicts and needs confirmation. |
| Content | LOINC | Custom licence: free, attribution, no modification, no competing standard | Free to use and redistribute unmodified. |
| Content | ICD-11 | CC BY-ND 3.0 IGO | Free to use, not to adapt and redistribute. |
| Content | UCUM | Custom licence: free, no derivatives, no competing units standard | Free to use, not to modify. |
| Model | openEHR specifications | CC BY-ND 3.0 | Implement freely; do not republish a modified specification as openEHR. |
| Model | openEHR archetypes | CC BY-SA | Adapt and share under the same licence. |

**The practical rule.** A project that chooses an open-source terminology server has chosen a
software licence, not a content licence. It still needs a content decision for every code system
it loads, and a translation/extension decision for every country it serves.

## GDHF 2026 connections

These are connections to existing OLN records, not new personal encounters.

- **Cross-border interoperability.** The [policy dialogue](knowledge/gdhf-2026-policy-dialogue.json)
  records the Bangkok Statement path and a proposed WHA80 resolution on health data
  interoperability. Terminology governance is the semantic layer of that agenda.
- **Bangladesh's Core FHIR IG.** [health-bangladesh-core-fhir](knowledge/health-bangladesh-core-fhir.json)
  records a national FHIR R4 implementation guide, version 0.5.0, with value sets, terminology
  bindings and an ICD-11 section. It is a concrete national example of the meaning layer.
- **Sparked/AUCDI.** [sparked-csiro](knowledge/sparked-csiro.json) records Kate Ebrill's GDHF
  talk and the AUCDI approach: openEHR archetypes say what data is needed, AU Core FHIR says how
  it is exchanged. That is the clearest GDHF example of structural and semantic interoperability
  together.
- **SNOMED CT.** The existing [snomed-ct](knowledge/snomed-ct.json) record notes that terminology
  came up more than once at GDHF and covers the GPS and non-member licensing.
- **Open models and procurement.** [gdhf-2026-ai-commons-day-two](knowledge/gdhf-2026-ai-commons-day-two.json)
  records procurement and standards discussions, but it does not establish a terminology
  connection; it is linked as context, not evidence.

**No claim is made** that OCL, CIEL, Snowstorm or SNOMED International presented at GDHF 2026.
No new meeting, introduction or partnership is recorded. The only person-level GDHF connection
used here is Kate Ebrill, because an existing OLN record already documents her talk.

## What this means for OCC

OCC assumes openEHR + EHRbase as the clinical foundation, SNOMED CT as the terminology, FHIR for
exchange, OCL as a candidate terminology manager and Snowstorm as a candidate SNOMED service.
The research supports the division of labour but challenges three parts of it.

| OCC assumption | Evidence | Status |
|---|---|---|
| openEHR/EHRbase is the persistent clinical foundation | EHRbase is Apache-2.0 and implements openEHR; OCC reports a smoke test, not conformance | Plausible, not conformance-tested |
| SNOMED CT supplies clinical meaning | SNOMED CT is the broadest clinical terminology; full content needs a member/non-member licence | Supported, with a licensing constraint |
| FHIR is the exchange and terminology interface | OCL and Snowstorm both expose FHIR; operation coverage differs | Supported, with version/operation gaps |
| OCL is a candidate terminology manager | OCL is strong for dictionaries/mapping; FHIR Core is beta and API access is authenticated | Supported as a candidate, not as a free public endpoint |
| Snowstorm is a candidate SNOMED service | Snowstorm has FHIR R4, ECL, subsumption and authoring | Supported, with operational cost |
| Both OCL and Snowstorm are needed | No workflow requiring both was found; no direct integration evidence | **Unverified hypothesis** |
| The catalogue covers the relevant ecosystem | CIEL, OpenMRS, OpenSRP and OpenHIE are absent | **Gap** |

**Incremental pathways, as hypotheses.**

- **Entry level.** CIEL (CC BY 4.0) plus OCL for dictionary management, or a locally hosted
  OCL/CIEL pair. GPS for limited SNOMED-coded summaries. No full SNOMED CT licence.
- **Advanced level.** OCL for LOINC/ICD/CIEL mapping and release management, plus Snowstorm for
  licensed SNOMED CT with ECL and subsumption. Use FHIR terminology operations as the common
  interface, but test each operation on each server.
- **National level.** SNOMED CT membership or licence, national extensions and translations,
  terminology governance, release management, quality assurance and integration with the
  national HIE. OCL and/or Snowstorm become production services with backup, upgrade and
  security ownership.

These are options to evaluate, not OCC commitments. The country should be able to adopt one
layer at a time and keep its existing EMR/HMIS.

## Collaboration opportunities

Prioritise contributing to existing communities rather than creating a new OCC component:

- Shared mappings and reusable value sets, especially CIEL↔LOINC/ICD and national extensions.
- openEHR archetype terminology bindings that point to external FHIR terminology services.
- FHIR terminology conformance tests that run the same operations against OCL and Snowstorm.
- An open-source reference integration for one clinical workflow, with a documented CapabilityStatement.
- Multilingual terminology development and translation governance under the applicable licences.
- Accessible terminology authoring: the TermBrowser and Mapper are complex interfaces that need
  keyboard, screen-reader and reflow testing.
- Low-resource deployment profiles for OCL and Snowstorm, with measured memory, storage and
  upgrade effort.
- Shared implementation documentation and training, including licence decision trees.
- AI-assisted mapping with human validation; OCL Mapper and the Snowstorm MCP server are
  candidates, not validated clinical tools.
- Sustainable funding and procurement that treats terminology governance as a continuing service.

## Lessons, including disagreements

- **Structural and semantic interoperability are different.** FHIR can move a resource whose
  codes mean nothing without a terminology layer. openEHR can model a record whose terms are not
  governed. Both layers need ownership.
- **Open source is not an open commons.** OCL and Snowstorm are open-source servers; SNOMED CT,
  GPS, CIEL, LOINC, ICD and UCUM are not all open under the same terms. The OCL DPG rule is a good
  model because it separates code, docs, hosted services and content.
- **Terminology governance is institutional, not a one-time install.** SNOMED International's
  member governance, national extensions and release cycles are continuing work.
- **International standards and local ownership can coexist.** CIEL and national extensions show
  local content living beside international standards; the licence determines whether that
  coexistence is redistributable.
- **Existing communities already provide much of the stack.** OpenMRS, CIEL, OCL, DHIS2, OpenHIE
  and OpenSRP are long-running communities. A new OCC component should be justified by a gap, not
  by architectural symmetry.
- **Licensing materially constrains adoption.** NoDerivatives terms on GPS, ICD-11, UCUM and
  openEHR specifications limit translation and extension. This is a design constraint, not a
  procurement detail.
- **Human relationships matter, but this research did not create new ones.** The GDHF records
  already capture the people and talks. This work connects the technical ecosystem to those
  records without inventing meetings.
- **Graphs expose non-obvious links.** The OCL–CIEL–OpenMRS chain and the OCC catalogue gaps are
  easier to see as a graph than as separate documents.
- **AI can help map terms but cannot own clinical meaning.** OCL Mapper and the Snowstorm MCP
  server are useful assistants; clinical validation remains a human, governed activity.

**Unresolved disagreements.**

- The CIEL licence: CC BY 4.0 per DPGA/Global Goods, but an older OCL wiki page describes
  non-commercial terms. Do not resolve by assumption.
- OCL's FHIR version: the 2023 post says R4; the current IG says R4B; the OpenMRS community says
  R4B. Treat R4B as current and ask OCL.
- OCL MCP licensing: the client bundle has no detected licence; the server's terms are unclear.
- Whether OCC needs both OCL and Snowstorm. The evidence supports complementarity, not a
  requirement.
- Whether the GPS is sufficient for OCC's SNOMED use cases. It lacks relationships and ECL, so
  it cannot support subsumption or many decision-support rules.

## Gaps and next steps

1. Run the same five FHIR operations against OCL and Snowstorm; the OCL QA CapabilityStatement is fetched, but Snowstorm public endpoints returned 423 and no operation was executed.
2. Confirm OCL's FHIR version and the MCP server's licence/plan.
3. Confirm CIEL's current licence and third-party-code carve-out.
4. Download a GPS release and test a FHIR ValueSet without relationships.
5. Check SNOMED member/non-member rules for translations and national extensions.
6. Add CIEL, OpenMRS, OpenSRP and OpenHIE to the OCC catalogue, or document why they are out of scope.
7. Measure the operational cost of one vs two terminology servers.
8. Read OpenHIE's terminology service workflows and find a reference implementation.
9. Check OpenMRS's OCL module and CIEL release, and OpenSRP's FHIR terminology use.
10. Test the TermBrowser/Mapper for keyboard, screen-reader and reflow accessibility.

## Sources and verification

Primary sources read on 2026-12-04 include OCL's site, pricing, terms, DPG rule and FHIR posts;
SNOMED International's home, members, governance, licensing and GPS pages; the Snowstorm README,
licence and FHIR docs; the Snowstorm MCP README; OCL and Snowstorm GitHub metadata; CIEL/DPGA and
the OCL CIEL posts; LOINC, ICD-11 and UCUM licence pages; OpenHIE's terminology and architecture
pages; OpenMRS, DHIS2 and OpenSRP sites and repositories; openEHR specifications and EHRbase; and
OCC's public README and data files.

No server was deployed. No FHIR operation was executed. The OCL QA CapabilityStatement was fetched; Snowstorm public endpoints returned HTTP 423. No terminology release was downloaded.
The CIEL licence conflict, OCL MCP terms, OCL FHIR version, Snowstorm CapabilityStatement and
OCC's "both servers" assumption remain open.

## What is not published

No contact details, private discussions, meeting notes or personal information from GDHF are
included. The records cite public pages only. The synthesis does not claim an endorsement,
partnership or implementation by OCC, SNOMED International, OCL, CIEL or any government.

## Validation

- `python3 scripts/oln.py validate`: **139 records, 0 errors, 1 pre-existing terminology warning**
  in `gdhf-2026-ai-commons-day-two` (`indian`, the Indian School of Business).
- The 13 new records are `pending`, `verification: unverified`, and disclose model assistance.
- Tests and preview were run after the records were added; see the PR description for results.
