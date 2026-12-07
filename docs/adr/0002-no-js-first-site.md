# 2. Content without JavaScript; JavaScript only enhances browsing

Date: 2026-11-29
Status: accepted; amended 2026-12-07 (search becomes a primary function; JavaScript permitted)

## Context

The knowledge library must remain usable without JavaScript, and search/filtering is
useful but not essential. The previous build hid all records' filters behind a `hidden`
attribute removed by script, which was harmless, but it also had no grouped static view
and no fallback if the script failed.

## Decision

Render every record statically, grouped by knowledge type in `<section>` elements with
`<h2>` headings. The search box and type filter are revealed only when the script runs.
Filtering hides articles and then hides any section left without a visible article.

The contribution page is a real `GET` form posting `title` and `body` to the repository's
issue URL, so it submits with JavaScript disabled. The clipboard button is hidden until
the script enables it; a `<noscript>` note explains manual copying.

## Consequences

- Every record is reachable by URL fragment and by sequential navigation.
- With JavaScript off, the search UI is absent rather than broken, and nothing claims to
  be searchable that is not.
- Filtering cannot be deep-linked; a URL design for filtered views is deferred.

## Amendment, 2026-12-07: search becomes a primary function

Search was described above as "useful but not essential". With 87 approved records and a
homepage that renders all of them (about 660 KB), that is no longer true: a person looking for
one claim cannot find it, and the homepage carries the whole corpus to do it.

The decision is narrowed, not reversed. Content stays static and complete without JavaScript.

- **A dedicated `search.html`** is added, with a real `GET` form and URL parameters
  (`?q=...&type=...&topic=...`), so a query is a shareable, bookmarkable URL. Results are built
  client-side from the same `resources.json` the site already publishes — not a second corpus.
- **Without JavaScript, `search.html` is a form and a plain explanation** that links to the
  static record index. It never shows a "no results" message that is really "no script". The
  homepage keeps a search form and a prominent link into `/records/`.
- **The homepage becomes a compact overview**, not the full collection: the introduction, the
  search form, topics, recent changes and a link to the static index. The complete, grouped,
  no-JavaScript browsing view moves to the existing record index, which becomes the primary
  static path.
- **The appearance control** offers System, Light and Dark. It uses the existing `color-scheme`
  and system colours, persists an explicit choice under one namespaced key, and applies it with a
  small inline script before first paint. With JavaScript off, or storage blocked, it stays on
  System; nothing else depends on it.
- **Search is deterministic and local.** No embeddings, no external API, no CDN, no analytics.
  Data loads only when the search page is used and is cached in memory for the session.

### Consequences

- The full-collection homepage disappears; deep links to it remain valid, and `/records/`
  carries the complete static list.
- `search.html` is a new stable page. Its query strings are not indexed as separate records and
  carry no canonical claim; the record pages remain the canonical objects.
- The theme preference is the only client storage the site uses, and it is optional.
- A regression here is a search that returns nothing, or a page that breaks with JavaScript off.
  Both are tested.

## Amendment, 2026-12-07: JavaScript is permitted

At the maintainer's direction the no-JavaScript-first requirement is narrowed again. The site no
longer has to remain fully usable without JavaScript: progressive enhancement is preferred where
it is cheap, not required.

- JavaScript may carry a primary function, as it already does for search and the appearance
  control.
- `hidden`-until-script patterns and `<noscript>` notes may stay where they are cheap. They are
  fallbacks, not acceptance criteria, and a new feature is not blocked for lacking one.
- The consequences above that promise a no-JavaScript equivalent — "the search UI is absent
  rather than broken", "a page that breaks with JavaScript off" as a tested regression — are
  amended to match. The tests that assert a fallback exists may stay; they do not establish a
  requirement.
