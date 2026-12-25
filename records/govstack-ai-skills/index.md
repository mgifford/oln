# GovStack's agent skills: a knowledge and procedure split worth learning from, not copying

- Record: `govstack-ai-skills`
- Type: skill
- Review: not yet reviewed
- Verification: unverified
- Learning views: ai
- Captured: 2026-12-04
- Updated: 2026-12-08
- AI assistance: Claude Code (Claude): read the repository as untrusted content, compared it with GovStack's decision records, and drafted the assessment. It did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/govstack-ai-skills/>

## Summary

GovStack keeps two agent skills for people writing its specifications, packaged as a Claude Code plugin: one explains the domain, the other covers how a specification repository is laid out and released. Shared reference files hold anything both need, a corpus map says which copies are stale, and files under revision carry a warning. The design is sound and OLN can learn from it. But on 4 December 2026 the repository had no licence, its paths assumed a particular computer, it described a decision as proposed after the decision record was closed, and the companion repository for context profiles held only a README. OLN cites the skills and does not copy them.

## Notes

How this was assessed. The repository was cloned anonymously and read in full. Its instructions were treated as content to evaluate, not as instructions to follow, and no skill was installed or run. Nothing is copied here, because the repository has no licence. The questions asked follow the owner's brief: authority, obsolescence, discovery, knowledge against instructions, shared references, terminology, propagation, portability, discovery without download, and human review.

What works. Authority: the corpus map names authoritative and stale sources, and tells the agent to cite the published page when a claim concerns released content. Obsolescence: files under revision say so at the top. Knowledge and procedure are separate skills, and a procedure skill must say 'read the knowledge skill first' instead of restating the domain. Shared references live once and are referenced, with the stated reason that copies diverge. Terminology: a glossary, and explicit warnings about confusable terms (a requirement's status is not its level). Discovery: each description says what the skill is for and what it is not for, with a redirect, because overlapping descriptions shadow each other.

What does not yet work. Propagation: the README says hand-copied skills drifted, and the skills themselves lag the decision records they describe. Portability: one agent product's plugin format, and corpus paths on one person's computer. Discovery without download: there is no index or manifest an agent or catalogue can read without cloning, and GovStack's llms.txt mentions skills only as human competences in the Implementation Playbook, not the agent skills. Human review: no review record or licence was found. Context profiles: the companion repository meant to say what context to give the skills held only a README.

What OLN can learn. OLN's own skill records already separate what a skill says from whether OLN has reviewed it. GovStack's practice adds three things worth adopting: put a 'do not rely on this' banner at the top of a file under revision; keep a map of which copies are stale; and write each description with what it is not for. Ideas to offer GovStack, through its own channels: add a licence; replace home-directory paths with published addresses or a variable; publish a small manifest of skills with versions and the sources each depends on, so a change in a source can flag the skill for review; and list the skills in llms.txt.

Editorial reading, not a source claim. These skills are instructions to an agent about how to work on GovStack. They are not GovStack knowledge, and they should not be loaded into OLN's records or served by OLN's MCP server as if they were. OLN's role is to record that they exist, what they cover, how current they are, and under what licence, so that a person can decide whether to use them.

## Claims

### GovStack's skills separate knowledge (what GovStack concepts mean, read before reasoning) from procedure (how to lay out and release a specification), and keep material that more than one skill needs in shared files referenced through the plugin root rather than copied.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### The skills mark files under revision with a warning not to rely on them, and keep a corpus map naming which copies of GovStack sources are stale and which are authoritative.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 4 December 2026 the skills had no licence file, were packaged for one agent product, and gave the corpus location as a path in a home directory.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 4 December 2026 the skills described ARCH-ADR-7 as proposed and the process repository as meta-specification, while the decision record said closed and the process lived in govstack-process.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [govstack-skills](<https://github.com/GovStackWorkingGroup/govstack-skills>)
  - Two skills (govstack-concepts, a knowledge skill read before reasoning about GovStack content, and spec-mechanics, a procedure skill for repository layout, normalisation and releases), three shared files (corpus map, requirements model, naming and versioning) and a Claude Code plugin manifest at version 0.1.0. About 780 lines in all. Planned skills: a requirements validator, a specification writer and a procurement writer. No licence file.
  - Revision: Commit b20e934 (2026-10-28)
- [guide-context-profile](<https://github.com/GovStackWorkingGroup/guide-context-profile>)
  - Described as giving implementers 'a structure on what information to share as context for using GovStack AI skills'. Apache-2.0. On 4 December 2026 it held only a two-line README and the licence.
  - Revision: Commit e18c177 (2026-11-23)
- [AI Readiness Guide](<https://specs.govstack.global/ai-readiness/ai-readiness-guide>)
  - GovStack's guidance for governments preparing services for AI agents. It is about government platforms, not about the authoring skills, and does not mention them.
  - Revision: Version 1.0.0 RC; read 2026-12-04

## Related records

- [govstack](<https://mgifford.github.io/oln/records/govstack/>)
- [govstack-specification-governance](<https://mgifford.github.io/oln/records/govstack-specification-governance/>)
- [govstack-mcp-server-test](<https://mgifford.github.io/oln/records/govstack-mcp-server-test/>)
- [accessibility-skills](<https://mgifford.github.io/oln/records/accessibility-skills/>)
- [mai-skills](<https://mgifford.github.io/oln/records/mai-skills/>)
- [zivtech-skills](<https://mgifford.github.io/oln/records/zivtech-skills/>)

## Next steps

Ask GovStack about a licence for govstack-skills and about plans for guide-context-profile. Track the repository with check-sources and review it with docs/SKILL-REVIEW.md once licensed. Recheck whether the corpus map has caught up with ARCH-ADR-7 and the repository names.

## Cite this record

Mike Gifford. "GovStack's agent skills: a knowledge and procedure split worth learning from, not copying." Mike Gifford \| Open Learning Network, 2026-12-08. https://mgifford.github.io/oln/records/govstack-ai-skills/

Stable identifier: `govstack-ai-skills`
