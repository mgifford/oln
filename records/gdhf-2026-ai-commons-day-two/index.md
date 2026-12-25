# GDHF 2026 day two: inside the AI Commons for Global Health, on clinical decision support, AI evals, procurement and data sharing

- Record: `gdhf-2026-ai-commons-day-two`
- Type: resource
- Review: human-reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-03
- Updated: 2026-12-07
- AI assistance: Claude Code (Claude): transcribed the photographed slides, summarised the maintainer's machine transcript of the panel, checked the agenda, speakers, CHAI, Agency Fund, Endless, workshop-deck and foundation pages cited, and drafted this record; the maintainer supplied the photographs and the recording
- AI assistance: Claude Code (Claude): read the published procurement deck and calibrate.artpark.ai at the maintainer's request, checked the procurement paragraph against the deck, and drafted the corrections and additions; did not verify or approve them
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>

## Summary

The plenary 'Inside the AI Commons: What We Have Built and What Comes Next' on 3 December 2026. Amarynth Sichel (CHAI) explained why the clinical decision support group moved from a reference architecture to a few shared building blocks. Shubs Upadhyay and Fred Hersch set out a four-phase AI evaluation lifecycle and a white paper due in January 2027. Aman Dalmia (The Agency Fund) argued that governments should build their own evaluations before issuing a request for proposals. In the panel, audience members asked about the cost of AI against training health workers, whether federated learning really protects patient data, and supply chains. A panellist said a working group on AI cost-effectiveness is forming. The record draws on photographed slides and a machine transcript of the panel. The forum's agenda data, CHAI's launch post and an earlier workshop deck confirm the session, its planned speakers and the four working groups, but not the plans.

## Notes

Recorded on 3 December 2026, the forum's second day. The record draws on fifteen photographs of three talks and a machine transcript of the closing panel, both supplied by the maintainer. Slide wording is read from the photographs, not quoted from published decks. The first two talks carry the Open Health Stack Software Foundation (OHS-SF) and 'AI Commons for Global Health' marks, and the third carries the AI Commons mark. Speakers' names and affiliations match the forum's public speakers page and agenda data. The contact email addresses and chat invitations on the slides are left out.

The session. The forum's agenda data lists 'Inside the AI Commons: What We Have Built and What Comes Next', a 45-minute plenary from 9:05, livestreamed and sponsored. Each working group was to show 'the most useful thing they are ready to share' six months after launch. The data team would demonstrate aggregate data and federated learning as privacy-preserving ways to share health data. The evaluation group would present a lifecycle framework. The CDSS group would present candidate building blocks 'it proposes to release as open modules', and the government readiness group would show the Calibrate tool. A panel moderated by Temina Madon (The Agency Fund) would then look at 2027. The three photographed talks match that description, so the record treats them as parts of this plenary. The data team's talk, which the agenda gives to Mary-Anne (Annie) Hartley's lab (LiGHT, EPFL), was not photographed. Fred Hersch co-presented the evals talk but is not listed for this session; the agenda lists him for the OHS-SF session on 4 December. Two panellists were from The Agency Fund: Temina Madon, who moderated, and Aman Dalmia. The agenda also lists Rubayat Khan of Endless Foundation, one of the three founding organisations. The maintainer does not recall Endless on the panel and the transcript does not settle it, so the listing is not taken as evidence that he spoke.

Clinical decision support working group. Amarynth Sichel of the Clinton Health Access Initiative (CHAI) presented a working group on clinical decision support systems (CDSS). Under 'From blueprint to building blocks', the group started out to build a reference architecture for CDSS: innovators were learning the same lessons in isolation, LLM-enabled CDSS needs different design choices, and a reference would give everyone a starting point. An 'AHTS workshop', an innovators showcase and interviews taught three things: everyone needs something slightly different, bottlenecks shift every six months and faster each time, and demand signals matter. The group landed instead on specific building blocks where 'the Commons' can support innovators, and on space for builders to share practice and 'build shared muscle'.

