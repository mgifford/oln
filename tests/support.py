"""Test fixtures.

Tests must not depend on this node's identity or content: they build their own minimal node,
so the same suite runs in an exported template.
"""
import json, pathlib

TEST_NODE = {
    'schema_version': 1,
    'id': 'test-node',
    'name': 'Test node',
    'description': 'A node built by the test suite.',
    'base_url': 'https://example.org/',
    'visibility': 'public',
    'peers': [],
    'topics': ['testing'],
    'publication': {'require_review': True},
    'ai': {'provider': 'none'},
    'repository': 'https://example.org/node',
    'software_licence': 'AGPL-3.0-only',
    'content_licence': 'CC-BY-SA-4.0',
}

TEST_EVENTS = {
    'current': 'event-one',
    'events': [
        {'id': 'event-one', 'name': 'Test event one', 'start': '2026-01-01',
         'end': '2026-01-02', 'location': 'Somewhere'},
        {'id': 'event-two', 'name': 'Test event two', 'start': '2026-02-01',
         'end': '2026-02-02', 'location': 'Elsewhere'},
    ],
}

TEST_TOPICS = {'topics': [
    {'id': 'testing', 'label': 'Testing'},
    {'id': 'accessibility', 'label': 'Accessibility'},
    {'id': 'health', 'label': 'Health'},
]}


def record(**overrides):
    base = {
        'id': 'sample',
        'type': 'resource',
        'title': 'Sample resource',
        'summary': 'A sample summary.',
        'visibility': 'public',
        'review_status': 'pending',
        'sources': [{'url': 'https://example.org/source'}],
        'evidence': [],
    }
    base.update(overrides)
    return base


def node(directory, records=()):
    """Minimal node: fixture config plus only the supplied records."""
    root = pathlib.Path(directory)
    (root / 'config').mkdir(parents=True, exist_ok=True)
    (root / 'knowledge').mkdir(parents=True, exist_ok=True)
    (root / 'config/node.json').write_text(json.dumps(TEST_NODE, indent=2), encoding='utf-8')
    (root / 'config/network.json').write_text(json.dumps({'peers': []}), encoding='utf-8')
    (root / 'config/events.json').write_text(json.dumps(TEST_EVENTS, indent=2), encoding='utf-8')
    (root / 'config/topics.json').write_text(json.dumps(TEST_TOPICS, indent=2), encoding='utf-8')
    for item in records:
        (root / 'knowledge' / f'{item["id"]}.json').write_text(
            json.dumps(item, indent=2), encoding='utf-8')
    return root


def record_page(root, record_id):
    """The published page for one record, where its full content belongs."""
    return (pathlib.Path(root) / 'site' / 'records' / record_id / 'index.html').read_text(
        encoding='utf-8')
