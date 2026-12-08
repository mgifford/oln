# Cross-project reuse

OLN publishes source-linked records, research questions and relationships that other projects can
reuse. Reuse means linking to a versioned OLN record or snapshot, not copying a claim into another
project as if it were independently verified.

## What can be reused

- **Record identifiers and canonical URLs.** Use `/records/<id>/`, its JSON and its `citation`
  object. Do not rename an OLN record to fit a local taxonomy.
- **Source evidence and provenance.** The source URL, position, evidence stance and limitations
  travel with the claim. A downstream project may disagree with OLN's reading while reusing the
  source.
- **Open questions.** The GovStack questions are designed to be shared before they are answered.
  Reuse the question, its evidence gaps and its proposed method; do not present an open question
  as a finding.
- **Typed relations.** Keep `documented`, `proposed` and `hypothesis` distinct. A proposed
  relationship is not a partnership, an official mapping or interoperability.
- **Snapshots and MCP bundles.** Cite the snapshot identifier when using a bundle, so a later
  change does not silently alter the citation.

## Candidate integrations

### Open Care Commons (OCC)

OCC can reuse:

- `govstack-health-infrastructure` for the distinction between horizontal DPI capabilities and
  clinical standards, with the explicit caveat that OLN's mapping is a proposal;
- `govstack-health-relationships` for the documented and proposed links between GovStack, FHIR,
  openEHR and OCC;
- `who-dpi-h-reference-architecture`, `openehr`, `fhir-openehr-shared-vocabulary`,
  `who-smart-guidelines` and the terminology records;
- OLN's [accessibility policy](ACCESSIBILITY.md) as a source for OCC's own accessibility work.

OCC's architectural choice of openEHR as its clinical foundation and FHIR as an interoperability
mechanism is OCC's decision. It is not a WHO, ITU or GovStack mapping, and OLN does not present it
as one.

### DPG / DPI ecosystem map

The map can reuse:

- `govstack-marketplace`, `govstack-compliance-evaluation` and the compliance-model disagreement
  for the distinction between a catalogue listing, self-assessment and independent verification;
- `govstack-open-source-stewardship`, `dpg-maturity-assessment` and the community-health records
  for the difference between conformance, licensing, DPG status and community health;
- the repository-licence inventory and the GovStack overview, with the caution that a missing
  GitHub licence detection is not proof that no licence exists.

The map should keep its own application-specific interpretation and should not treat an OLN record
as an endorsement of a product or supplier.

### Open Scans

Open Scans can reuse:

- `oln-automated-checks-experiment` and `practice-pair-axe-with-a-tab-walk` for the limits of
  automated scans;
- `open-scans`, `vital-core`, `axe` and the accessibility policy for the distinction between an
  automated result and a conformance claim;
- `govstack-compliance-evidence-question` and `govstack-shared-testing-infrastructure-question`
  for reproducible evidence and shared testing infrastructure.

### Vital Core

Vital Core can reuse:

- `vital-core`, `dpg-maturity-assessment` and the evaluation framework for service quality,
  sustainability and evidence coverage;
- `procurement-ditap` and `govstack-procurement` for procurement capability and acceptance
  evidence;
- the accessibility policy and the accessibility-related health records.

## Integration method

1. Pin an OLN snapshot or record identifier.
2. Link to the canonical record and source, not a copied paragraph.
3. Carry the verification state, evidence limitations and stance.
4. Mark local interpretation as local.
5. Re-check before turning an OLN proposal into a local requirement, procurement clause or
   conformance claim.

The existing read-only MCP server, JSON files and HTML record pages are the interfaces. No new
database, write API or automatic cross-project propagation is proposed.

## What not to do

- Do not propagate an unverified claim as a fact because it appears in an OLN record.
- Do not treat shared technology, a common standard or a similar mission as evidence of a
  partnership, endorsement or interoperability.
- Do not copy a source position without its attribution and limitations.
- Do not modify another project's repository from an OLN build.
- Do not use a downstream project's use of OLN as evidence that OLN's reading is correct.

## Next steps

- Agree a stable citation form for cross-project use.
- Test one OCC and one Open Scans integration against a published snapshot.
- Ask the DPG map and Vital Core maintainers which records would be useful and which fields are
  missing.
- Record any divergence as a new OLN question or disagreement rather than editing the reused
  record in place.