Six principles define a problem as 'CDSS-working-group-shaped':
1\. Everyone has it and no one competes on it.
2\. It is driven by innovator insights.
3\. Many builders benefit.
4\. No one else already owns it: 'Evals, Data, WHO and OHS aren't already covering it'.
5\. It builds on standards that work, suggesting light 'small s' standards where none exist.
6\. Several teams want it and a partner will lead and help fund it.

The priorities slide assigns a call to each candidate building block:
\- Input capture: handed off to the Data and Evals groups.
\- Knowledge and grounding: a priority, landing as localisation of guidelines plus local context, coordinated with WHO SMART and 'Assured AI'.
\- Clinical reasoning core: a practice, sharing deterministic-versus-LLM design lessons.
\- Routing and facility context: split, with facility context going to localisation and routing to builders.
\- Safety and guardrails: a priority, as a guardrail and escalation pattern, with privacy going to the Data group.
\- Data and interoperability: a priority, as solutions-to-EMR middleware, coordinated with OHS-SF and OpenMRS.
\- Deployment: a constraint, meaning offline use and cost optimisation.

The Commons would work on three inputs:
\- Localisation: facility context and machine-readable guidelines. Problems named: each builder writes its own localisation specs, SMART content errors have no owner, and tools cannot see local stock or referrals.
\- Solutions-to-EMR middleware. Problems named: teams build their own EMR bridges, there is no shared FHIR pattern, and many tools are not FHIR-based. Proposed: a reference pattern with OHS and reuse of OpenMRS concept mapping.
\- A guardrail and escalation pattern: when to hard-stop, label or escalate, building on 'guardrail concepts from Fred and others'. Problems named: human review erodes over time and false alarms cost clinician trust.

Practice areas, where groups would 'build muscle together':
\- The split between a deterministic rules floor and LLM design.
\- Keeping pace as models change: regular model-update sessions and shared model comparisons.
\- Cost-lean, offline-first design: 'subsidized tokens won't last', so cost-per-interaction benchmarks and offline deployment patterns.
\- 'Small s' terminology standards: a minimum terminology dictionary and shared AI mapping tools, because mapping to SNOMED, ICD and LOINC is slow and done team by team.
Differential diagnosis, triage and treatment planning, care-level routing, and 'the CDS app and its UX' are marked as products that innovators own, not the Commons.

AI evaluation across the lifecycle. Dr Shubs Upadhyay of Global Perspectives on Digital Health and Fred Hersch of Google presented 'AI evals across the lifecycle: the shared tooling and best practice that makes it easier to deploy safe, effective AI for global health', dated GDHF Bangkok, 3 December 2026. The lifecycle has four phases: defining good, model selection, application development and staging, and monitoring and continuous quality improvement. This matches the four-phase draft handed out on day one (see gdhf-2026-exhibit-leads). The plan runs in three stages: consult and map from October to December 2026, with fortnightly calls from a first-phase kick-off on 26 October; publish and propose in January 2027, with a white paper; and build and steward 'from month 5', with a fortnightly technical group, open modules, an eval playbook and ongoing learning. Participants can co-design (stress-test the framework, map personas and journeys), demo an eval harness or rubric in a ten-minute slot, or contribute to the white paper and lead a technical workstream. The closing slide points to the foundation's get-involved and community pages and shows its July 2026 launch post, 'Building blocks for the future of global digital health'.

