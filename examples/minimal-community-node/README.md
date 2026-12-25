# Minimal community node (synthetic)

This is a synthetic declaration for a small independent node. It is not a real community,
an invitation, an endorsement or a claim that a network exists. Copy and adapt the shape,
not the wording as policy.

- **Scope:** Accessibility tests for one content-management pattern.
- **Maintainers:** Example maintainers, reached through the public repository issues.
- **Accepted record types:** `resource`, `question`, `experiment`, `lesson`, `practice`.
- **Audience:** Public records only. Pending records are visible in the repository but
  not on the built site; team and private records are not committed.
- **Licences:** Software AGPL-3.0-only; original content CC-BY-SA-4.0, with source
  licences kept separate.
- **AI processing:** Set `ai_processing` per record. Default `unknown`; make no new
  provider call for `deny` or `unknown` without explicit authorization. No runtime AI is
  configured. Disclose assistance in `assisted_by` where known and authorized.
- **Review:** Records start pending. A named person approves publication. Listing with
  `needs_review` is a normal state and is not verification. Evidence review and policy
  adoption are separate decisions.
- **Corrections:** Open a public issue or use the no-file-access proposal template.
  Approved records change only through a staged update, never by editing in place.
- **Federation:** Exchange approved public bundles by hand. Imported records stay pending.
  No automatic sync, no cross-node write access and no central authority.

Start with `python3 scripts/oln.py export-template --out ../my-community-node`, then fill
in `config/node.json`, `config/topics.json`, the governance file and this declaration.
The [community-node guide](../../docs/COMMUNITY-NODES.md) has the full process.

For high-impact engineering, clinical, security or compliance guidance, use qualified
independent human review; the author who directed AI generation cannot be the sole
independent approver.
