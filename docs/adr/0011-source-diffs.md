# 11. A changed source carries a bounded diff, where one can be read safely

Date: 2026-11-30
Status: accepted

## Context

Source monitoring detected a new revision and said nothing about what changed. A weekly issue
that reports "drupal-core-lab moved from 9f6f6b84 to c264b6ad" is a task to go and look, not a
reviewable change. Detecting a difference and showing it are different jobs.

## Decision

When a tracked source's revision changes, `check-sources` fetches a **bounded diff**:

- **GitHub sources** (`github-repo`, `github-file`): the commit's changed files with additions,
  deletions and patch text. For a file source, only that file's patch is kept. At most eight
  files and about 3,500 characters; the rest is marked truncated.
- **Web sources**: no diff. Their content is not stored, so the report says the revision changed
  and that no diff is available, rather than pretending.

The diff is printed, so the weekly issue carries it. It is not stored in
`reports/source-state.json`: the state stays small, and the repository does not accumulate
copies of other people's content.

`--no-diff` skips the extra request when a quick revision check is enough.

## Consequences

- The weekly issue becomes actionable: it shows a patch such as the FOCUS.md priority counts
  moving from 6 to 7 in review, with the additions and deletions.
- Security and honesty improve together: patches are displayed as text, never rendered, and a
  web page is never described as if its change were known.
- Each changed source costs one more API request. The commit payload cap is raised to 1 MB for
  this call only, because commit payloads carry every file's patch and often exceed the normal
  read limit.
- Diffs are bounded by file count and characters, so one enormous commit cannot flood the issue.

## Limits

- Web pages, feeds and anything not on GitHub cannot be diffed.
- The diff is of the new commit against its parent, not against the revision that was last
  reviewed. If several commits passed between reviews, earlier changes are only visible in the
  intermediate commits.
- Binary or very large files appear as "no textual patch".
- Nothing interprets the diff: it is shown, not summarised.
