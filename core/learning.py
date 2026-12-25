"""Learning views: what kind of learning a record helps someone do.

A record may serve more than one view. The four views are lenses on the same records;
this is not a second store and it is not a record type. A record can name its views with
the optional ``learning`` field. Records that predate the field keep working: their
record type supplies a conservative default, shown here as the same view values.

An empty result is *unclassified*. It means the record does not claim a learning view;
it does not mean the record is unrelated to another record.
"""

LEARNING_VIEWS = (
    ('domain', 'Learning about a domain',
     'Sources, explanations and comparisons that teach a subject.'),
    ('research', 'Learning through research, building and testing',
     'Projects, experiments and checks whose method and observations teach something.'),
    ('ai', 'Working with AI',
     'Skills and practices for working with AI tools.'),
    ('synthesis', 'Synthesised understanding and unresolved questions',
     'Lessons, disagreements and open questions that draw learning together.'),
)

LEARNING_IDS = tuple(item[0] for item in LEARNING_VIEWS)
LEARNING_LABELS = {item[0]: item[1] for item in LEARNING_VIEWS}
LEARNING_DESCRIPTIONS = {item[0]: item[2] for item in LEARNING_VIEWS}

# The default for a record without `learning`. This is deliberately conservative and is
# documented in ADR 0028. An explicit `learning` list replaces these defaults.
LEGACY_TYPE_VIEWS = {
    'resource': ('domain',),
    'project': ('domain', 'research'),
    'practice': ('synthesis',),
    'skill': ('ai',),
    'question': ('synthesis',),
    'experiment': ('research',),
    'lesson': ('synthesis',),
    'disagreement': ('synthesis',),
}

# Fields that record an observation or a test. Their presence is also a legacy signal of
# research/build learning, even when a record's type is not `experiment`.
RESEARCH_FIELDS = ('hypothesis', 'method', 'expected', 'observed', 'outcome')


def learning_kinds(record):
    """Return the ordered learning views for one record.

    An explicit ``learning`` list wins, including an empty list (explicitly unclassified).
    Otherwise the legacy type defaults apply, plus the AI view for a working-with-ai series
    or an ``ai`` topic. Unknown values should have failed validation; they are ignored here
    so a preview build cannot invent a view.
    """
    explicit = record.get('learning')
    if isinstance(explicit, list):
        return [kind for kind in LEARNING_IDS if kind in explicit]
    kinds = set(LEGACY_TYPE_VIEWS.get(record.get('type'), ()))
    if any(record.get(key) for key in RESEARCH_FIELDS):
        kinds.add('research')
    topics = [str(topic).lower() for topic in record.get('topics') or []]
    if 'ai' in topics or record.get('series') == 'working-with-ai':
        kinds.add('ai')
    return [kind for kind in LEARNING_IDS if kind in kinds]


def learning_labels(record):
    """Human labels for a record's views, in the shared order."""
    return [LEARNING_LABELS[kind] for kind in learning_kinds(record)]


def group_rows(rows):
    """Group public rows by learning view, plus the explicitly unclassified remainder.

    A row appears once in each view it belongs to. Within one view it appears once only.
    """
    groups = {kind: [] for kind in LEARNING_IDS}
    unclassified = []
    for row in rows:
        kinds = row.get('learning_kinds')
        if not isinstance(kinds, list):
            kinds = learning_kinds(row)
        kinds = [kind for kind in LEARNING_IDS if kind in kinds]
        if not kinds:
            unclassified.append(row)
        for kind in kinds:
            groups[kind].append(row)
    return groups, unclassified
