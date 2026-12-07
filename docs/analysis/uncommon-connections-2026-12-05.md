# Uncommon connections: reviewable hypotheses

Dated 2026-12-05, from the public graph: 87 records, 40 suggestions, 22 records with no
record-to-record edge. **Nothing here is a finding.** Each entry is a hypothesis for a person to
check, and none has been added to a record as a relation. The current graph edges are unchanged.

## What the 40 suggestions are actually made of

| Shared feature | Suggestions | Assessment |
|---|---|---|
| The `Indigenous` topic | 23 | A meaningful topic, but too coarse to justify a pair on its own |
| GDHF 2026 event pages (agenda, speakers) | 7 | The amendment's named anti-pattern: one conference page is not corroboration |
| A specific standard, source or programme | 10 | The only ones worth reviewing |

So three quarters of the suggestions rest on exactly the two things the amendment says not to
rely on. That is a property of the current shared-feature rule, not of the records: the topic
`Indigenous` is not marked generic (correctly — it is a real subject), and the graph has no rule
that a topic shared by many records is a weak reason. The path ranking added on 2026-12-05
weights a broad topic at 0.05 and a citation at 0.6, but suggestions are scored separately.

**Recommendation:** do not mark `Indigenous` generic. Instead, give the suggestion rule a
frequency floor of its own — a feature shared by more than a fixed number of records, or an
event page cited by several records, should not produce a pair by itself. That is a small change
to `build_graph`, and it should be measured against these 40 before it is made.

## Hypotheses worth a reviewer

The ten specific suggestions collapse into six questions. Each is marked `proposed`; none is
`documented`, and none should be added to a record until someone reads the sources.

### H1. Can an openEHR-based record express Indigenous data authority?

- **Records:** `health-indigenous-data-governance`, `indigenous-data-governance-standards`,
  `openehr-data-sovereignty-fit`.
- **Shared feature:** the First Nations principles of OCAP® (and CARE) appear in both sides.
- **Why it might matter:** the openEHR fit test asks whether clinical modelling can carry
  community authority; the governance record says what that authority requires in agreements.
  Together they pose a testable question, not a claim.
- **Limitations:** a shared principles document is not evidence that openEHR implements anything.
  `openehr-data-sovereignty-fit` is itself a first fit test, so this would be a question about a
  question.
- **Suggested type:** `overlaps`, status `proposed`. **Review:** needs a person who knows both.

### H2. Does a Digital Public Goods registration follow the code, or the organisation?

- **Records:** `dpg-registry-health-lesson`, `gdhf-2026-open-source-status`.
- **Shared feature:** the same DPGA application, `app.digitalpublicgoods.net/a/12111`.
- **Why it might matter:** the registry entry describes the Google-owned suite while the code and
  assets move to a Linux Foundation; `gdhf-2026-open-source-status` already asks whether the
  registration moves with them. Registration is a governance claim about a named product.
- **Limitations:** one application, and no evidence that a registry transfer is planned. The
  entry's review has expired, which makes the comparison time-sensitive.
- **Suggested type:** `overlaps`, status `proposed`.

### H3. Who is registered as a digital public good, and who actually deploys?

- **Records:** `dpg-registry-health`, `dpg-registry-health-lesson`,
  `health-community-health-fhir-bangladesh`.
- **Shared feature:** the same DPGA application, and mPower/BRAC named in both the registry entry
  and the deployment record.
- **Why it might matter:** a registry listing names partners; a deployment record names what runs.
  Comparing them separates registration from adoption.
- **Limitations:** the registry names organisations, not products; the deployment record is about
  a different service (BRAC's mHealth upgrade), so a link could overstate the relationship.
- **Suggested type:** `complements`, status `proposed`.

### H4. What does a shared federal EHR platform do for a sovereign health system?

- **Records:** `health-us-federal-ehr`, `ihs-health-information-systems`.
- **Shared feature:** PATH EHR modernization appears in both.
- **Why it might matter:** one record describes a federal modernisation programme, the other a
  tribal health system using the same vendor and programme. The comparison is about who controls
  configuration and data.
- **Limitations:** a shared vendor mention is weak evidence of a shared programme. The records
  concern different organisations and periods.
- **Suggested type:** `overlaps`, status `proposed`.

### H5. Does "open weights" satisfy open-source governance for public infrastructure?

- **Records:** `gdhf-2026-open-models-panel`, `gov-oss-usability-sustainability-sovereignty`,
  `open-health-models`.
- **Shared feature:** the Open Source AI Definition (OSI).
- **Why it might matter:** the forum panel presents open-weight models as open; the definition
  sets conditions that weights alone may not meet. This is the exact distinction the node keeps
  making between code, weights, hosted services and content.
- **Limitations:** the definition is a standard, not an evaluation of any model. No record here
  tests a specific model against it.
- **Suggested type:** `overlaps`, status `proposed`. This one is close to a documented relation
  already, because both records cite the definition; check whether it is redundant.

### H6. Is axe paired with a Tab walk in the node's own practice?

- **Records:** `axe`, `oln-automated-checks-experiment`, `practice-pair-axe-with-a-tab-walk`,
  `practice-version-the-tool`.
- **Shared feature:** `axe-core`.
- **Why it might matter:** the node already holds a practice record saying automated checks are
  not enough. Linking the tool to the practice and the experiment would make the limitation
  visible from the tool.
- **Limitations:** this is an internal relationship, not a cross-domain discovery. It may be
  better expressed as `related` on the experiment than as a typed relation.
- **Suggested type:** `depends-on`, status `proposed`.

## The 22 records with no record-to-record edge

They cluster, which is itself informative:

- **Accessibility tooling and skills:** `accessibility-md`, `accessibility-skills`, `axe`,
  `drupal-core-lab`, `guidepup`, `open-scans`, `playwright-mcp`, `zivtech-skills`, `mai-skills`.
- **Practice records:** `practice-check-the-live-url`, `practice-pair-axe-with-a-tab-walk`,
  `practice-version-the-tool`, `wai-users`.
- **Sustainability and open source:** `wsg`, `open-source-guides`, `gov-oss-conference-reports`,
  `gov-oss-implementations`.
- **Assorted:** `disabled-controls-question`, `goose-sighting`, `umn-webdev-list`, `vital-core`.

Isolation is not a defect — several are reference records that no record needs to point at. But
the accessibility cluster is the most obvious gap: the skills records cite tools and practices
without a relation to them. That is the territory of the clinical-authoring demonstrator
(ADR 0024, Track B4), which needs the accessibility records and the clinical records in one
view.

## Method and limits

The features come from `site/graph/suggestions.json`, produced by the shared-feature rule at a
40-item limit. A feature that is not in a record cannot produce a suggestion, so these are
candidates for *review*, not a complete list of real connections. Frequency, shared event pages
and broad topics dominate; the six above were selected because their shared feature is a named
standard, source or programme.

Nothing was written to `knowledge/`. To act on one, stage a `relations` entry on the record with
`status: proposed`, and let a reviewer change it to `documented` with evidence.