Evaluating AI before procurement. Aman Dalmia of The Agency Fund presented a procurement talk. Its deck of 24 slides was later published on his website, with speaker notes and no licence or date shown (see sources). This paragraph was checked against it on 5 December 2026 and paraphrases it. Slide 2 is headed 'Governments must select best-fit AI solutions for health systems'. Its points:
\- Many governments lack clear procurement guidelines for AI-for-health solutions.
\- The priority is avoiding harm: wrong medical advice, unsafe responses and political answers.
\- '4 of 4 teams we interviewed said evaluations are a key bottleneck'.
\- Decision cycles take about three years, and 'solutions are sometimes selected based on networks, not evidence'.
The common procurement workflow shown has five steps: a vendor intake form, committee review on historical data and voting, a pre-pilot on the buyer's own data, a pilot in selected clinical units, and wide-scale deployment with monitoring. The working group first planned a procurement playbook. Because procurers already follow a workflow like this one, it now tests a tool that fits into it, starting with evaluation, which the deck calls the critical piece. Under 'Vendors test on their own data', three vendors report 95, 97 and 92 per cent. The slide says those scores cannot be compared, because each vendor chose its own data. Buyers cannot see which scenarios, languages or risky cases were tested, '95% accurate' means something different for each vendor, and the tests may not match the buyer's health workers, languages or guidelines.
Before the request for proposals, procurers should build their own evaluation, independent of vendors, in three steps: define test cases (the scenarios the deployed AI must handle well), define success criteria for each case, and build 'aligned LLM judges', automated evaluation that agrees with the buyer's experts. A further slide warns that procurers 'can't blindly trust an LLM judge'. Its two examples of bias: judges prefer longer responses even when a shorter one is better, and they prefer their own model family. In the illustration, an OpenAI model judge gives an OpenAI response 9 out of 10 and an equally good Anthropic response 6 out of 10; the slide does not name the models or the test set. The rest of the deck works through the method with a maternal health assistant. Two experts label the same response differently. On medical accuracy the experts agree with each other 63% of the time and the LLM judge agrees with them 50% of the time, so the criteria are fixed first and the judge is revised until agreement reaches 95%. Test cases come from real conversations, unusual cases, and synthetic out-of-scope and unsafe requests, with examples in Hindi, Kannada and Tamil. The success criteria and some example cases (350 in the slide) are published with the request for proposals so vendors can practise. The final set (2,000 tests in the slide) is kept private and held by the government. Every vendor is then compared on the same set for quality, safety, latency and cost, and by subgroup, for example Kannada cases or danger signs. Most procurers have no in-house data scientists, so the deck suggests an evaluation partner, noting that US health systems use companies such as Qualified Health. One slide shows the results being explored by connecting Calibrate to Claude. Vendors A, B and C and their scores are illustrations, and one results slide is marked 'Example'. The deck does not say whether the agreement figures come from a real exercise.
The closing ask is for introductions to governments or teams about to buy a health AI solution who are willing to try and co-create Calibrate for their procurement needs. The approved version of this paragraph, read from a photograph, said 'an evaluation calibrated to their procurement needs'; the deck names the tool. The last slide points to Calibrate at calibrate.artpark.ai (see gdhf-2026-ai-evals-four-levels). Disclosure: this paragraph was revised with Claude Code, an Anthropic product, and Anthropic makes Claude, the AI tool the deck shows.

What the foundation publishes. On 3 December 2026 its projects page lists AI Commons as an active pillar, 'developed with the WHO and ecosystem partners'. That pillar includes an active verifiable-AI partnership with WHO and active 'Evals & Benchmarks' work on 'open tooling and shared datasets'. Its community page says working groups are forming under AI Commons. No page found describes the CDSS working group, the evals timeline or the white paper. The forum programme also lists a Penda Health session on lessons from 'the first pragmatic RCT of an LLM clinical decision support system in African primary care'; it was not attended or checked.

