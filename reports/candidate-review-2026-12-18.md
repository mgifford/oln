# Candidate review: 16 links, 2026-12-18

Read the 16 submitted links, fetched the pages and a few linked primary documents, and
checked them against OLN's inclusion rules. Twelve new pending records cover 14 of the
16 links. One link is already covered by an existing record. One link was not recorded.

Lessons: [candidate review lessons](../docs/audit/2026-12-18-candidate-review-lessons.md).

Nothing here was approved, published, verified or passed through a full human review.
All 12 records have `visibility: public`, `review_status: pending` and
`verification: unverified`. Fetch copies and link-check JSON are in
`local/candidate-review-2026-12-18/` (not committed).

## New pending records

| Submitted link | Record | What it is |
|---|---|---|
| https://civic.bot/ | [civic-bot](../knowledge/civic-bot.json) | Civic Studio address lookup and an MCP server for government layers |
| https://jurisdictional.org/skill | [jurisdictional](../knowledge/jurisdictional.json) | Open U.S. government directory, API, MCP server and skill |
| https://github.com/dcgoodwin2112/opendata-agent-check | [portalscope](../knowledge/portalscope.json) | PortalScope: checks whether a DKAN/CKAN portal serves AI agents |
| https://digitalaccessibility.uoregon.edu/guidelines/ai-blocking | [uo-ai-countermeasures](../knowledge/uo-ai-countermeasures.json) | University of Oregon guide to AI countermeasures and disability access |
| https://thinkingmachines.ai/news/inkling-2-mini/ | [inkling-2-mini](../knowledge/inkling-2-mini.json) | Open-weights looped model, benchmarks and monitorability claims |
| https://github.com/atlanai/ai-registry | [atlan-ai-registry](../knowledge/atlan-ai-registry.json) | Draft file specification and CLI for agent/skill registries |
| https://www.redhat.com/en/blog/trustworthy-ai-starts-community-governance | [ai-assisted-contribution-governance](../knowledge/ai-assisted-contribution-governance.json) | Community governance for AI-assisted contributions |
| https://www.eff.org/deeplinks/2026/10/new-records-obtained-eff-expose-more-problems-medicares-ai-experiment | [eff-medicare-wiser](../knowledge/eff-medicare-wiser.json) | EFF records on Medicare's WISeR AI prior-authorization model |
| https://dark-matter-labs.github.io/ino-learning-system/ | [ino-learning-system](../knowledge/ino-learning-system.json) | d.INO federated wiki for inquiry-native organising |
| https://civilizationaloptionality.substack.com/p/how-our-shape-of-collaboration-is | same record, second source | First-person account of d.INO's design and governance |
| http://aipotluck.org/ | [ai-potluck](../knowledge/ai-potluck.json) | AI Potluck, Alpha and the Open Source AI Gap Map |
| https://www.currentai.org/blogs/alphav2-makeaiyours | same record, second source | Current AI's Alpha v0.2 release post, 29 October 2026 |
| https://otari.ai/ | [otari](../knowledge/otari.json) | Mozilla AI's Apache-2.0 gateway for models, keys and budgets |
| https://github.com/google-research/harness2 | [harness2](../knowledge/harness2.json) | Recursive agent harnessing framework and paper |

Two submitted URLs redirect: `opendata-agent-check` now goes to
`dcgoodwin2112/portalscope`, and `otari.ai` now goes to a Mozilla AI product page. The
records cite the current repository for PortalScope and the GitHub repository for Otari.

## Already covered

- https://gooey.ai/ is covered by the existing approved record
  [gooey-ai](../knowledge/gooey-ai.json) (`needs_review: true`). The existing record
  already cites the Digital Public Goods registry, health page, EcoCost and repository
  material. No duplicate record was made.

## Not recorded

- https://www.aboutamazon.com/amazon-ergo is a company product announcement for Amazon
  Ergo. It reports its own benchmark results and prices and links to the model download.
  This is a vendor sales announcement rather than independent evidence; OLN's governance
  says not to link vendor sales pages or company marketing blogs. Revisit only with
  independent evidence, an audit, a research paper or a procurement record.

## Points left open in the records

- **Jurisdictional:** the skill page says changes appear in real time, while the About
  and developer pages say contributions and proposed changes are reviewed before they
  publish. No contribution was submitted to test which happens.
- **AI Potluck:** the Gap Map total is 1,351 on the home page, more than 60,000 in the
  v0.2 post, and 88,427 on the roadmap. Partner counts are 19 in the post and 24 on the
  roadmap. The post dates v0.3 to January 2027 and v0.4 to April 2027; the roadmap says
  February and May 2027.
- **Inkling 2 Mini:** all benchmark and monitorability results are the publisher's own
  (some table cells from public leaderboards). The model was not downloaded or run.
- **EFF / Medicare:** the underlying DocumentCloud records were not read; EFF and CMS are
  each a party to the account.
- **d.INO:** the article calls inquiry-native organising a hypothesis and says most
  commons content came from one wiki. Figures are the project's own; the technical page
  says some are typed in and not yet reproduced by its script.

## What was checked

- All source URLs in the 12 new records returned an HTTP success response in
  `check-links` on 2026-12-18. The Fedora policy URL returns a challenge page rather
  than the policy; the record says so and does not quote its terms.
- Evidence quotes were checked against the local page captures.
- `python3 scripts/oln.py validate`: 0 errors, the same 2 pre-existing terminology warnings.
- `python3 -m unittest discover -s tests -b`: 657 tests pass.
- No record was approved. `python3 scripts/oln.py review` is the next human step.
