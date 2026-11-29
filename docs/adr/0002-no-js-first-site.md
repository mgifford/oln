# 2. Content without JavaScript; JavaScript only enhances browsing

Date: 2026-11-29
Status: accepted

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