Background from the organisers. CHAI's launch post of 9 July 2026 says CHAI, the Agency Fund and Endless Network launched the AI Commons after a convening at the Rockefeller Foundation's Bellagio Center. It names four working groups, each producing 'open, collaborative resources':
\- Data exchange: a marketplace 'grounded in fair value exchange', with tools for data privacy and safety.
\- Clinical decision support architecture: 'a free design blueprint'.
\- Evaluations: tools to test whether an AI tool works in a given context, before and after deployment.
\- Procurement: 'reusable guidance' to help governments acquire AI that fits their health systems.
A public deck from an AI Commons workshop at the Africa Health Tech Summit 2026 in Kigali, given before GDHF, adds detail:
\- 23 leaders met over three days. They prioritised work by three tests: speed (can it move within 18 months?), need, and whether a gap is 'Commons-shaped'.
\- The working groups are 'tied to specific deliverables and will be spun down when done'.
\- The data group's answer to data that is hard to find, share or govern is 'NOT another centralized repository'.
\- The evals group is 'hosted in OHS-SF'. It builds on gHBench, a benchmarking effort the deck says is led by PATH, MLCommons, WHO, OHS-SF, CHAI, Google, Anthropic and others, and includes a 'federated harness'.
\- The procurement group is 'starting in Asia' with WHO-SEARO, the Indian School of Business (a business school in India) and Ashoka University. Its slide on why AI needs different procurement asks contracts to account for variable running costs and to avoid vendor lock-in.
Between that workshop and GDHF the plans moved:
\- The CDSS group's reference architecture of 40 candidate blocks in eight layers became a few shared building blocks ('From blueprint to building blocks').
\- The evals lifecycle grew from three phases to four, adding 'defining good'.
\- The evals kick-off is given as 20 October in the deck and 26 October on the GDHF slide.

Panel and audience questions, from a machine transcript. The maintainer recorded the end of the session with an automatic transcription app. The transcript starts during the panellists' closing remarks, has many recognition errors and labels voices, not people. What follows is paraphrase, not quotation. A point is attributed only where the transcript or the agenda makes the speaker clear, and audience members are not named.
\- One panellist described a tension between how academic groups approach evaluation from first principles and what can be implemented in operational settings with many constraints. They asked people in implementation science and in monitoring, evaluation and learning to join, and asked teams to share problems they face, such as monitoring a tool at scale.
\- The last panellist's remarks match Aman Dalmia's closing slide. The group has a hypothesis of what an ideal procurement flow looks like and wants governments to try it and co-create it. The technical pieces are in place, agreeing with an earlier panellist the transcript calls Annie, and now need to be applied. Feedback is wanted from researchers, government agencies and others.
\- An audience member who works closely with governments asked two questions. First, procurement needs costing as well as evaluation: what does AI decision support cost over many years, compared with training midwives, doctors and other health workers? Second, can a model trained by federated learning be worked backwards to recover patient data?
\- A second audience member, speaking partly in another language, asked whether the work goes beyond clinical decision-making, for example to supply chains. They also asked how to work with governments that can put little capacity into procurement. Their own group had co-created evaluation criteria with government using few tools.
\- On costing, a panellist said a new working group on sharing evidence of AI cost-effectiveness, with costing a critical part, was forming but not yet announced, and that costing might need its own group.
\- On federated learning, the answer came from the panellist the transcript calls Annie. In the agenda that is Annie Hartley, whose lab leads the data work. Federated learning is not a panacea, because a model trained on patient data can reveal details about individual patients. Methods such as differential privacy add noise and give mathematical guarantees that the training data cannot be recovered. These methods are well established.
\- On supply chains, a panellist said the AI Commons has no specific supply chain work yet and invited a conversation. They named an intersection: clinical decision support needs to know whether a medicine is in stock, or it may recommend something the provider and patient cannot act on. That matches the CDSS slide's 'tools cannot see local stock or referrals'.
\- At the close, a panellist mentioned a working-group workshop that afternoon and an AI Commons website with progress, meetings and a Discord server. The group wants people to lead or join working groups and people with problems to work through them with others. The website's address is not clear in the transcript. The maintainer expects the AI Commons site to be reached from CHAI's launch post, which is cited here; no separate site was found on 3 December. The workshop was not found in the public agenda data.

Editorial reading, not a source claim. The CDSS group draws an explicit line: shared inputs and practice in the Commons, clinical products and their interfaces with each innovator. That line decides what will be open. Localisation files, middleware patterns and guardrail patterns could be shared, while the apps clinicians use may not be, and accessibility for clinicians and patients who are disabled then rests with each product. No slide photographed mentions accessibility. 'SMART content errors, no owner' echoes the stewardship gap in WHO's SMART Guidelines tooling (who-smart-guidelines). Solutions-to-EMR middleware and a minimum terminology dictionary sit close to the WHO-ITU DPI-H draft's Computable Decision Support Engine, Terminology Service and Logical Information Model Repository. 'Cost-lean, offline-first' and 'subsidized tokens won't last' treat sustainability as cost; the energy or environmental footprint of model use is not mentioned, although offline and smaller local models bear on both.

