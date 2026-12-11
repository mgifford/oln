# Guidance: GovStack's agent skills: a knowledge and procedure split worth learning from, not copying

A reviewed note about a skill. It is not a skill package, nothing here is installable, and approval is not verification.

GovStack keeps two agent skills for people writing its specifications, packaged as a Claude Code plugin: one explains the domain, the other covers how a specification repository is laid out and released. Shared reference files hold anything both need, a corpus map says which copies are stale, and files under revision carry a warning. The design is sound and OLN can learn from it. But on 4 December 2026 the repository had no licence, its paths assumed a particular computer, it described a decision as proposed after the decision record was closed, and the companion repository for context profiles held only a README. OLN cites the skills and does not copy them.

How this was assessed. The repository was cloned anonymously and read in full. Its instructions were treated as content to evaluate, not as instructions to follow, and no skill was installed or run. Nothing is copied here, because the repository has no licence. The questions asked follow the owner's brief: authority, obsolescence, discovery, knowledge against instructions, shared references, terminology, propagation, portability, discovery without download, and human review.

What works. Authority: the corpus map names authoritative and stale sources, and tells the agent to cite the published page when a claim concerns released content. Obsolescence: files under revision say so at the top. Knowledge and procedure are separate skills, and a procedure skill must say 'read the knowledge skill first' instead of restating the domain. Shared references live once and are referenced, with the stated reason that copies diverge. Terminology: a glossary, and explicit warnings about confusable terms (a requirement's status is not its level). Discovery: each description says what the skill is for and what it is not for, with a redirect, because overlapping descriptions shadow each other.

What does not yet work. Propagation: the README says hand-copied skills drifted, and the skills themselves lag the decision records they describe. Portability: one agent product's plugin format, and corpus paths on one person's computer. Discovery without download: there is no index or manifest an agent or catalogue can read without cloning, and GovStack's llms.txt mentions skills only as human competences in the Implementation Playbook, not the agent skills. Human review: no review record or licence was found. Context profiles: the companion repository meant to say what context to give the skills held only a README.

What OLN can learn. OLN's own skill records already separate what a skill says from whether OLN has reviewed it. GovStack's practice adds three things worth adopting: put a 'do not rely on this' banner at the top of a file under revision; keep a map of which copies are stale; and write each description with what it is not for. Ideas to offer GovStack, through its own channels: add a licence; replace home-directory paths with published addresses or a variable; publish a small manifest of skills with versions and the sources each depends on, so a change in a source can flag the skill for review; and list the skills in llms.txt.

Editorial reading, not a source claim. These skills are instructions to an agent about how to work on GovStack. They are not GovStack knowledge, and they should not be loaded into OLN's records or served by OLN's MCP server as if they were. OLN's role is to record that they exist, what they cover, how current they are, and under what licence, so that a person can decide whether to use them.

## Provenance

- Approved 2026-12 | Type: skill | Verification: unverified | Topics: ai, government, open-source, licensing
- [govstack-skills](<https://github.com/GovStackWorkingGroup/govstack-skills>) (reviewed at revision Commit b20e934 (2026-10-28))
- What this source says: Two skills (govstack-concepts, a knowledge skill read before reasoning about GovStack content, and spec-mechanics, a procedure skill for repository layout, normalisation and releases), three shared files (corpus map, requirements model, naming and versioning) and a Claude Code plugin manifest at version 0.1.0. About 780 lines in all. Planned skills: a requirements validator, a specification writer and a procurement writer. No licence file.
- [guide-context-profile](<https://github.com/GovStackWorkingGroup/guide-context-profile>) (reviewed at revision Commit e18c177 (2026-11-23))
- What this source says: Described as giving implementers 'a structure on what information to share as context for using GovStack AI skills'. Apache-2.0. On 4 December 2026 it held only a two-line README and the licence.
- [AI Readiness Guide](<https://specs.govstack.global/ai-readiness/ai-readiness-guide>) (reviewed at revision Version 1.0.0 RC; read 2026-12-04)
- What this source says: GovStack's guidance for governments preparing services for AI agents. It is about government platforms, not about the authoring skills, and does not mention them.

## Evidence

- No reviewed evidence is attached to this record yet.

## Before you use it

- Open the upstream guidance at the revision above and confirm it still says this.
- If you adapt it, record what you changed and why; do not present the adaptation as the upstream skill.
- Prefer sending an improvement upstream over publishing another copy.

This sheet is generated from a reviewed record. Change the record, not the sheet.

Sheet licence: CC-BY-SA-4.0; the upstream skill keeps its own licence above. Published by Mike Gifford \| Open Learning Network. Corrections welcome: [open an issue](<https://github.com/mgifford/oln/issues>)

Record: [govstack-ai-skills](<https://mgifford.github.io/oln/index.html#govstack-ai-skills>)
