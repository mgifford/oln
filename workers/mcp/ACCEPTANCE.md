# GDHF 2026 acceptance run: Digital Public Goods

This is a worked check, not a knowledge record. It shows that an independent MCP client can
investigate the question below using only the general tools, and it records what the retrieved
evidence supports and where it runs out.

**Question:** *What Digital Public Goods were represented at the Global Digital Health Forum
in 2026?*

**Deployment checked:** `https://oln-mcp.mike-gifford.workers.dev/mcp`
**Publication:** 59 records, `resources_sha256` `89dbda53cc559ff9f1e0933ef0ca9d901f7bca1dace2700b1ea01789ab1c9c6c`,
graph fingerprint `663c28a6dc56ab18753491757026b49e7c7fdeef4ed7d88f66f18e827cfa450d`.
**Checked:** 3 December 2026, with the official MCP client in `scripts/investigate.mjs`.

The publication hashes above identify the snapshot this run was made against. They are a
point-in-time record and will not match a later build, so a reader re-running the check should
expect a different `resources_sha256` and graph fingerprint, and should not read that difference
as a failure. The question, the method and the gaps it found are what this page contributes.

## How the client investigated

The client connected over Streamable HTTP, called `initialize` and `tools/list`, then used only:

- `search_records` for *Global Digital Health Forum*, *digital public good*, *Open Health Stack*,
  *OpenSRP*, *FHIR* and *openEHR*;
- `get_record` for the hits and for record neighbours one hop out;
- `get_neighbors`, `find_shared_sources` and `find_paths` to see how the records connect;
- `get_graph_metrics` for the snapshot.

It made 86 tool calls, read 26 public records (including 15 one-hop neighbours), and returned no
errors. No question-specific tool, term-specific branch or hardcoded answer exists in the
server. The transcript is regenerable with:

```sh
cd workers/mcp
node scripts/investigate.mjs https://oln-mcp.mike-gifford.workers.dev \
  "Global Digital Health Forum" "digital public good" "Open Health Stack" "OpenSRP" \
  "FHIR" "openEHR" --follow=1 --max-records=60
```

