# Link check — 2026-12-09

Evidence for a human decision, not approval. Nothing here was published, and no staged update
was applied.

Issue #6 is the rolling link-check issue. The workflow closes it itself when a run finds nothing
failing, so the useful question is: what has to happen before that run is clean? This note
answers it for the 2026-12-09 run.

## What the check says now

`python3 scripts/oln.py check-links --workers 12 --timeout 20` from the maintainer network:

| Result | URLs |
|---|---|
| ok | 642 |
| blocked (401, 402, 403, 429) | 20 |
| broken (other 4xx) | 6 |
| unreachable (DNS, TLS, timeout) | 4 |
| excepted by `config/link-check-exceptions.json` | 12 |

672 unique URLs from 141 records. Only `broken`, `error` and `unreachable` fail the run.
`blocked` is advisory by design, because a check that treated every Cloudflare 403 as rot would
be ignored within a week (`core/links.py`). The 20 blocked URLs do not gate issue #6 and are not
listed below.

The node is at 148 records: 130 approved, 18 pending. Validation is 0 errors with the one
pre-existing `indian` warning in `gdhf-2026-ai-commons-day-two`.

## A staged update does not clear the check

`core/links.py:collect()` walks `knowledge/**/*.json` and reads top-level `sources` and
`evidence`. A staged update keeps its proposed sources under `set_fields`, so `check-links` does
not see it. PR #127 (merged) therefore removes three failures from the report only once
someone applies the three updates:

```sh
python3 scripts/oln.py approve terminology-server-comparison --update \
  --reviewer "You" --note "OpenMRS Talk moved to talk.openmrs.org; same topic 45537"
python3 scripts/oln.py approve govstack-health-infrastructure --update \
  --reviewer "You" --note "Architecture page moved to /architecture/6-cross-functional-requirements"
python3 scripts/oln.py approve govstack-accessibility-requirement-disagreement --update \
  --reviewer "You" --note "6.4 Quality page moved to /6.4-quality"
```

That is why the PR being green is not the same as the issue being closable.

## The 10 failing URLs, by disposition

### Staged on `main`, waiting on approval — 3 URLs (PR #127, merged)

| URL | Record | What changed |
|---|---|---|
| `answers.openmrs.org/…/45537/2` | `terminology-server-comparison` | The host now serves a certificate for `talk.openmrs.org` / `maji.openmrs.org`, so it fails certificate validation everywhere. Topic 45537 is live at the `talk.` host with the same title. |
| `…/architecture/architecture-and-nonfunctional-requirements/6-cross-functional-requirements/` | `govstack-health-infrastructure` | Now `/architecture/6-cross-functional-requirements`, 200. |
| `…/6-cross-functional-requirements/6-4-quality` | `govstack-accessibility-requirement-disagreement` | Now `/6-cross-functional-requirements/6.4-quality`, 200, and still carries the "WCAG 2.1 AA" wording the three evidence summaries rest on. |

Applying the updates clears 3 of the 10.

### Needs a person: replace the source or drop the claim — 3 URLs

```
raw.githubusercontent.com/beyondessential/tamanu/main/LICENSE-BSL
raw.githubusercontent.com/beyondessential/tamanu/main/package.json
raw.githubusercontent.com/beyondessential/tupaia/master/LICENSE
```

Recorded in `gdhf-2026-open-source-repositories` and `gdhf-2026-exhibit-leads`, both approved.
What was established on 2026-12-09:

- Both repositories return 404 from the GitHub API. The `beyondessential` organisation still
  exists and still lists sibling repositories (`lesmis-tupaia`, `tupaia-lesmis`,
  `tamanu-status`, `tamanu-source-dbt`, …), so this is not a mistyped org. The two repositories
  are gone or private.
- No replacement licence source was found. `tupaia.org` returns 200 but carries no GPL wording;
  `docs.tamanu.io` does not resolve; `tamanu.io` answers with a 301; `beyondessential.com.au`
  returns 503.
- Wayback has no capture of the Tamanu licence URL. The Tupaia archive query timed out, so that
  one is **unknown**, not absent.
- `gdhf-2026-open-source-repositories.notes` states "tupaia is GPL-3.0 (licence file read)" and
  sets out Tamanu's GPL-3.0 + BUSL-1.1 split. Those statements now rest on a file nobody can
  open.

This is not a link swap. The options:

1. **Drop the three URLs and reword the two licence statements** to say what was read on
   2 December 2026, that the repositories returned 404 on 9 December 2026, and that the licence
   is not currently verifiable. The record stays honest without pretending the evidence exists.
