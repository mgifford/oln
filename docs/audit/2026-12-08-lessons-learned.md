# Lessons learned — 2026-12-08

This note records what the A3 publication, accessibility and release work taught. It is an
inventory, not a claim that every lesson is already encoded in a test.

## Publication is not verification

Thirty GovStack records were published with `needs_review` at the maintainer's direction. That
made the uncertainty visible without pretending the source review or verification was complete.
The public label, the review manifest and the per-record limitations all had to agree.

**Rule:** if publication is authorised before the remaining checks, use `needs_review`, keep the
manifest honest, and do not describe the record as verified.
**Guard:** `tests/test_build.py` and the record pages assert that `needs_review` is rendered; the
review manifest records the disposition for every record.

## Resolve a fact at its source, not by guessing

The compliance list's `-1` looked like an undocumented "unassessed" value. The testing-webapp
source at commit `acc2b8e66c1d` defines it as `SpecificationComplianceLevel.NA`, displayed as
N/A and used as a default. That is a stronger answer than a plausible guess, but it still cannot
tell why a particular row is NA.

**Rule:** when a code or status is ambiguous, find the producer's code or schema. Record what the
source establishes and what it does not.
**Guard:** the compliance record's claim, evidence and verification note now name the source and
commit.

## An absent public mapping is not a mapping

No GovStack source connected the legacy Level 1/Level 2 model to the 2.x 100% REQUIRED model.
OLN recorded an **accepted divergence** instead of inventing a migration or choosing an
authoritative model on GovStack's behalf.

**Rule:** when the publisher has not resolved a conflict, state the reader's safe handling rule
and label it as OLN's decision, not the publisher's.
**Guard:** the disagreement record's `reconciliation` is `accepted-divergence`, and the summary
says the internal migration is not established.

## "No licence file" is not "no licence"

Eight GovSpecs 2.0 repositories were scanned at recorded commits. None contained a `LICENSE`,
`COPYING` or `NOTICE` file or licence text. That is a file-level finding, not legal advice, and it
does not prove permission cannot exist elsewhere.

**Rule:** distinguish stated policy, detected licence, and permission for the specific artefact.
Never infer reuse permission from a general open-source statement.
**Guard:** the GovStack record lists the eight repositories and commits and says reuse permission
is unclear.

## Do not manufacture the human review

The B4 authoring page was approved as a **draft** by the maintainer. A clinical or accessibility
practitioner review was not recorded, so the page still says it is required before use with
patients.

**Rule:** an owner's approval to publish a draft is not a clinician's review or an accessibility
practitioner's review. Record only the review that happened.
**Guard:** the page status, `docs/HUMAN-TODO.md` item 9 and the limitations keep the distinction.

## AI labels are not compliance labels

`AGENTS.md` reduced the risk of a false claim, but automated output still needed a person to
decide what was published. `needs_review` was the mechanism that let publication proceed without
turning model assistance into a verification claim.

**Rule:** separate drafting, editorial approval, verification and conformance. Do not let one
label stand in for another.

## Accessibility work needs content-scale tests

Adding 30 record cards changed the homepage enough that the existing 200% text check found a
361px scroll width at a 320px viewport. The new long record titles exposed missing wrapping in the
library sections. The fix was a narrow `overflow-wrap`/`min-width` rule, not a hidden horizontal
scrollbar.

**Rule:** rerun 200% text and 320px reflow after a content bulk change, not only after a CSS
change.
**Guard:** `scripts/browser_smoke.py` now covers the homepage, a published GovStack record,
learning and accessibility pages.

## Scope feature CSS to the page that needs it

The collaboration styles initially went into the global inline stylesheet, growing every page.
They now ship only with the Learning page. The homepage returned to about 84 KB rather than
carrying the SVG layout CSS on every page.

**Rule:** global CSS is a page-weight decision. Put feature CSS behind the page that uses it when
the template supports it.

## A supplementary SVG still needs a real text representation