Editorial reading, not a source claim. The procurement argument has a direct parallel in accessibility. A vendor's own accessibility conformance report also describes tests the buyer did not choose, on content, assistive technologies and users the buyer cannot see. The remedy proposed for AI works there too: buyer-defined test cases, success criteria and checks run on the buyer's own context before award. None of the three talks' photographed slides mentions accessibility. 'Unsafe responses' and 'wrong medical advice' are the harms named, not exclusion of disabled health workers or patients. Test cases written by procurers could include them.

Editorial reading, not a source claim. The audience's costing question goes further than the procurement deck's 'variable cost accounted for in the contracts'. It compares AI with the people it might support or replace, over a system's life. Neither the question nor the answers, in the part transcribed, mention energy or environmental cost, or accessibility. The launch post promises 'open, collaborative resources' and 'a free design blueprint' but names no licence. Calibrate's site calls it open source and names its repository, artpark-sahai-org/calibrate, whose licence was not checked. Whether the CDSS building blocks, the evals playbook and the procurement playbook will carry open licences is still the question to ask.

## Claims

### Amarynth Sichel of CHAI, Shubs Upadhyay of Global Perspectives on Digital Health, Fred Hersch of Google and Aman Dalmia of The Agency Fund were speakers at GDHF 2026.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.gdhf.digital/speakers-2026>): The speakers page lists all four names with these affiliations.
  - Limitation: The page does not say which session each spoke in; the session details come from photographs.