2. **Keep the claims and add a `limitations` note**, accepting that two statements in a
   published record have no live source. That is weaker than the project's own rule that
   unverifiable claims stay out.
3. **Find a citable mirror** — an archival capture, registry entry or upstream distribution —
   that carries the licence text. I did not find one.

Recommendation: option 1. It needs your wording, because it changes what two approved records
claim about licences.

### Needs a person: an exception, not a source change — 1 URL

`specs.govstack.global/~gitbook/mcp` returns 405 to a GET and 200 to a POST `initialize`. It is a
JSON-RPC endpoint, so a GET is not a valid test. The GovStack experiment records that. A
candidate for `config/link-check-exceptions.json`:

```json
{"url": "https://specs.govstack.global/~gitbook/mcp",
 "reason": "MCP JSON-RPC endpoint: 405 to GET, 200 to a POST initialize. A GET is not a valid test. Recheck if the server moves.",
 "added": "2026-12-09"}
```

`docs/HUMAN-TODO.md` reserves the exception decision for a person.

### Needs a person: recheck, then possibly an exception — 1 URL

`ospo-alliance.org` fails the TLS handshake from this network in three independent clients:

- Chromium: `ERR_SSL_VERSION_OR_CIPHER_MISMATCH`
- curl (LibreSSL): `sslv3 alert handshake failure`
- openssl: alert 40 immediately after the ClientHello

It sits behind Cloudflare (172.67.205.211) and Wayback captured it healthy on 2026-11-19, so the
site exists. That looks transient, or aimed at non-browser clients, but it does not resolve from
here. Recheck in a browser on another network; if it persists, an exception carrying that
reason.

### No change: network-relative — 2 URLs

- `www.canada.ca/…/guideline-service-digital.html` — "no response" with the checker's method
  from this network. It returned 200 on the 2026-12-05 recheck and was not in the 2026-12-07
  Actions failure list.
- `www.sac-isc.gc.ca/…` — "no response" with the checker's method. A plain GET returns 200 and a
  HEAD returns 404, which is why the method matters.

Both should pass on the runner. If they fail there, that is new information, not a record fix.

## What closes the issue

Six failures are cleared by the staged updates and the exception; two are network-relative. The
remaining step is approval:

1. Apply the five staged updates — clears 6. Staging does not clear the check; `approve --update`
   does. The commands are in `docs/HUMAN-TODO.md` item 10, with the record ids spelled out.
2. The GovStack MCP endpoint is excepted, and `ospo-alliance.org` resolved on its own.
3. Let the next runner run confirm `canada.ca` and `sac-isc.gc.ca`.

Before Monday, the same condition the workflow tests:

```sh
python3 scripts/oln.py check-links --workers 12 --timeout 20   # exit 0 means clean
```

## Update, later on 2026-12-09

Three things changed after the run above.

- **`ospo-alliance.org` responds again.** It returns 200 to the checker's own method, so the
  failure was transient and needs no exception.
- **The GovStack MCP endpoint is excepted.** You reproduced the 405 and are reporting it
  upstream; the entry in `config/link-check-exceptions.json` records that.
- **The Tamanu and Tupaia decision is staged.** Both repositories return 404, so the readings
  taken on 2026-12-02 cannot be checked any more. The two staged updates remove the three dead
  URLs, withdraw the `tamanu-dual-licence` and `tupaia-gpl` claims with their evidence entries,
  and record the sequence in `notes` and `verification_note`, including that BES's own page
  states Tamanu is GPL v3 and does not mention the Business Source License. BES's page is cited
  as what BES claims, not as validation of the code.

Copies of Tupaia are still public — `ainsofs/tupaia` and `software4health/tupaia` — and both
carry the "Tupaia Open Source License", version 1 of July 2020: a custom, non-OSI licence. They
predate any relicensing, so they cannot corroborate the GPL-3.0 reading, and they are not cited.

Five updates are now staged. With all five applied, every URL corrected or removed above passes
a targeted check. The evening check could not reach `www.canada.ca` (HTTP/2 stream reset),
`www.gdhf.digital` and `www.digitalhealthtraining.org` (connection refused), or
`www.sac-isc.gc.ca`. `canada.ca` and `sac-isc.gc.ca` were not in the 2026-12-07 runner's failure
list, and the other two passed the morning check today, so these are network conditions rather
than record problems. The next runner check decides the issue.

## Notes

- The check ran from Canada; the workflow runs on GitHub Actions. "No response" is a property of
  the network, so a local pass is not proof of a runner pass, and the reverse.
- The 20 blocked URLs stay blocked. They are advisory and do not gate the issue.
- Nothing in this note was applied. The link-check workflow never edits a record, and neither
  did this session.