The collaboration map uses short labels and a controlled layout. Its first version clipped
resource labels at the SVG edges and pushed boxes outside the viewBox. The fix was shorter
display labels in the data and adjusted positions. The HTML list remains the source of meaning;
the SVG is `aria-hidden`, has no focusable elements and is hidden on narrow screens.

**Rule:** generate both the visual and the semantic list from the same data, and test the list
links rather than the drawing.
**Guard:** `tests/test_learning_themes.py` checks the list, the SVG hidden state and the absence
of links inside the SVG.

## Higher contrast is a token change, not a claim

The light and dark muted tokens were adjusted so normal text meets 7:1 on the token surfaces.
That is an implementation improvement, not site-wide AAA conformance. The accessibility policy
still separates target, criteria, results, failures and untested areas.

**Rule:** change the token, update the contrast report, and keep the conformance claim separate.

## A shell comment can become a command argument

Pasting:

```sh
npx wrangler logout        # only if an old/wrong session is stuck
```

passed the comment words to Wrangler as unknown arguments in the maintainer's zsh. The logout
still ran, but the error was noise.

**Rule:** put shell comments on their own line.

## `npm run` argument passing and command paths

`npm run verify` without a URL prints usage; it needs:

```sh
npm run verify -- https://oln-mcp.mike-gifford.workers.dev
```

`mcp-probe` is not a global executable. It is:

```sh
python3 scripts/oln.py mcp-probe <endpoint>
```

from the repository root.

**Rule:** copy the full invocation from the repository docs, including the argument separator and
the working directory.

## Backticks in a double-quoted `--body` are command substitution

A `gh pr create --body "..."` call executed the backtick-quoted words before GitHub received the
body, leaving a PR with missing code spans. The fix was to write the body to a file and use
`--body-file`.

**Rule:** never put Markdown code spans in a double-quoted shell argument. Use a body file.

## The deployment can lag the branch

The Pages workflow succeeded before `gh-pages` and the CDN reflected the new files. The live
`/records/index.json` still said 100 records while `origin/gh-pages` already said 130. Checking
`gh-pages` and the Pages build status separated "not deployed" from "cache/propagation delay".

**Rule:** verify the published branch, the Pages build and the cache-busted live URL separately.
Do not call a deploy broken from one cached response.

## Release credentials are a human boundary

The Worker deploy needed interactive Cloudflare OAuth. The MCP Registry needed GitHub device
authorisation. The agent could prepare, verify and document, but could not complete those
authorisations in a non-interactive session.

**Rule:** identify the exact login boundary early. Prepare commands, then ask the owner for the
interactive step; do not pretend a deploy or registry entry happened.

## Record the deployed list separately from the contract

The shared contract had 15 tools before the Worker did. `config/mcp-deployed-tools.json` kept the
deployed 14-tool snapshot, and the site's `.well-known/mcp.json` and `llms.txt` were generated
from it. Only after the deploy and probe did the config, site and docs move to 15.

**Rule:** the contract is the desired interface; the deployed snapshot is evidence. Never make
the snapshot claim a deployment that has not happened.

## Post-merge documentation needs its own pass

The A3 PR merged with docs that still said the branch was open. A small post-merge PR corrected
the branch, commit and deployment state. The same happened again when the Worker release status
changed.

**Rule:** after a merge or release, check `STATUS`, `HANDOVER` and the dated handover for stale
branch/commit/deployment claims.

## Branch cleanup needs a merge check, not a date

The repository had dozens of merged branches plus four older unmerged ones. Merged branches can
be deleted after checking `main`; unmerged branches and stashes may contain work that never
landed and need a separate decision.

**Rule:** delete only branches whose commits are in `main`. Keep unmerged branches and stashes
until their content is reviewed.

## What remains

- 30 GovStack records carry `needs_review`; clearing the label is a human review.
- `govstack-evaluation-framework` is still pending.
- 15 non-GovStack records remain pending.
- Keyboard, screen-reader, full-zoom and visual forced-colours review remain.
- The B4 clinical/accessibility practitioner review is not recorded.
