# Charter

OLN is an open source, federated community learning and knowledge management system. Its
purpose is to help independently governed communities improve their understanding through
discovery, reflection, comparison of independent sources, and reproducible experiment.

This node (`mgifford/oln`) is the first real deployment. It exists to establish requirements
through actual use, so that a generic template can eventually emerge from demonstrated needs.

## What OLN is for

1. **Discovery** — finding sources worth keeping.
2. **Organisation** — types, topics, events, and a source register.
3. **Comparison** — independent sources held side by side, not merged.
4. **Reflection** — turning activity into questions, not summaries.
5. **Questions** — a lifecycle from open to answered, and an honest "still open".
6. **Experiments** — expected and observed, with method and limitation recorded.
7. **Evidence** — what supports or challenges a claim, and what does not.
8. **Practice** — recommendations that can be revised deliberately.
9. **Sharing** — a deliberate reduction of private notes for a chosen audience.
10. **Upstream** — improving the projects this node depends on.

Current progress against these stages is measured in `docs/STATUS.md`, not here.

## What OLN is not

- A bookmark manager, or a link collection with a theme.
- An AI skill marketplace or a general-purpose agent framework.
- An accessibility scanner, a conformance certification, or a replacement for professional
  and lived-experience evaluation.
- A centralized authority, a mandatory federation hub, or a publishing platform for
  organizations.
- A sales or business-development channel.

## Principles in one line

Independent governance; personal implementation first; software synchronisation separate from
knowledge federation; selective sharing; evidence-informed; disagreement preserved; open and
portable; optional AI; proportionate resource use. Detail in `docs/PRINCIPLES.md`.

## Deployment contexts

| Context | Status |
|---|---|
| Personal public node (this repository) | In use |
| Team or organizational node | Not supported yet: needs audience scopes and a non-public home |
| Drupal community node on GitLab | Possible in principle, not attempted |

## Success

Success is not more records. It is whether someone can answer: where does this claim come
from; what supports it; who disagrees; what changed our mind; and can I reproduce the test.

## Changing this charter

The charter is stable. Change it only with a decision recorded in `docs/adr/` and a note in
the commit message explaining which objective the change serves.
