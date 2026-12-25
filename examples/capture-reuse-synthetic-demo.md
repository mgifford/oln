# Capture and reuse demonstration (synthetic)

**This is a labelled synthetic illustration, not an executed comparison.** No model was
run for it, no person contributed a real observation, and it is not evidence about any
model, tool, provider or person. It shows the categories and wording a real contribution
would need. Do not cite it as a benchmark or a participant result.

The same small task and scope is used in every row:

> Does the synthetic example page's text field have a programmatically associated label
> in its initial state?

The page and its failure are invented for this illustration. The synthetic code snapshot
is called `example-page@v1`; the browser build and agent model versions are **unknown**.

| Context | What it tried | What was observed | Limits and what it does not establish |
|---|---|---|---|
| Agent A, editor-integrated (synthetic; model version unknown) | Read the markup and reported a `label for` attribute. | A candidate source observation: the attribute is present in the snapshot read. | No browser or accessibility-tree observation. A label attribute is not proof of the computed accessible name. |
| Agent B, browser agent (synthetic; model version unknown) | Inspected the rendered page in a different browser profile. | A candidate conflicting observation: the field's accessible name was empty in that rendering. | One synthetic rendering only; no DOM or assistive-technology capture. It does not settle which context is right. |
| Human, no AI (synthetic) | Asked for the exact markup and asked what would show the difference. | Proposed the next check: run the same page and snapshot in one named browser and record the accessibility tree and a real keyboard/AT result separately. | No human actually did this. The human contribution is a proposed check, not an observation or an endorsement. |

An honest reduced contribution would keep these rows distinct. It would say that the
source observations conflict, that both are unverified, and that neither automatically
reproduces the other. It would not merge them into a consensus, call one agent cheaper or
better, or claim that AI training or learning changed the model. A deterministic check
and a person's assistive-technology observation would count separately after they
actually happened.

## What could be saved publicly

Only a candidate public summary and `## Public notes` are prepared on explicit request.
A synthetic summary could say:

> In a synthetic example, one agent context read a label attribute in the source while
> another reported an empty accessible name in a different rendering. The scope and
> context differences are unresolved; this is not a verified finding about the page.

The record would also need its public source (none exists for the invented page), an
accurate `ai_processing`/`redistribution` decision, `assisted_by` for the agent contexts
only if known and authorized, and the contexts' unknown versions written as unknown. A
person would review it. The synthetic contribution is not a real OLN record.

## Checklist for a real version

- Use the same task and scope, and name the artifact and its revision.
- Record context differences: tools, browser, permissions, material seen, and versions
  (or `unknown`). Do not turn this into a simplistic model leaderboard.
- Separate a deterministic observation, a human observation and a model's assertion.
- Keep conflicting observations and limitations in the record. Label AI assistance rather
  than implying agreement.
- Add `assisted_by` only where known and authorized; omit a model when it is unknown.
- Check `ai_processing` and `redistribution` before sending anything to a provider or
  redistributing it. Do not make a new provider call for `deny` or `unknown` without
  authorization.
- Use only public-safe text. Do not commit a private path, hash, session or unpublished
  note.
- Propose through the normal review gate. No agent approves its own contribution.

The prompts and protocol are in [CAPTURE-AND-REUSE.md](../CAPTURE-AND-REUSE.md).
