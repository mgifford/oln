# 6. Audiences are scopes, and a non-public build never writes to site/

Date: 2026-11-29
Status: accepted

## Context

`visibility` offered six values and every record used one of them: `public`. The field
implied team, partner and organization sharing that did not exist, and the only publication
target was `site/`. The November audit recorded this as premature implementation and as the
main blocker for a team node.

## Decision

Three scopes with an ordering: `public` < `team` < `private`.

- `build` takes `--audience {public,team,private}` and includes records whose scope is at or
  below it.
- The public build writes `site/` and is the only one that produces a federation manifest.
- Team and private builds default to `local/build/<audience>/`, which is gitignored, and the
  build refuses to write a non-public audience into `site/`.
- Each audience carries a different banner: public says reviewed public knowledge; team says
  not for public distribution; private says never publish this directory.
- `resources.json` is produced for every audience, because a team node needs a machine export
  too.

A team or private node is a repository whose node config is not public, or a local working
copy. This node does not become a host for organizational data, and no organizational
material is added here.

## Consequences

- The `visibility` field now means something and is enforced at the one place that matters:
  the build.
- A team node can be run with the same code, without a public export, and without a second
  publication mechanism.
- Non-public records inside a public repository now produce a validation warning, because the
  repository, not the build, is the confidentiality boundary.
- Federation remains public-only; sharing selected material with a named peer is still
  separate work.

## Limits

- Scopes are single-valued: a record has one ceiling, not a set of audiences.
- There is no per-record "public summary differs from team summary"; a private observation
  that needs a different public reduction still becomes two records or a draft plus a record.
- Encryption, partner-specific access and per-field redaction are out of scope.
