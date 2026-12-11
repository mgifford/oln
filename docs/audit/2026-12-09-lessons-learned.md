# Lessons learned — 2026-12-09

This note records what the 2026-12-09 link-check work taught. It is an inventory, not a claim
that every lesson is already encoded in a test.

## A green pull request is not a green check

PR #127 corrects three recorded URLs, and its checks pass. Issue #6 is still not closable,
because `core/links.py:collect()` reads top-level `sources` and `evidence` from
`knowledge/**/*.json` and a staged update keeps its proposal under `set_fields`. Staging a fix
removes nothing from the link report until someone applies the update.

**Rule:** when a correction is staged rather than applied, say which gate it does not clear, and
name the command that does.
**Guard:** none. The behaviour is intentional; the mitigation is the "What closes the issue"
section of `docs/review/link-check-2026-12-09.md`.

## Only three result classes gate the issue

The run reported 20 blocked URLs and 10 failing ones. `blocked` covers 401, 402, 403, 429 and
3xx, and is advisory by design; only `broken`, `error` and `unreachable` fail the run. Planning
around the 20 blocked URLs would have been wasted work.

**Rule:** read `FAILURES` in `core/links.py` before treating a count as a gate.
**Guard:** `tests/` covers `classify` and the failure set.

## "No response" is a property of the network

`canada.ca` and `sac-isc.gc.ca` both returned "no response" to the checker's exact method from
the maintainer network. `canada.ca` returned 200 on the 2026-12-05 recheck, `sac-isc.gc.ca`
returns 200 to a plain GET and 404 to a HEAD, and neither appeared in the 2026-12-07 GitHub
Actions failure list.

**Rule:** a link failure without the network it was observed from is weak evidence. Recheck
before rewriting a record.
**Guard:** the workflow runs on GitHub Actions and the local run does not, so the two reports
disagree honestly rather than silently.

## A moved host can present as a network block

`answers.openmrs.org` reported "no response", which reads like a firewall. The certificate was
issued for `talk.openmrs.org` and `maji.openmrs.org`, so the connection failed certificate
validation for every client. The same topic (45537, same title) is live at the `talk.` host.

**Rule:** on a TLS failure, read the certificate's subject alternative names before calling it
blocked or dead. A renamed host is a link fix; a TLS block is an exception.
**Guard:** none.

## "The organisation exists" is not "the repository exists"

`beyondessential/tamanu` and `beyondessential/tupaia` both return 404 from the GitHub API, while
the organisation still lists sibling repositories (`lesmis-tupaia`, `tamanu-status`, and
others). The sibling list is what rules out a mistyped organisation name; it does not make the
two repositories exist.

**Rule:** check `repos/{owner}/{repo}`, not `orgs/{owner}`.
**Guard:** none.

## Archive lookups are best-effort

Wayback has no capture of the Tamanu licence URL. The Tupaia query did not return within 328
seconds and was killed. One absence is real; the other is unknown.

**Rule:** record an unanswered archive query as unknown, never as absent.
**Guard:** none.

## A rolling status issue is not closed by hand

Issue #6 is rewritten in place every Monday while anything fails, and closed by the workflow
once a run is clean. Closing it manually would have left the next failing run to open a fresh
issue with the same title and no history.

**Rule:** find the workflow's own close condition before closing a bot-authored issue. A manual
close that the automation will undo is not a decision.
**Guard:** `.github/workflows/link-check.yml` closes only on a clean run.

## Do not inflate a status check into a fresh read

The three staged updates change URLs. They do not touch `revision`, which records when a source
was read and what it said. I confirmed that the 6.4 Quality page still carries the "WCAG 2.1 AA"
wording the evidence rests on, and left the revision date at what it was.

**Rule:** verifying that a URL resolves is not re-reading the source. Do not move a revision
date to cover a link check.
**Guard:** none; this is a judgement about what a field means.

## Link rot is editorial when the evidence disappears

A moved URL is maintenance. A deleted repository is not: the Tamanu and Tupaia licence
statements in `gdhf-2026-open-source-repositories` were written from a file that no longer
exists in public, so the strength of the claim changed, not just its address.

**Rule:** separate "moved" from "gone" before choosing between a link fix and an editorial
change. "Gone" needs a person to decide between replacing the source, dropping the claim, and
recording why the page is unavailable.
**Guard:** `core/links.py` never edits a record, which forces that decision into the open.

## A surviving copy records the past, not the present

Two public copies of Tupaia remain (`ainsofs/tupaia`, `software4health/tupaia`) after BES's
repository disappeared. Both carry the "Tupaia Open Source License" of July 2020 — a custom,
non-OSI licence — while the record had read GPL-3.0 from the live repository in December 2026.
Citing the copy would have replaced a current reading with an older, different licence.

**Rule:** a mirror or a fork is evidence of the state it was copied from, not of the project's
current licence. Date it, and do not cite it for a claim about now.
**Guard:** none.

## What remains

- Five staged updates wait for approval; applying them clears 6 of the 10 failures.
- The GovStack MCP endpoint is excepted and `ospo-alliance.org` resolved, so 2 more are settled.
- Four URLs could not be reached from the maintainer network during the evening check:
  `canada.ca` and `sac-isc.gc.ca` from the original ten, and `gdhf.digital` and
  `digitalhealthtraining.org`, which had passed in the morning run. The next runner run decides
  them.
- No automated guard stops someone from calling a staged update "fixed" while the link check
  still reports the URL. The review note is the current mitigation, not a test.