The starting records were [`gdhf-2026-open-source-status`](https://mgifford.github.io/oln/index.html#gdhf-2026-open-source-status),
[`gdhf-2026-poster-leads`](https://mgifford.github.io/oln/index.html#gdhf-2026-poster-leads)
and [`gdhf-2026-summary`](https://mgifford.github.io/oln/index.html#gdhf-2026-summary). The
graph connected them to [`health-open-health-stack`](https://mgifford.github.io/oln/index.html#health-open-health-stack),
[`health-community-health-fhir-bangladesh`](https://mgifford.github.io/oln/index.html#health-community-health-fhir-bangladesh),
[`health-bangladesh-core-fhir`](https://mgifford.github.io/oln/index.html#health-bangladesh-core-fhir),
[`health-prompts-ulizallama`](https://mgifford.github.io/oln/index.html#health-prompts-ulizallama)
and, through shared topics rather than GDHF evidence, the openEHR records.

## Answer from the retrieved evidence

**Two Digital Public Goods have an evidenced connection to GDHF 2026: Open Health Stack and
OpenSRP. Neither had a current DPG registration on the forum dates, and no poster project
itself was verified as a currently registered DPG.**

The distinction matters:

| Candidate | What the records show | DPG status in the evidence | Connection to GDHF 2026 |
|---|---|---|---|
| **Open Health Stack** | A Linux Foundation-hosted foundation for FHIR-native software, with FHIR Foundations (Kotlin FHIR, SDKs, back-end services), OHS Player and AI Commons. Its core library and gateway repositories carry Apache-2.0 licence files where checked. | DPGA application 12111 (`GID0090320`), status DPG, reviewed **28 January 2025**, **expired 28 January 2026**, refresher created 29 November 2025. The entry describes the earlier **Google-owned suite**, not the current foundation. No refreshed decision was found. | A foundation/stack handout and a poster lead. The foundation's components are used by some poster work; the foundation is not itself a poster project. |
| **OpenSRP** | An open-source community health platform; Ona's OpenSRP FHIR app is built on the Android FHIR SDK. The mPower FHIR Core/OpenSRP 2 fork declares Apache-2.0. | DPGA application 11241, reviewed **February 2024**, **expired February 2025**. No refreshed decision was found. | Underlies the mPower/BRAC FHIR work described in a poster lead. It is not itself a poster project. |
| **The 15 poster/banner projects** | Services and research presented at GDHF, read from photographs; none has a public poster or abstract page, and none was independently checked. | No current DPG registration was verified for any poster project. | The projects themselves. DPG status of a component does not extend to a service built on it. |
| **FHIR** | HL7's open standard for exchanging health data. | A standard, not a DPG. | Used by Open Health Stack, OpenSRP, the Bangladesh Core FHIR guide and several posters. FHIR use does not make a service open source or a DPG. |
| **openEHR** | An open specification for clinical records and querying. | A standard, not a DPG. | **No GDHF 2026 lead describes openEHR adoption.** The openEHR records are from EHRcon26 and Indigenous data-governance work; the graph links them by topic and reference, not by GDHF evidence. |

### Recognised then, current now?

The DPGA entries are real, dated recognitions; they are not permanent labels. Both entries
record an expiry, and both expired before GDHF 2026 (2-4 December 2026). Open Health Stack has
a pending refresher; OpenSRP's record shows no renewal. So the accurate statement is
"historical/lapsed DPG recognition", not "currently a DPG". The Open Health Stack entry also
describes the pre-foundation, Google-owned suite, so even its historical scope is not the same
as the Linux Foundation foundation described at the forum.

### Organisations and technologies the client found

- **Open Health Stack Foundation** (Linux Foundation): Google, WHO (non-voting observer),
  Anthropic, Endless Health, and other members/partners. FHIR Foundations, OHS Player, AI
  Commons; Kotlin FHIR, Kotlin FHIRPath, Android FHIR SDK (maintenance), Info Gateway, FHIR Data
  Pipes.
- **Ona / OpenSRP**, **mPower Social Enterprises**, and **BRAC** in Bangladesh: FHIR-compliant
  community health work, Android FHIR SDK and OpenSRP; the poster's chatbot is not shown to be
  open source.
- **Directorate General of Health Services, Bangladesh**: the Core FHIR Implementation Guide
  v0.5.0, Informative, maturity level 1, FHIR R4, with an ICD-11 section and a sandbox. This is
  an implementation guide, not a DPG or a deployed service.
- **Jacaranda Health**: PROMPTS maternal messaging and the published UlizaLlama model. The model
  is public but declares no licence; the service is not shown to be open source.
- Other poster leads: NUS, IPPF/Profamilia/Colab, Oxford University Clinical Research Unit
  Indonesia/SPHERES, HABTech, Makerere University/Uganda Cancer Institute, Summit Institute for
  Development, DataKind/Kajiado County, Prince of Songkla University, Nong Hin Hospital, UNU
  Global Health/Centre de Recherche en Santé de Nouna.

### Evidence and original sources

The client returned source URLs with each record. The load-bearing ones are:

- GDHF: <https://www.gdhf.digital/>, <https://www.gdhf.digital/programme>,
  <https://www.gdhf.digital/abstracts2026>
- Open Health Stack DPGA: <https://www.digitalpublicgoods.net/r/open-health-stack>,
  <https://app.digitalpublicgoods.net/a/12111>
- OpenSRP DPGA: <https://www.digitalpublicgoods.net/r/opensrp>,
  <https://app.digitalpublicgoods.net/a/11241>
- Open Health Stack: <https://ohs.foundation/>, <https://ohs.foundation/foundation>,
  <https://ohs.foundation/projects>, <https://ohs.foundation/members>,
  <https://docs.ohs.foundation/fhir-foundations/>
- Licences: <https://github.com/ohs-foundation/kotlin-fhir>,
  <https://raw.githubusercontent.com/ohs-foundation/fhir-gateway/main/LICENSE>
- Bangladesh Core FHIR: <https://fhir.dghs.gov.bd/core/>
- BRAC/mPower case study: <https://developers.google.com/open-health-stack/stories/mpower>;
  repositories: <https://github.com/Mpower-social>
- PROMPTS/UlizaLlama: <https://jacarandahealth.org/prompts/>,
  <https://huggingface.co/Jacaranda/UlizaLlama>
- DPG definitions: <https://www.digitalpublicgoods.net/registry>,
  <https://www.digitalpublicgoods.net/blog/a-practical-guide-to-the-dpg-standard>
- openEHR evidence (context only): <https://specifications.openehr.org/releases/RM/latest/ehr.html>,
  <https://specifications.openehr.org/releases/RM/latest/common.html>,
  <https://specifications.openehr.org/releases/QUERY/latest/AQL.html>,
  <https://openehr.org/about/origins>,
  <https://drsamheard.com/2026/08/27/the-history-of-openehr-before-the-revolution/>

## Uncertainty and gaps

- **Poster claims are not findings.** The 15 leads were read from photographs; the agenda is
  behind registration and no poster or abstract pages were found. Organisations, countries and
  results are the authors' self-reported claims. A country list for PROMPTS and a 1,082-concept
  terminology figure remain unresolved.
- **DPG status has a lifecycle.** Both registrations expired and neither has a refreshed
  decision in the retrieved evidence. Re-check the DPGA entries before citing either as current.
- **Scope drift.** The Open Health Stack entry names Google as owner and predates the Linux
  Foundation foundation; the current foundation and its three pillars are not what was reviewed.
- **Component openness is not service openness.** Only two Open Health Stack repositories were
  licence-checked; OHS Player and AI Commons licences were not. mPower's public repositories are
  mostly forks, and the chatbot on its poster has no identified repository. UlizaLlama has no
  declared licence, so it is not established as open source.
- **FHIR is not openEHR.** Several GDHF leads use FHIR; none describes openEHR adoption. The
  graph path between the GDHF question and the EHRcon26/openEHR records runs through
  `health-interoperability` and shared topics, not through a GDHF claim. Treating that path as
  evidence of openEHR at GDHF would be a category error.
- **Evidence types differ.** Simulations, stakeholder interviews, observational work and field
  reports are not interchangeable. The mPower cost and utilisation results are explicitly
  simulated; the pathology poster notes no live clinical workflow testing; several leads have
  no evaluation at all.
- **Unpublished neighbours.** Public records name related GDHF records that are still pending
  (`gdhf-2026-exhibit-leads`, `gdhf-2026-open-source-repositories`,
  `gdhf-2026-india-nha-abdm`; `gdhf-2026-policy-dialogue` is also pending but not referenced
  from this summary). The public server correctly refuses them, so those graph branches are
  unavailable until the review gate publishes them. The public records expose the pending ids
  but not their content.
- **No patient data.** Nothing in this run imported patient-level data.

## Conclusion

The general retrieval and graph tools are sufficient to answer the question without a
GDHF-specific capability: search finds the event records, `get_record` returns the evidence and
source URLs, and `get_neighbors` / `find_shared_sources` / `find_paths` expose the DPG, FHIR and
openEHR context. The evidence supports a narrow answer — **Open Health Stack and OpenSRP were
the DPGs with a GDHF connection, and both recognitions had lapsed by the forum dates** — while
making clear that no poster project itself is verified as a current DPG.
