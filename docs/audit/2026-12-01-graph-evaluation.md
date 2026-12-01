# Graph suggestions and gaps: a first evaluation in use

Date: 2026-12-01. Evaluated on the integration branch that merges the knowledge graph with
the guide/supersession work (49 approved public records). Generated pages:
`/connections.html` and `/gaps.html`; machine data: `site/graph/suggestions.json`.

This is a judgement about whether a suggestion was worth a reviewer's time. It is not a
finding, and no record was changed. Nothing here accepts or rejects a relationship.

## Method

For each of the ten suggestions, I read both records (title, summary, topics and sources) and
asked one question: would a reviewer learn something useful by following this pair? A
suggestion helps when the shared feature is a named tool, standard, institution or dataset
that both records actually discuss. It does not help when the only shared feature is a broad
technology or a word used in two different senses.

The heuristic calls a feature "specific" when at most four records share it. That is a
frequency test, not a meaning test, which is the main weakness below.

## The ten suggestions

| # | Pair | Shared specific feature (frequency) | Verdict |
|---|---|---|---|
| 1 | `axe` and `oln-automated-checks-experiment` | axe-core (2) | **Useful.** The experiment is evidence that axe-core was run on the generated site. |
| 2 | `drupal-accessibility` and `drupal-core-lab` | Drupal (2) | **Useful.** A practice record and a project doing before/after comparisons on Drupal core are complementary. |
| 3 | `disabled-controls-question` and `umn-webdev-list` | HTML (2) | **Not useful.** Both touch HTML; the question is about focusable disabled controls, the list is a newsletter archive. |
| 4 | `indigenous-data-governance-standards` and `openehr-data-sovereignty-fit` | OCAP (3), CARE (2) | **Useful.** The fit test applies the standards this record collects; the pair is the reference and its use. |
| 5 | `health-indigenous-data-governance` and `indigenous-data-governance-standards` | Collaboratory (2), OCAP (3) | **Useful.** Two views of the same governance field: health systems and the standards/tools. |
| 6 | `health-indigenous-data-governance` and `openehr-data-sovereignty-fit` | OCAP (3) | **Useful but transitive.** A valid link, already reachable through suggestions 4 and 5; lower priority. |
| 7 | `health-us-federal-ehr` and `ihs-health-information-systems` | PATH EHR modernization (2) | **Useful.** The IHS record is the Indigenous-specific slice of the federal EHR story; the pair makes that explicit. |
| 8 | `gov-oss-usability-sustainability-sovereignty` and `wsg` | Sustainability (3) | **Not useful.** "Sustainability" means maintaining an open-source programme in one record and environmental web design in the other. |
| 9 | `gov-oss-governance-funding` and `gov-oss-usability-sustainability-sovereignty` | Sustainability (3), open source (12) | **Weak.** They are siblings in the same research set, not evidence for each other. A series link, not a knowledge claim. |
| 10 | `gov-oss-governance-funding` and `wsg` | Sustainability (3) | **Not useful.** Same ambiguity as suggestion 8. |

Tally: 5 clearly useful, 1 useful but transitive, 1 weak sibling, 3 not useful. Four of the top
five by score are useful, so the ranking is not random; but suggestion 3 (ranked third) is a
false positive, while suggestion 7 (ranked seventh) is more useful than its score implies.

## What separates a good suggestion from a bad one

- **Named, checkable features work.** axe-core, OCAP, CARE and PATH EHR are things a record
  actually discusses. A reviewer can confirm the link by reading the two records.
- **One-word generic topics do not.** `HTML` and `Sustainability` pass the frequency cutoff
  even though they are too broad or ambiguous to imply a relationship. Frequency alone does
  not measure specificity of meaning.
- **Topical siblings are not evidence.** Suggestion 9 is reasonable housekeeping, but the two
  records belong to one research series; the relationship is "same series", not "supports".
- **Score is not the same as usefulness.** A high score from a generic topic can outrank a
  lower score from a precise source.

If the heuristic is developed later, the smallest useful change is to distinguish shared
sources (URLs, DOIs) from shared topics and to suppress a suggestion whose only specific
feature is a generic topic. That is a heuristic change, not an accept/reject workflow, and was
not made during the original evaluation; see the update below.

## The gaps page

`/gaps.html` reports 25 records with no explicit record-to-record edge and 3 questions without
an experiment. The other three definitions (claims without their own evidence, experiments
without questions, records with no shared source or topic) are empty on this data.

- The framing is right: "Review opportunities, not quality judgements." Several listed records
  do have suggested connections, so "no edge" does not mean "isolated".
- The overlap between the two lists is small and readable. `disabled-controls-question`
  appears in both, which is correct: it is isolated and has no experiment.
- The page does not link a gap to the suggestions for that record. That is a future
  improvement, not a defect; the library card already carries both blocks.

## Recommendation

Do not build an accept/reject workflow yet. At the time of writing, five of ten suggestions
were worth acting on, which is enough to justify the page as a review aid but not enough to
justify a queue, roles or automatic edges. If the suggestions are acted on, do it as explicit
references or typed relationships through the normal review path. Re-run this evaluation after
the corpus grows; the useful cases are concentrated in the Indigenous data governance and
Drupal groups, so the result may not generalise.

## Update: generic-topic tuning (2026-12-01)

The tuning recommended above was implemented after this evaluation.

- **Rule:** a topic may be marked `"generic": true` in `config/topics.json`. Generic topics stay
  in the graph and in each suggestion's reason list, but they never count as the specific
  feature that justifies a suggestion. A shared source or a non-generic topic still does.
- **Marked:** `html`, `sustainability`, `testing` and `procurement`. Testing and procurement sit
  just above the current cutoff; as the corpus grows, the integer cutoff can promote a
  five-record activity, so they are marked ahead of the next data addition.
- **Result on 49 records:** 10 suggestions become **6**, and all 6 were judged useful in this
  evaluation: axe/axe-core, Drupal, the three Indigenous data governance pairs, and federal
  EHR/IHS. The HTML pair and both sustainability pairs disappear, as does the weak sibling pair.
- **Trade-off:** precision improves, but a genuinely related pair that shares only a broad topic
  (for example, a question and a practice about testing) no longer appears. The remedy is an
  explicit `related` or `references` link, or a shared source, not a weaker heuristic.
- **Maintenance:** the generic flag is a curated meaning judgement, not an automatic rule. Re-run
  the evaluation after new data and mark new broad topics; a new topic can still produce noise
  until it is marked.
- **After the Working with AI edition merged (52 records):** the tuning still yields 6
  suggestions. The three new practices share only the `testing` topic, so they add no candidates;
  an explicit `related` link or a series edge would represent that relationship better.
- `/gaps.html` also gained source-change sections: tracked sources changed since review, and
  records with no tracked source. At 52 records it reports 28 records with no explicit edge,
  3 questions without experiments, and 38 of 52 records with no tracked source. Those are
  separate from the graph gap definitions above.
