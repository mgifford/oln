# Mike Gifford's Open Learning Network (OLN)

Personal public pilot, adjacent to .ai. Shared software is separated from node content so a blank template can be extracted after real use. No mandatory AI provider or database.

## Start

Python 3.10+; from repository root:

```sh
python3 -m unittest discover -s tests
python3 scripts/oln.py doctor
python3 scripts/oln.py preview
python3 -m http.server 8000 --directory preview
```

Open http://localhost:8000. The 13 seed records are public-source candidates, pending your review. The existing disabled-controls research question is approved as an illustrative question, not a result. Review it before publishing. Preview is local only; never publish it. Never commit confidential data even as pending records in this public repository.

Capture: `python3 scripts/oln.py capture example https://example.org 'Example resource' --topic accessibility`. Edit the JSON to add a summary, source positions, context and evidence. Approve with `python3 scripts/oln.py approve example` after checking accuracy, permissions and licence. `python3 scripts/oln.py reflect` prints a local review inventory; it does not detect changes or synthesize findings. `python3 scripts/oln.py build` generates approved-only `site/`.

## Publish

Push main to `mgifford/oln`; Pages deploys from the workflow (Settings > Pages, Source: GitHub Actions). Adjust config/node.json if using another name. Review action pins and permissions. Do not publish preview.

## Ownership and future template

core/, scripts/, tests/, schemas/, examples/ and workflows are candidates for upstream software. config/, knowledge/, governance/, reports/ and this README belong to the node. config/ownership.json records this boundary; no automated updater yet. Extract a generic template later with empty knowledge, blank identity, no peers and independent governance. Keep software updates separate from knowledge exchange. config/network.json is a future subscription configuration, not an active importer. Public manifests omit peer lists. GitLab can host the same static files; no GitLab automation yet.

## Evidence and disagreement

Keep source positions separate; record context, contradictory evidence and unresolved questions. Lived experience and accessibility professionals are central; automated tools do not establish usability or conformance. Use versioned fixtures and tool versions when recording experiments. Do not publish participant identities without consent. See governance/GOVERNANCE.md.

## Limitations

No remote ingestion, change detection, weekly automation, AI providers, MCP, Mastodon or software sync yet. Public export filters records and evidence, not arbitrary sensitive text inside approved fields. No security audit or manual accessibility audit. Software licence remains undecided; choose before inviting reuse. Seed descriptions are provisional, not independent evaluations.