- Supports — [primary-documentation](<https://www.gdhf.digital/js/agenda-2026.js>): The agenda data lists Sichel, Upadhyay and Dalmia as speakers in the AI Commons plenary.
- Supports — [primary-documentation](<https://www.agency.fund/team>): The Agency Fund's team page lists Aman Dalmia.

### The Open Health Stack Software Foundation lists AI Commons, including evals and benchmarks work, as active, with working groups forming.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://ohs.foundation/projects>): The projects page marks AI Commons and its Evals & Benchmarks work as active.
  - Limitation: The foundation's own description; no repository or published evals tooling was linked from that section when read.
- Supports — [primary-documentation](<https://ohs.foundation/community>): The community page says working groups are forming under the AI Commons pillar.

### The GDHF 2026 agenda lists the plenary 'Inside the AI Commons: What We Have Built and What Comes Next' on 3 December 2026, with Rubayat Khan, Mary-Anne (Annie) Hartley, Shubs Upadhyay, Amarynth Sichel, Temina Madon as panel moderator, and Aman Dalmia.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.gdhf.digital/js/agenda-2026.js>): The forum's agenda data lists the session, its time and its six speakers, and names Temina Madon as the panel's moderator.
  - Limitation: This is the agenda as planned. Fred Hersch, who co-presented the evals talk on the photographed slides, is not listed for this session. The maintainer does not recall Endless (Rubayat Khan) on the panel.

### CHAI, The Agency Fund and Endless Network launched the AI Commons for Global Health in July 2026 with four working groups: data exchange, clinical decision support, evaluations and procurement.

- Claim review: unreviewed by none recorded, not dated
- Supports — [primary-documentation](<https://www.clintonhealthaccess.org/blog/ai-commons-for-global-health/>): CHAI's launch post names the three founding organisations and the four working groups.
  - Limitation: An organiser's own announcement. It does not say who leads each group or what licence outputs will carry.
- Supports — [primary-documentation](<https://docs.google.com/presentation/d/1JzYIEVW2tTf4cj69xwoK6tDIHOYF76Ve/htmlpresent>): The workshop deck lists the same four groups (data, CDSS, AI evals, procurement) and their leads.
  - Limitation: Undated apart from upcoming dates in October; slides, not a published plan.

### The Agency Fund's procurement talk at the AI Commons plenary advises governments to build their own evaluation, independent of vendors, before a request for proposals: test cases, success criteria and LLM judges aligned with their own experts, so that every vendor is evaluated on the same test.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [GDHF 2026 speakers](<https://www.gdhf.digital/speakers-2026>)
  - Lists Amarynth Sichel (Clinton Health Access Initiative), Shubs Upadhyay (Global Perspectives on Digital Health), Fred Hersch (Google), Aman Dalmia and Temina Madon (The Agency Fund) and Rubayat Khan (Endless Foundation). Some names, including Sichel, Upadhyay and Madon, are added by the page's script from a list of late additions. It gives no session titles.
  - Revision: read 2026-12-03
- [Open Health Stack Software Foundation: Projects](<https://ohs.foundation/projects>)
  - AI Commons is listed as an active pillar developed with WHO, with an active WHO verifiable-AI partnership and active Evals & Benchmarks work. No CDSS working group is listed.
  - Revision: read 2026-12-03
- [Open Health Stack Software Foundation: Community](<https://ohs.foundation/community>)
  - Working groups are forming under AI Commons; the page also announced a planned community gathering at GDHF '26.
  - Revision: read 2026-12-03
- [Building blocks for the future of global digital health — introducing the OHS Software Foundation](<https://ohs.foundation/blog/blog-launch-announcement>)
  - The foundation's launch post of 9 July 2026, whose title appears on the closing slide of the evals talk. Not read in full for this record.
- [GDHF 2026 programme](<https://www.gdhf.digital/programme>)
  - Lists a Penda Health session on a pragmatic randomised trial of an LLM clinical decision support system in African primary care; the CDSS and evals talks are not listed on the public page.
- [GDHF 2026 agenda data (loaded by the public speakers page)](<https://www.gdhf.digital/js/agenda-2026.js>)
  - Session s209, 'Inside the AI Commons: What We Have Built and What Comes Next': 3 December 2026, 9:05 to 9:50, plenary, hybrid livestream, sponsored session. Speakers: Rubayat Khan (Endless Foundation), Mary-Anne (Annie) Hartley (LiGHT, EPFL), Shubs Upadhyay, Amarynth Sichel, Temina Madon (co-founder, The Agency Fund) and Aman Dalmia. The description says the data team would demonstrate aggregate data and federated learning as two privacy-preserving ways to share health data. It says the government readiness group would show the Calibrate tool for AI procurement, and Temina Madon would moderate a panel on 2027. Hartley's biography says her lab leads the technical work on the Data Commons. Dalmia's says he created Calibrate, 'an open-source platform for evaluating AI agents built for non-profits'.
  - Revision: read 2026-12-03
- [AI Commons for Global Health: Building AI that works for everyone](<https://www.clintonhealthaccess.org/blog/ai-commons-for-global-health/>)
  - CHAI, the Agency Fund and Endless Network launched the AI Commons for Global Health after a convening at the Rockefeller Foundation's Bellagio Center. Four working groups are active, 'each designed to produce open, collaborative resources'. They cover data exchange (a marketplace 'grounded in fair value exchange', with privacy and safety tools), clinical decision support architecture ('a free design blueprint'), evaluations, and procurement ('reusable guidance' for governments). No licence is named.
  - Revision: published 2026-07-09; read 2026-12-03
- [AI Commons for Global Health Workshop, Africa Health Tech Summit 2026, Kigali (slides)](<https://docs.google.com/presentation/d/1JzYIEVW2tTf4cj69xwoK6tDIHOYF76Ve/htmlpresent>)
  - A 33-slide public workshop deck, given before GDHF. It names Aman Dalmia, Amarynth Sichel, Annie Hartley (LiGHT / EPFL), Gustav Praekelt (Turn.io) and Rubayat Khan (Endless Network). It describes four working groups 'tied to specific deliverables', which 'will be spun down when done'. The data group is 'NOT another centralized repository'. The CDSS group drafted a reference architecture of 40 candidate blocks in eight layers. The evals group, 'hosted in OHS-SF', uses a three-phase lifecycle and builds on gHBench. The procurement group is 'starting in Asia' with WHO-SEARO, the Indian School of Business and Ashoka University.
  - Revision: read 2026-12-03
- [The Agency Fund](<https://www.agency.fund/>)
  - The Agency Fund's home page: 'Placing Science and Technology in the Service of Human Agency'. It funds and runs research and development on human agency, including with AI. The home page does not mention the AI Commons or Calibrate.
  - Revision: read 2026-12-03
- [The Agency Fund: Our Team](<https://www.agency.fund/team>)
  - Lists Aman Dalmia in the technical team and Temina Madon on the board of directors.
  - Revision: read 2026-12-03
- [Health & Endless](<https://endlessglobal.com/our-focus-on-health>)
  - Endless's health programme page. It names Rubayat Khan as Program Director, Health, and describes investments in AI and digital tools for primary care, including a Penda Health chatbot for patients with chronic conditions. It does not mention the AI Commons. CHAI's launch post calls the organisation Endless Network; the GDHF agenda calls it Endless Foundation.
  - Revision: read 2026-12-03
- [Procurement · Inside the AI Commons (The Agency Fund, slides)](<https://www.amandalmia.com/ai-commons-gdhf-calibrate-procurement/>)
  - The procurement talk from the AI Commons plenary at GDHF 2026, as a 24-slide web deck with speaker notes, presented by Aman Dalmia, AI Lead at The Agency Fund. It argues that governments should build their own vendor-independent evaluation before a request for proposals: test cases, success criteria and LLM judges aligned with their experts. It works this through with a maternal health example, proposes a public example set and a private final set held by the government, and asks for introductions to governments about to buy a health AI solution to co-create Calibrate. No licence or date is shown.
  - Revision: read 2026-12-05
- [Calibrate: AI agent evaluation for non-profits](<https://calibrate.artpark.ai/>)
  - The home page of Calibrate, the tool the procurement deck asks governments to co-create. It calls Calibrate open source, built by ARTPARK at IISc and funded by the Government of Karnataka, and names artpark-sahai-org/calibrate on GitHub as its full codebase.
  - Revision: read 2026-12-05

## Related records

- [health-open-health-stack](<https://mgifford.github.io/oln/records/health-open-health-stack/>)
- [gdhf-2026-exhibit-leads](<https://mgifford.github.io/oln/records/gdhf-2026-exhibit-leads/>)
- [who-smart-guidelines](<https://mgifford.github.io/oln/records/who-smart-guidelines/>)
- [who-dpi-h-reference-architecture](<https://mgifford.github.io/oln/records/who-dpi-h-reference-architecture/>)
- [gdhf-2026-summary](<https://mgifford.github.io/oln/records/gdhf-2026-summary/>)
- [gdhf-2026-open-source-status](<https://mgifford.github.io/oln/records/gdhf-2026-open-source-status/>)
- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)
- [gov-oss-procurement](<https://mgifford.github.io/oln/records/gov-oss-procurement/>)

## Next steps

Look for the evals white paper in January 2027, any published CDSS working group charter, the procurement playbook and the announcement of the AI cost-effectiveness working group. Read Calibrate's repository (artpark-sahai-org/calibrate) and its licence, and check CHAI's launch post for a link to an AI Commons site. Check whether the shared building blocks (localisation files, EMR middleware pattern, guardrail pattern, terminology dictionary) are released under an open licence. Check the Data Commons' terms for 'fair value exchange'. The 4 December workshop 'Navigating Challenges in Evaluating Health AI for Impact' (J-PAL, APHRC, The Agency Fund) may add to the evals material. Ask the groups whether accessibility and the environmental cost of model use are in scope, and whether procurers' test cases could include disabled health workers and patients. Ask whether the procurement deck may be reused, and under what licence.

## Cite this record

Mike Gifford. "GDHF 2026 day two: inside the AI Commons for Global Health, on clinical decision support, AI evals, procurement and data sharing." Mike Gifford \| Open Learning Network, 2026-12-07. https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/

Stable identifier: `gdhf-2026-ai-commons-day-two`
